"""Магические действия и завершение хода партии.

Выделено из ``game.campaign.state`` в миксин ``GameStateActions``: проверка и
применение заклинаний, активные эффекты и ход.
"""

from __future__ import annotations

from collections.abc import Mapping

import game.army.military as military_cfg
import game.politics.actions as politics_cfg
import game.politics.laws as laws_cfg
import game.politics.projects as projects_cfg
import game.society.demography as demography_cfg
from game.campaign.spells import SPELL_MESSAGES, SPELLS
from game.campaign.state.models import (
    ActiveEffect,
    PoliticalAct,
)
from game.core.content import render
from game.world import rules
from game.world.nations import FOREIGN_NATION_KEYS


class GameStateActions:
    """Миксин магии, активных эффектов и завершения хода."""

    def spell_block_reason(self, spell_key: str, target: str | None = None) -> str:
        """Причина запрета заклинания или пустая строка."""

        spell = SPELLS.get(spell_key)
        if spell is None:
            return rules.REASONS["unknown_spell"]
        resolved = self.spell_target if target is None else target
        if self.effect_active(spell_key):
            return rules.REASONS["spell_active"]
        if spell_key in self.used_spells:
            return rules.REASONS["spell_used"]
        if spell.hits_enemy and (
            resolved not in FOREIGN_NATION_KEYS or resolved not in self.nations
        ):
            return rules.REASONS["spell_no_target"]
        if self.metrics.mana < spell.cost:
            return render(rules.REASONS["not_enough_mana"], cost=spell.cost)
        return ""

    def cast_spell(
        self, spell_key: str, target: str | None = None
    ) -> tuple[bool, str]:
        """Применяет заклинание и возвращает ``(успех, сообщение)``.

        Молитвы и ритуалы накладывают бафф на собственную державу,
        проклятия и ворожба — дебафф на державу ``target`` (по умолчанию
        выбранную в ``spell_target``). Ритуалы и ворожба создают
        длительный эффект, который каждый ход тратит ману и после основной
        фазы держится ещё ``residual_turns`` ходов.
        """

        spell = SPELLS.get(spell_key)
        if spell is None:
            return False, rules.REASONS["unknown_spell"]
        resolved_target = self.spell_target if target is None else target
        reason = self.spell_block_reason(spell_key, resolved_target)
        if reason:
            return False, reason
        self.metrics.spend_mana(spell.cost)
        self.used_spells.add(spell_key)

        effect = spell.effect
        enemy_target = resolved_target if spell.hits_enemy else ""
        nation = self.nations.get(enemy_target) if spell.hits_enemy else None
        if nation is not None:
            instant = effect.get("instant", {})
            if "stability" in instant:
                nation.stability = max(
                    0.0,
                    min(100.0, nation.stability + float(instant["stability"])),
                )
            if "army" in instant:
                nation.army = max(0, nation.army + int(instant["army"]))
            if "money" in instant:
                nation.money = max(0.0, nation.money + float(instant["money"]))

        modifiers = {
            str(name): value
            for name, value in dict(effect.get("modifiers", {})).items()
        }
        if spell.duration > 0 and modifiers:
            self.active_effects.append(
                ActiveEffect(
                    spell=spell_key,
                    target=enemy_target,
                    turns_left=spell.duration,
                    residual_turns=spell.residual_turns,
                    residual_left=0,
                    upkeep=spell.upkeep,
                    modifiers=modifiers,
                )
            )

        template = SPELL_MESSAGES[f"cast_{spell.category}"]
        message = render(
            template,
            name=spell.name,
            effect_text=spell.effect_text,
            duration=spell.duration,
            upkeep=spell.upkeep,
            residual=spell.residual_turns,
            nation=nation.name if nation is not None else "",
        )
        self.log.append(message)
        return True, message

    def _process_active_effects(self) -> list[str]:
        """Списывает поддержание ритуалов и тикает дебаффы врагов."""

        events: list[str] = []
        for effect in list(self.active_effects):
            if effect.turns_left <= 0 or effect.upkeep <= 0:
                continue
            spell = SPELLS.get(effect.spell)
            name = spell.name if spell is not None else effect.spell
            if self.metrics.mana >= effect.upkeep:
                self.metrics.spend_mana(effect.upkeep)
                events.append(
                    render(
                        SPELL_MESSAGES["upkeep_paid"],
                        name=name,
                        upkeep=effect.upkeep,
                    )
                )
            else:
                self.active_effects.remove(effect)
                events.append(
                    render(
                        SPELL_MESSAGES["upkeep_failed"],
                        name=name,
                        upkeep=effect.upkeep,
                    )
                )

        for effect in list(self.active_effects):
            loss = effect.modifiers.get("stability_per_turn")
            if not isinstance(loss, (int, float)) or not loss:
                continue
            nation = self.nations.get(effect.target)
            if nation is None:
                continue
            spell = SPELLS.get(effect.spell)
            name = spell.name if spell is not None else effect.spell
            adjusted = self._attenuate_hostile_sorcery(effect, float(loss))
            before = nation.stability
            nation.stability = max(
                0.0, min(100.0, nation.stability + adjusted)
            )
            actual = round(before - nation.stability)
            if actual > 0:
                events.append(
                    render(
                        SPELL_MESSAGES["stability_tick"],
                        name=name,
                        nation=nation.name,
                        loss=actual,
                    )
                )
        return events

    def _tick_active_effects(self) -> list[str]:
        """Уменьшает сроки чар, переводит их в остаточную фазу и снимает."""

        events: list[str] = []
        for effect in list(self.active_effects):
            spell = SPELLS.get(effect.spell)
            name = spell.name if spell is not None else effect.spell
            if effect.turns_left > 0:
                effect.turns_left -= 1
                if effect.turns_left == 0:
                    if effect.residual_turns > 0:
                        effect.residual_left = effect.residual_turns
                        events.append(
                            render(
                                SPELL_MESSAGES["residual_start"],
                                name=name,
                                turns=effect.residual_turns,
                            )
                        )
                    else:
                        self.active_effects.remove(effect)
                        events.append(
                            render(SPELL_MESSAGES["expired"], name=name)
                        )
            elif effect.residual_left > 0:
                effect.residual_left -= 1
                if effect.residual_left == 0:
                    self.active_effects.remove(effect)
                    events.append(render(SPELL_MESSAGES["expired"], name=name))
            else:
                self.active_effects.remove(effect)
        return events

    # ------------------------------------------------------------ поддержка

    @staticmethod
    def _format_support_number(value: float) -> str:
        """Аккуратное число шкалы: целые без дробной части, иначе до 0.01."""

        rounded = round(float(value), 2)
        if abs(rounded - round(rounded)) < 1e-9:
            return str(round(rounded))
        return f"{rounded:.2f}".rstrip("0").rstrip(".")

    def _apply_support_changes(
        self,
        people: Mapping[str, int | float],
        institutions: Mapping[str, int | float],
    ) -> list[str]:
        """Применяет изменения поддержки и возвращает события лога.

        Категории и институты обходятся в порядке JSON. Выход за границы
        шкалы ограничивается, а в лог попадает фактическое изменение после
        ограничения; неизменившиеся шкалы не пишутся.
        """

        catalog = politics_cfg.CATALOG
        rules = catalog.support
        value_format = rules.value_format
        delta_format = rules.delta_format
        maximum = self._format_support_number(rules.max)
        events: list[str] = []
        groups = (
            (rules.people_order, people, rules.people),
            (
                rules.institution_order,
                institutions,
                rules.institutions,
            ),
        )
        for order, changes, definitions in groups:
            for key in order:
                delta = changes.get(key, 0)
                if not delta:
                    continue
                before = self.support_value(key)
                after = self.adjust_support(key, delta)
                actual = after - before
                if abs(actual) < 1e-9:
                    continue
                before_text = render(
                    value_format,
                    value=self._format_support_number(before),
                    max=maximum,
                )
                after_text = render(
                    value_format,
                    value=self._format_support_number(after),
                    max=maximum,
                )
                sign = "+" if actual > 0 else "−"
                delta_text = render(
                    delta_format,
                    sign=sign,
                    delta=self._format_support_number(abs(actual)),
                )
                events.append(
                    render(
                        catalog.messages["support_changed"],
                        label=definitions[key].label,
                        before=before_text,
                        after=after_text,
                        delta=delta_text,
                    )
                )
        return events

    def support_recalculation_due(self) -> bool:
        """Наступил ли четырёхлетний пересмотр поддержки институтов.

        Отсчёт идёт от первого хода: пересмотр проводится при переходе
        на ходы 49, 97, 145 и далее, то есть ровно раз в 48 ходов.
        """

        period = politics_cfg.CATALOG.support.recalculation.period_turns
        return self.turn > 1 and (self.turn - 1) % period == 0

    def _institution_support_shift(self, key: str) -> float:
        """Сдвиг шкалы института на четырёхлетнем пересмотре.

        Взвешенная по ``weights`` поддержка народных категорий сравнивается
        с порогом ``support_threshold``; отклонение делится на
        ``shift_divisor`` и ограничивается ``max_shift``. Веса из JSON
        суммируются в 1.0, поэтому шкала остаётся в пределах ``min..max``.
        """

        support = politics_cfg.CATALOG.support
        rules = support.recalculation
        institution = support.institutions[key]
        approval = sum(
            institution.weights[category]
            * float(self.support_people.get(category, 0.0))
            for category in support.people_order
        )
        shift = (approval - rules.support_threshold) / rules.shift_divisor
        return max(-rules.max_shift, min(rules.max_shift, shift))

    def recalculate_support(self) -> list[str]:
        """Пересчитывает поддержку выборных институтов по итогам 4 лет.

        Меняются только институты из ``recalculation.institutions``; шкалы
        Синода и армии зависят исключительно от действий игрока. Новое
        значение считается от текущего с ограничением границами шкалы и
        детерминированно: скрытых счётчиков и случайности нет. Возвращает
        события для журнала/доклада хода.
        """

        catalog = politics_cfg.CATALOG
        recalculation = catalog.support.recalculation
        shifts: dict[str, float] = {}
        for key in recalculation.institutions:
            shift = self._institution_support_shift(key)
            if abs(shift) >= 1e-9:
                shifts[key] = shift
        if not shifts:
            return []
        changes = self._apply_support_changes({}, shifts)
        if not changes:
            return []
        summary = "; ".join(
            line.removesuffix(".") for line in changes
        )
        return [
            render(catalog.messages["four_year_review"], summary=summary),
            *changes,
        ]

    # ------------------------------------------------------------ политика

    def political_action_block_reason(self, action_key: str, mode: str) -> str:
        """Причина запрета принятия указа или закона либо пустая строка.

        Проверяет существование действия, допустимость режима, отсутствие
        уже действующей или проверяемой записи и достаточность золота/маны.
        Все проверки выполняются до любого списания средств.
        """

        catalog = politics_cfg.CATALOG
        reasons = catalog.reasons
        definition = catalog.action(action_key)
        if definition is None:
            return reasons["unknown_action"]
        if mode not in ("decree", "law"):
            return reasons["invalid_mode"]
        if mode == "decree" and not definition.decree_allowed:
            if definition.law_required:
                return reasons["law_only"]
            return reasons["decree_not_allowed"]
        if mode == "law" and "law" not in definition.modes:
            return reasons["mode_not_allowed"]
        if any(
            act.action == action_key
            for act in (*self.active_decrees, *self.enacted_laws)
        ):
            return reasons["already_active"]
        if any(act.action == action_key for act in self.review_decrees):
            return reasons["on_review"]
        if any(act.action == action_key for act in self.overturned_decrees):
            return reasons["overturned"]
        if definition.money_cost and self.metrics.money < definition.money_cost:
            return render(
                reasons["not_enough_gold"], cost=definition.money_cost
            )
        if definition.mana_cost and self.metrics.mana < definition.mana_cost:
            return render(
                reasons["not_enough_mana"], cost=definition.mana_cost
            )
        return ""

    def enact_political_action(
        self, action_key: str, mode: str = "decree"
    ) -> tuple[bool, str]:
        """Принимает указ или закон и возвращает ``(успех, сообщение)``.

        Стоимость проверяется целиком до списания, поэтому при нехватке
        золота или маны состояние не меняется. Действие вступает в силу
        сразу: правило учитывается в расчётах через ``political_rule_effect``,
        запись попадает в соответствующий список состояния, а событие —
        детерминированно в ``log``. Указ с судебным риском отправляется на
        проверку Верховного Суда (``review_decrees``), закон — в
        ``enacted_laws``; указ без риска — в ``active_decrees``.
        """

        catalog = politics_cfg.CATALOG
        definition = catalog.action(action_key)
        if definition is None:
            return False, catalog.reasons["unknown_action"]
        reason = self.political_action_block_reason(action_key, mode)
        if reason:
            return False, reason
        if definition.money_cost:
            self.metrics.spend_money(definition.money_cost)
        if definition.mana_cost:
            self.metrics.spend_mana(definition.mana_cost)
        review_turn = 0
        if mode == "law":
            self.enacted_laws.append(
                PoliticalAct(action_key, mode, self.turn, 0)
            )
        elif definition.unconstitutional_risk > 0:
            review_turn = self.turn + definition.review_turns
            self.review_decrees.append(
                PoliticalAct(action_key, mode, self.turn, review_turn)
            )
        else:
            self.active_decrees.append(
                PoliticalAct(action_key, mode, self.turn, 0)
            )
        if demography_cfg.affects_demography(definition.rule_effects):
            demography_cfg.refresh_population(self)
        support_events = self._apply_support_changes(
            definition.people_support,
            definition.institution_support,
        )
        message = render(
            catalog.messages[
                "decree_enacted" if mode == "decree" else "law_enacted"
            ],
            name=definition.name,
        )
        self.log.append(message)
        self.log.extend(support_events)
        if review_turn:
            self.log.append(
                render(
                    catalog.messages["decree_review_scheduled"],
                    name=definition.name,
                    turns=definition.review_turns,
                )
            )
        return True, message

    def _apply_court_penalty(self, events: list[str]) -> None:
        """Списывает штраф за отменённый указ и пишет событие отмены."""

        catalog = politics_cfg.CATALOG
        penalty = catalog.court.overturn_money_penalty
        if penalty <= 0:
            return
        available = max(0.0, float(self.metrics.money))
        paid = min(available, float(penalty))
        if paid <= 0 or not self.metrics.spend_money(paid):
            return
        amount = int(paid) if paid.is_integer() else paid
        events.append(
            render(catalog.messages["court_penalty"], money=amount)
        )

    def review_political_decrees(self) -> list[str]:
        """Проверяет указы с наступившим сроком судебной проверки.

        Вызывается из ``end_turn`` после перехода на новый ход. Срок хранится
        в поле ``review_turn``, поэтому каждый ход приближает проверку; при
        ``review_turn <= turn`` принимается детерминированное решение по
        сохранённым полям акта и риску из JSON каталога. Подтверждённый указ
        переходит в действующие, отменённый переносится в ``overturned_decrees``,
        его правила сразу перестают учитываться, а штраф из JSON списывается
        один раз. Возвращает события для доклада хода и журнала.
        """

        catalog = politics_cfg.CATALOG
        court = catalog.court
        events: list[str] = []
        due: list[PoliticalAct] = []
        pending: list[PoliticalAct] = []
        for act in self.review_decrees:
            if 0 < act.review_turn <= self.turn:
                due.append(act)
            else:
                pending.append(act)
        self.review_decrees = pending
        birth_rate_changed = False
        for act in due:
            definition = catalog.action(act.action)
            if definition is None:
                continue
            overturned = court.should_overturn(
                definition.key,
                definition.unconstitutional_risk,
                act.enacted_turn,
                act.review_turn,
            )
            outcome = "overturned" if overturned else "upheld"
            events.append(
                render(court.decision_texts[outcome], name=definition.name)
            )
            if overturned:
                self.overturned_decrees.append(act)
                if demography_cfg.affects_demography(definition.rule_effects):
                    birth_rate_changed = True
                people_changes = {
                    key: -int(value)
                    for key, value in definition.people_support.items()
                }
                for key, value in court.overturn_support_people.items():
                    people_changes[key] = people_changes.get(key, 0) + int(value)
                institution_changes = {
                    key: -int(value)
                    for key, value in definition.institution_support.items()
                }
                for key, value in court.overturn_support_institutions.items():
                    institution_changes[key] = (
                        institution_changes.get(key, 0) + int(value)
                    )
                events.extend(
                    self._apply_support_changes(
                        people_changes, institution_changes
                    )
                )
                self._apply_court_penalty(events)
                continue
            self.active_decrees.append(act)
        if birth_rate_changed:
            demography_cfg.refresh_population(self)
        return events

    # -------------------------------------------------------------- законы

    def law_bill_block_reason(
        self, law_key: str, kind: str = "enact"
    ) -> str:
        """Причина запрета внесения законопроекта или отмены закона.

        Для принятия проверяются активность и ожидание, конфликты с
        действующими законами и законопроектами, требования ``requires`` и
        цена. Для отмены проверяются активность, ожидание, зависимые
        действующие законы и цена. Причины и тексты берутся из JSON.
        """

        catalog = laws_cfg.CATALOG
        reasons = catalog.reasons
        definition = catalog.law(law_key)
        if definition is None:
            return reasons["unknown_law"]
        if kind not in ("enact", "repeal"):
            return reasons["invalid_action"]
        active = any(law.law == law_key for law in self.active_laws)
        pending = any(bill.law == law_key for bill in self.law_bills)
        if kind == "enact":
            if active:
                return reasons["already_active"]
            if pending:
                return reasons["already_pending"]
            conflict = laws_cfg.active_conflict_law(
                law_key, self.active_laws
            )
            if conflict is not None:
                return render(
                    reasons["conflict"],
                    name=definition.name,
                    conflict=conflict.name,
                )
            pending_conflict = laws_cfg.pending_conflict_law(
                law_key, self.law_bills
            )
            if pending_conflict is not None:
                return render(
                    reasons["conflict_pending"],
                    name=definition.name,
                    conflict=pending_conflict.name,
                )
            required = laws_cfg.missing_required_law(
                law_key, self.active_laws
            )
            if required is not None:
                return render(
                    reasons["missing_required"],
                    name=definition.name,
                    required=required.name,
                )
            money = definition.money_cost
            mana = definition.mana_cost
        else:
            if not active:
                return reasons["not_active"]
            if pending:
                return reasons["already_pending"]
            dependent = laws_cfg.active_dependent_law(
                law_key, self.active_laws
            )
            if dependent is not None:
                return render(
                    reasons["missing_required"],
                    name=dependent.name,
                    required=definition.name,
                )
            money = definition.repeal_money_cost
            mana = definition.repeal_mana_cost
        if money and self.metrics.money < money:
            return render(reasons["not_enough_gold"], cost=money)
        if mana and self.metrics.mana < mana:
            return render(reasons["not_enough_mana"], cost=mana)
        return ""

    def _submit_law_bill(
        self, law_key: str, kind: str
    ) -> tuple[bool, str]:
        """Списывает цену и вносит законопроект в Верховный Совет."""

        reason = self.law_bill_block_reason(law_key, kind)
        if reason:
            return False, reason
        catalog = laws_cfg.CATALOG
        definition = catalog.law(law_key)
        assert definition is not None
        if kind == "enact":
            money = definition.money_cost
            mana = definition.mana_cost
            turns = max(1, int(definition.review_turns))
            template = catalog.messages["bill_submitted"]
        else:
            money = definition.repeal_money_cost
            mana = definition.repeal_mana_cost
            turns = max(1, int(definition.repeal_review_turns))
            template = catalog.messages["repeal_submitted"]
        if money:
            self.metrics.spend_money(money)
        if mana:
            self.metrics.spend_mana(mana)
        self.law_bills.append(
            laws_cfg.LawBill(
                law_key, kind, self.turn, self.turn + turns
            )
        )
        message = render(template, name=definition.name, turns=turns)
        self.log.append(message)
        return True, message

    def propose_law(self, law_key: str) -> tuple[bool, str]:
        """Вносит законопроект о принятии закона."""

        return self._submit_law_bill(law_key, "enact")

    def repeal_law(self, law_key: str) -> tuple[bool, str]:
        """Вносит законопроект об отмене действующего закона."""

        return self._submit_law_bill(law_key, "repeal")

    def _apply_one_time_law_effects(
        self, effects: laws_cfg.OneTimeEffects
    ) -> tuple[list[str], bool]:
        """Применяет разовые последствия закона; возвращает события и флаг людей."""

        if effects.is_empty():
            return [], False
        if effects.money:
            self.metrics.money = max(
                0.0, self.metrics.money + float(effects.money)
            )
        if effects.mana:
            self.metrics.mana = max(
                0.0, self.metrics.mana + float(effects.mana)
            )
        manpower_changed = False
        for key, delta in effects.manpower.items():
            if not delta:
                continue
            current = int(self.metrics.manpower.get(key, 0))
            self.metrics.manpower[key] = max(0, current + int(delta))
            manpower_changed = True
        people = dict(effects.support_people)
        factions = politics_cfg.CATALOG.factions
        for key, delta in effects.discontent.items():
            if not delta:
                continue
            faction = factions.factions.get(key)
            support_key = faction.support_key if faction is not None else key
            people[support_key] = people.get(support_key, 0.0) - float(delta)
        support_events = self._apply_support_changes(
            people, effects.support_institutions
        )
        if effects.stability:
            self.stability = round(
                max(
                    0.0,
                    min(100.0, float(self.stability) + float(effects.stability)),
                ),
                6,
            )
        return support_events, manpower_changed

    def review_law_bills(self) -> list[str]:
        """Рассматривает законопроекты с наступившим сроком решения Совета.

        Перед голосованием Совет проверяет совместимость: законопроект о
        принятии отклоняется при конфликте с действующим законом или
        отсутствии требуемого закона; отмена не проводится, если от закона
        зависят другие действующие законы. При принятии закона учитываются
        дополнительные активные законы (``complements``) и разовые эффекты,
        при отмене — разовые последствия ``on_repeal``. Все тексты решений
        берутся из ``laws.json``.
        """

        catalog = laws_cfg.CATALOG
        court = politics_cfg.CATALOG.court
        events: list[str] = []
        due: list[laws_cfg.LawBill] = []
        pending: list[laws_cfg.LawBill] = []
        for bill in self.law_bills:
            if bill.decision_turn <= self.turn:
                due.append(bill)
            else:
                pending.append(bill)
        self.law_bills = pending
        birth_rate_changed = False
        for bill in due:
            definition = catalog.law(bill.law)
            if definition is None:
                continue
            if bill.kind == "enact":
                conflict = laws_cfg.active_conflict_law(
                    bill.law, self.active_laws
                )
                if conflict is not None:
                    events.append(
                        render(
                            catalog.messages["bill_rejected_conflict"],
                            name=definition.name,
                            conflict=conflict.name,
                        )
                    )
                    continue
                required = laws_cfg.missing_required_law(
                    bill.law, self.active_laws
                )
                if required is not None:
                    events.append(
                        render(
                            catalog.messages["bill_rejected_required"],
                            name=definition.name,
                            required=required.name,
                        )
                    )
                    continue
                risk = definition.introduction_risk
            else:
                risk = definition.repeal_risk
            rejected = court.should_overturn(
                bill.law,
                risk,
                bill.proposed_turn,
                bill.decision_turn,
            )
            if bill.kind == "enact":
                if rejected:
                    message = render(
                        catalog.messages["bill_rejected"],
                        name=definition.name,
                    )
                else:
                    self.active_laws.append(
                        laws_cfg.ActiveLaw(bill.law, self.turn, 1)
                    )
                    partner = laws_cfg.active_complement_law(
                        bill.law, self.active_laws
                    )
                    if partner is not None:
                        message = render(
                            catalog.messages["bill_adopted_complement"],
                            name=definition.name,
                            partner=partner.name,
                        )
                    else:
                        message = render(
                            catalog.messages["bill_adopted"],
                            name=definition.name,
                        )
                    if demography_cfg.affects_demography(
                        definition.rule_effects
                    ):
                        birth_rate_changed = True
                    applied, manpower_changed = (
                        self._apply_one_time_law_effects(definition.on_enact)
                    )
                    self.log.extend(applied)
                    if manpower_changed:
                        birth_rate_changed = True
            else:
                dependent = laws_cfg.active_dependent_law(
                    bill.law, self.active_laws
                )
                if rejected or dependent is not None:
                    message = render(
                        catalog.messages["repeal_rejected"],
                        name=definition.name,
                    )
                else:
                    self.active_laws = [
                        law
                        for law in self.active_laws
                        if law.law != bill.law
                    ]
                    message = render(
                        catalog.messages["repeal_adopted"],
                        name=definition.name,
                    )
                    if demography_cfg.affects_demography(
                        definition.rule_effects
                    ):
                        birth_rate_changed = True
                    applied, manpower_changed = (
                        self._apply_one_time_law_effects(definition.on_repeal)
                    )
                    self.log.extend(applied)
                    if manpower_changed:
                        birth_rate_changed = True
            events.append(message)
        if birth_rate_changed:
            demography_cfg.refresh_population(self)
        return events

    # ---------------------------------------------------------------- ходы

    def end_turn(self) -> list[str]:
        """Проводит ход: мана и чары, налоги, стройка, штаб и соседи."""

        regen = self.mana_regen()
        self.metrics.mana += regen
        effect_events = self._process_active_effects()

        taxes = self.tax_income_preview()
        army_upkeep = self.army_upkeep()
        ministry_upkeep = self.funding_upkeep()
        academy_upkeep = self.academy_upkeep()
        saving = self.expense_saving()
        expenses = self.total_expenses()
        ministry_mana = self.ministry_mana_bonus()
        self.metrics.money += taxes - expenses

        demography_events = demography_cfg.tick(self)
        project_growth = projects_cfg.project_growth_events(self)

        events = [
            render(rules.TURN_EVENTS["taxes"], taxes=taxes),
            render(rules.TURN_EVENTS["upkeep"], upkeep=army_upkeep),
            render(
                rules.TURN_EVENTS["ministry_upkeep"],
                upkeep=ministry_upkeep,
            ),
        ]
        if academy_upkeep:
            events.append(
                render(
                    military_cfg.CATALOG.messages["academy_upkeep_turn"],
                    upkeep=academy_upkeep,
                )
            )
        if saving:
            events.append(
                render(rules.TURN_EVENTS["expense_saving"], saving=saving)
            )
        events.append(render(rules.TURN_EVENTS["mana"], regen=regen))
        if ministry_mana:
            events.append(
                render(
                    rules.TURN_EVENTS["ministry_mana"],
                    bonus=ministry_mana,
                )
            )
        events.append(rules.TURN_EVENTS["growth"])
        events.extend(demography_events)
        events.extend(project_growth)
        events.extend(effect_events)
        events.extend(self.tick_construction())
        events.extend(projects_cfg.tick_projects(self))
        events.extend(military_cfg.tick_turn(self))
        events.extend(self._tick_active_effects())
        self.used_spells.clear()

        # Штабные приказы выполняются до хода соседей: дипломатическое
        # давление меняет их решение, а оборона — урон от рейда.
        from game.agents.diplomacy import tick_diplomacy
        from game.politics.strategy import apply_strategy_orders, reset_strategy_orders

        events.extend(apply_strategy_orders(self))

        # Соседи ходят одновременно с игроком. Импорт внутри метода, чтобы
        # модуль ИИ мог свободно импортировать состояние без цикла.
        from game.agents.ai import run_ai_turns

        events.extend(run_ai_turns(self))

        # Торговые пакты платят, перемирия истекают после хода соседей,
        # чтобы трёхходовое перемирие защищало ровно три хода.
        events.extend(tick_diplomacy(self))
        reset_strategy_orders(self)

        self.turn += 1
        laws_cfg.advance_active_laws(self.active_laws)
        if any(
            (definition := laws_cfg.CATALOG.law(getattr(law, "law", ""))) is not None
            and demography_cfg.affects_demography(definition.rule_effects)
            for law in self.active_laws
        ):
            demography_cfg.refresh_population(self)
        events.extend(self.review_political_decrees())
        events.extend(self.review_law_bills())
        if self.support_recalculation_due():
            events.extend(self.recalculate_support())
        stability_change = self.political_stability_per_turn()
        if abs(stability_change) > 1e-12:
            self.stability = round(
                max(
                    0.0,
                    min(100.0, float(self.stability) + float(stability_change)),
                ),
                6,
            )
        events.extend(self.resolve_coup_if_due())
        events.extend(self.faction_state_report_lines())
        events.append(self.faction_debuff_report_line())
        events.append(render(rules.TURN_EVENTS["new_turn"], turn=self.turn, date=self.date_label))
        self.reports = list(events)
        self.log.extend(events)
        self.log = self.log[-60:]
        return events
