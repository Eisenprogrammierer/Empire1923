"""Недовольство фракций, дебаффы и их влияние на состояние партии.

Модуль содержит примесь ``GameStateFactionsMixin`` и чистые функции расчёта.
Недовольство выводится из шкал поддержки (``factions.discontent_source``
минус поддержка, с ограничением ``discontent_min..discontent_max``), а из
лестницы дебаффов фракции действует только наивысшая достигнутая ступень.
Эффекты дебаффов складываются через общие множители и бонусы состояния.
Модуль не зависит от pygame.
"""

from __future__ import annotations

from collections.abc import Mapping

import game.politics.actions as politics_cfg
from game.core.content import render
from game.politics.factions.catalog import (
    CoupRules,
    FactionDebuff,
    FactionDefinition,
    FactionRules,
)
from game.politics.factions.coup import (
    CoupAttempt,
    coup_probability,
    coup_roll,
    coup_threshold,
)


def _format_report_number(value: float) -> str:
    """Аккуратное число для отчётов: целое без дробной части, иначе 0.01."""

    rounded = round(float(value), 2)
    if abs(rounded - round(rounded)) < 1e-9:
        return str(round(rounded))
    return f"{rounded:.2f}".rstrip("0").rstrip(".")


def _format_report_percent(value: float) -> str:
    """Доля вероятности ``0..1`` в процентах для отчёта."""

    return _format_report_number(float(value) * 100)


def clamp_discontent(value: float, rules: FactionRules) -> float:
    """Ограничивает недовольство диапазоном из JSON."""

    return round(
        max(rules.discontent_min, min(rules.discontent_max, float(value))),
        6,
    )


def discontent_for_support(
    rules: FactionRules, faction: FactionDefinition, support: float
) -> float:
    """Недовольство фракции из её шкалы поддержки."""

    return clamp_discontent(rules.discontent_source - float(support), rules)


def active_debuff_for(
    faction: FactionDefinition, discontent: float
) -> FactionDebuff | None:
    """Наивысшая достигнутая ступень дебаффа фракции или ``None``."""

    active: FactionDebuff | None = None
    for debuff in faction.debuffs:
        if float(discontent) + 1e-9 >= debuff.min_discontent:
            active = debuff
    return active


def expected_faction_state(
    rules: FactionRules, support_people: Mapping[str, float]
) -> tuple[dict[str, float], list[str]]:
    """Расчётные недовольство и активные дебаффы по шкалам поддержки."""

    discontent: dict[str, float] = {}
    debuffs: list[str] = []
    for key in rules.order:
        faction = rules.factions[key]
        value = discontent_for_support(
            rules, faction, float(support_people[faction.support_key])
        )
        discontent[key] = value
        debuff = active_debuff_for(faction, value)
        if debuff is not None:
            debuffs.append(debuff.key)
    return discontent, debuffs


class GameStateFactionsMixin:
    """Расчёт недовольства, активных дебаффов и их эффектов."""

    def _faction_rules(self) -> FactionRules:
        return politics_cfg.CATALOG.factions

    def faction_definition(self, key: str) -> FactionDefinition:
        """Определение фракции по ключу из JSON."""

        rules = self._faction_rules()
        faction = rules.factions.get(key)
        if faction is None:
            raise ValueError(f"неизвестная фракция «{key}»")
        return faction

    def faction_discontent_value(self, key: str) -> float:
        """Текущее недовольство фракции из её шкалы поддержки."""

        rules = self._faction_rules()
        faction = self.faction_definition(key)
        return discontent_for_support(
            rules, faction, self.support_value(faction.support_key)
        )

    def faction_discontents(self) -> dict[str, float]:
        """Недовольство всех фракций в порядке JSON."""

        return {
            key: self.faction_discontent_value(key)
            for key in self._faction_rules().order
        }

    def faction_debuff_for(self, key: str) -> FactionDebuff | None:
        """Действующий дебафф фракции (наивысшая достигнутая ступень)."""

        faction = self.faction_definition(key)
        return active_debuff_for(
            faction, self.faction_discontent_value(key)
        )

    def faction_debuff_entries(
        self,
    ) -> list[tuple[FactionDefinition, FactionDebuff]]:
        """Пары «фракция — действующий дебафф» в порядке JSON."""

        entries: list[tuple[FactionDefinition, FactionDebuff]] = []
        for key in self._faction_rules().order:
            faction = self._faction_rules().factions[key]
            debuff = self.faction_debuff_for(key)
            if debuff is not None:
                entries.append((faction, debuff))
        return entries

    def faction_debuffs(self) -> tuple[FactionDebuff, ...]:
        """Действующие дебаффы всех фракций в порядке JSON."""

        return tuple(debuff for _faction, debuff in self.faction_debuff_entries())

    def faction_level(self, key: str) -> str:
        """Ступень недовольства фракции по её порогам из JSON."""

        faction = self.faction_definition(key)
        discontent = self.faction_discontent_value(key)
        thresholds = faction.thresholds
        if discontent + 1e-9 >= thresholds.extreme:
            return "extreme"
        if discontent + 1e-9 >= thresholds.discontent:
            return "discontent"
        if discontent + 1e-9 >= thresholds.unrest:
            return "unrest"
        return "calm"

    def discontent_faction_count(self) -> int:
        """Число фракций, достигших порога недовольства ``discontent``."""

        rules = self._faction_rules()
        count = 0
        for key in rules.order:
            faction = rules.factions[key]
            if (
                self.faction_discontent_value(key) + 1e-9
                >= faction.thresholds.discontent
            ):
                count += 1
        return count

    def ensure_faction_state(self) -> None:
        """Синхронизирует сохранённые расчётные поля с текущей поддержкой."""

        discontent, debuffs = expected_faction_state(
            self._faction_rules(), self.support_people
        )
        self.faction_discontent = discontent
        self.active_faction_debuffs = debuffs
        self._sync_coup_attempts()

    # ------------------------------------------------------------ переворот

    def _coup_rules(self) -> CoupRules:
        return politics_cfg.CATALOG.coup

    def coup_threshold(self) -> float:
        """Порог недовольства, при котором начинается переворот."""

        return coup_threshold(self._coup_rules())

    def extreme_discontent_factions(self) -> tuple[str, ...]:
        """Фракции, чьё недовольство достигло крайнего порога."""

        threshold = self.coup_threshold()
        return tuple(
            key
            for key in self._faction_rules().order
            if self.faction_discontent_value(key) + 1e-9 >= threshold
        )

    def _sync_coup_attempts(self) -> None:
        """Сбрасывает отметки о перевороте для восстановившихся фракций."""

        threshold = self.coup_threshold()
        rules = self._faction_rules()
        self.coup_attempted_factions = [
            key
            for key in self.coup_attempted_factions
            if key in rules.factions
            and self.faction_discontent_value(key) + 1e-9 >= threshold
        ]

    def _highest_discontent_faction(
        self, candidates: tuple[str, ...]
    ) -> str | None:
        if not candidates:
            return None
        best = candidates[0]
        for key in candidates[1:]:
            if (
                self.faction_discontent_value(key)
                > self.faction_discontent_value(best) + 1e-9
            ):
                best = key
        return best

    def coup_risk_faction(self) -> str | None:
        """Фракция с наибольшим крайним недовольством (для прогноза)."""

        return self._highest_discontent_faction(
            self.extreme_discontent_factions()
        )

    def coup_trigger_faction(self) -> str | None:
        """Кто может совершить переворот: крайнее недовольство без попытки."""

        attempted = set(self.coup_attempted_factions)
        candidates = tuple(
            key
            for key in self.extreme_discontent_factions()
            if key not in attempted
        )
        return self._highest_discontent_faction(candidates)

    def coup_probability_for(self, faction_key: str) -> float:
        """Вероятность успеха переворота указанной фракции из JSON."""

        self.faction_definition(faction_key)
        rules = self._coup_rules()
        probability = rules.probability
        funding = self.institution_funding.get(
            probability.funding_key, probability.funding_min
        )
        return coup_probability(
            rules,
            self._faction_rules(),
            politics_cfg.CATALOG.support,
            discontent=self.faction_discontent_value(faction_key),
            funding_level=funding,
            support_people=self.support_people,
        )

    def current_coup_risk(self) -> tuple[str, float] | None:
        """Фракция крайнего недовольства и вероятность её переворота."""

        faction = self.coup_risk_faction()
        if faction is None:
            return None
        return faction, self.coup_probability_for(faction)

    def resolve_coup_if_due(self) -> list[str]:
        """Проводит переворот, если фракция достигла крайнего недовольства.

        Каждая фракция пытается совершить переворот один раз за непрерывный
        период крайнего недовольства; после восстановления поддержки отметка
        сбрасывается, и новый кризис снова проверяется. Бросок детерминирован
        и сохраняется в ``last_coup_attempt`` вместе с шансом и исходом.
        """

        self.ensure_faction_state()
        faction_key = self.coup_trigger_faction()
        if faction_key is None:
            return []
        rules = self._coup_rules()
        chance = self.coup_probability_for(faction_key)
        roll = coup_roll(faction_key, self.turn)
        success = roll < chance
        outcome = rules.success if success else rules.failure
        faction = self.faction_definition(faction_key)
        catalog = politics_cfg.CATALOG
        events = [
            render(
                catalog.messages["coup_triggered"], faction=faction.label
            ),
            render(
                catalog.messages[outcome.message_key],
                faction=faction.label,
            ),
        ]
        self.coup_attempted_factions.append(faction_key)
        for rule, value in outcome.rule_effects.items():
            self.coup_rule_effects[rule] = round(
                self.coup_rule_effects.get(rule, 0.0) + float(value), 6
            )
        if "birth_rate_bonus" in outcome.rule_effects:
            from game.society import demography as demography_cfg

            self.demography.birth_rate, self.demography.death_rate = (
                demography_cfg.rates_for(self)
            )
        events.extend(
            self._apply_support_changes(
                outcome.people_support,
                outcome.institution_support,
            )
        )
        self.last_coup_attempt = CoupAttempt(
            faction=faction_key,
            turn=self.turn,
            chance=chance,
            roll=roll,
            success=success,
        )
        return events

    def faction_effect_multiplier(self, effect: str) -> float:
        """Произведение множителей ``effect`` действующих дебаффов фракций."""

        result = 1.0
        for _faction, debuff in self.faction_debuff_entries():
            value = debuff.effects.get(effect)
            if isinstance(value, (int, float)):
                result *= float(value)
        return result

    def faction_effect_bonus(self, effect: str) -> float:
        """Сумма прибавок ``effect`` действующих дебаффов фракций."""

        return sum(
            float(debuff.effects.get(effect, 0.0))
            for _faction, debuff in self.faction_debuff_entries()
        )

    def political_stability_per_turn(self) -> float:
        """Суммарное изменение внутренней стабильности за ход.

        Складывает правила действующих актов и дебаффы недовольных фракций.
        """

        return self.political_rule_effect("stability_per_turn") + (
            self.faction_effect_bonus("stability_per_turn")
        )

    def faction_debuff_report_line(self) -> str:
        """Строка об активных дебаффах фракций для докладов хода."""

        rules = self._faction_rules()
        entries = self.faction_debuff_entries()
        if not entries:
            return rules.texts.report_none
        items = "; ".join(
            render(
                rules.texts.report_item,
                faction=faction.label,
                debuff=debuff.label,
            )
            for faction, debuff in entries
        )
        return render(rules.texts.report_line, debuffs=items)

    def faction_discontent_report_line(self) -> str:
        """Строка недовольства всех фракций для докладов хода."""

        rules = self._faction_rules()
        maximum = _format_report_number(rules.discontent_max)
        items = "; ".join(
            render(
                rules.texts.discontent_report_item,
                faction=rules.factions[key].label,
                value=_format_report_number(
                    self.faction_discontent_value(key)
                ),
                max=maximum,
            )
            for key in rules.order
        )
        return render(rules.texts.discontent_report_line, discontent=items)

    def faction_coup_risk_report_line(self) -> str:
        """Строка прогноза переворота с финансированием МВД."""

        rules = self._faction_rules()
        risk = self.current_coup_risk()
        if risk is None:
            return rules.texts.coup_risk_report_none
        faction_key, chance = risk
        probability = self._coup_rules().probability
        level = self.institution_funding.get(
            probability.funding_key, probability.funding_min
        )
        return render(
            rules.texts.coup_risk_report_line,
            faction=self.faction_definition(faction_key).label,
            percent=_format_report_percent(chance),
            level=level,
        )

    def coup_attempt_report_line(self) -> str:
        """Строка об итоге последней попытки переворота для докладов."""

        rules = self._faction_rules()
        attempt = self.last_coup_attempt
        if attempt is None:
            return rules.texts.coup_attempt_report_none
        faction = self.faction_definition(attempt.faction)
        outcome_rules = self._coup_rules()
        outcome = (
            outcome_rules.success if attempt.success else outcome_rules.failure
        )
        outcome_text = render(
            politics_cfg.CATALOG.messages[outcome.message_key],
            faction=faction.label,
        )
        return render(
            rules.texts.coup_attempt_report_line,
            turn=attempt.turn,
            outcome=outcome_text,
            percent=_format_report_percent(attempt.chance),
            roll=_format_report_percent(attempt.roll),
        )

    def faction_state_report_lines(self) -> list[str]:
        """Сводка недовольства, угрозы и последнего переворота."""

        return [
            self.faction_discontent_report_line(),
            self.faction_coup_risk_report_line(),
            self.coup_attempt_report_line(),
        ]
