"""Экран Министерства обороны: конструктор подразделений и академии."""

from __future__ import annotations

import pygame

from game.army import military
from game.army.military import CATALOG, FormationType
from game.army.units import UNITS
from game.core.content import render
from game.presentation import ui
from game.society import demography as demography_cfg

_SCREEN = CATALOG.screen
TAB_H = 40
TAB_GAP = 8
BODY_TOP = 110
SELECTOR_H = 34
SELECTOR_GAP = 10
HINT_H = 18
COLUMN_TOP = 68
LEFT_PANEL_W = 300
RIGHT_GAP = 12
DETAILS_H = 268
ACTION_ROW_H = 44
TYPE_BUTTON_H = 33
TYPE_BUTTON_GAP = 4
ROW_H = 34
ROW_GAP = 4
SECTION_H = 24
BUTTON_H = 26
DISBAND_W = 150
MOVE_W = 132
TOGGLE_W = 104
CREATE_W = 236
ATTACK_W = 300
TARGET_W = 300
ACADEMY_BUTTON_W = 180
ACADEMY_ROW_H = 154
ACADEMY_GAP = 12
ASSIGN_W = 220
FORMATION_SELECT_W = 380
SCROLL_STEP = 56
COMP_HEADER_Y = 76
COMP_SEX_Y = 108
COMP_AGE_Y = 140
COMP_AGE_STEP = 32
COMP_ROW_H = 28
COMP_BUTTON_W = 84
COMP_BUTTON_GAP = 4
COMP_GROUP_GAP = 8
PRESET_SEX_W = 160
PRESET_AGE_W = 190
PRESET_TITLE_W = 180
SHARE_FIELD_W = 60
SHARE_FIELD_H = 26


class MilitaryScreenBase:
    """Базовая часть экрана обороны: состояние, выбор и пропорции."""

    def __init__(self, app) -> None:
        """Создаёт экран, статические кнопки и области разметки."""

        super().__init__(app)
        content = self.content_rect()
        self.active_key = CATALOG.initial_tab
        self.scroll = 0.0
        self.academy_scroll = 0.0
        self._dragging_scroll = False
        self.selected_district_key = ""
        self.target_key = ""
        self.selected_type = ""
        self.selected_units: set[int] = set()
        self.selected_children: set[str] = set()
        self.sex_shares: dict[str, int] = demography_cfg.default_shares("sex")
        self.age_shares: dict[str, int] = demography_cfg.default_shares("age")
        self.composition_touched = False
        self.assignment_formation_id = ""
        self._constructor_content_height = 0.0
        self._academy_content_height = 0.0
        self._items: list[dict[str, object]] = []
        self._create_reason = ""
        self._create_price_text = ""

        self.tab_buttons: list[tuple[str, ui.Button]] = []
        self._build_tabs(content)
        self.body_rect = pygame.Rect(
            content.left,
            content.top + BODY_TOP,
            content.width,
            content.height - BODY_TOP,
        )
        body = self.body_rect
        self.selectors_rect = pygame.Rect(
            body.left + 16, body.top + 10, body.width - 32, SELECTOR_H
        )
        self.hint_rect = pygame.Rect(
            body.left + 16, body.top + 48, body.width - 32, HINT_H
        )
        self.columns_rect = pygame.Rect(
            body.left + 16,
            body.top + COLUMN_TOP,
            body.width - 32,
            body.height - COLUMN_TOP - 8,
        )
        self.left_rect = pygame.Rect(
            self.columns_rect.left,
            self.columns_rect.top,
            LEFT_PANEL_W,
            self.columns_rect.height,
        )
        self.right_rect = pygame.Rect(
            self.left_rect.right + RIGHT_GAP,
            self.columns_rect.top,
            self.columns_rect.right - self.left_rect.right - RIGHT_GAP,
            self.columns_rect.height,
        )
        self.details_rect = pygame.Rect(
            self.right_rect.left,
            self.right_rect.top,
            self.right_rect.width,
            DETAILS_H,
        )
        self.action_rect = pygame.Rect(
            self.right_rect.left,
            self.right_rect.bottom - ACTION_ROW_H + 8,
            self.right_rect.width,
            ACTION_ROW_H - 8,
        )
        self.list_view_rect = pygame.Rect(
            self.right_rect.left,
            self.details_rect.bottom + 8,
            self.right_rect.width,
            self.action_rect.top - self.details_rect.bottom - 16,
        )
        self.academies_view_rect = pygame.Rect(
            body.left + 16,
            body.top + 116,
            body.width - 40,
            body.height - 116 - 12,
        )

        selectors = self.selectors_rect
        self.district_button = ui.Button(
            (selectors.left, selectors.top, 0, SELECTOR_H),
            _SCREEN["no_district"],
            self.cycle_district,
            font_size=12,
        )
        self.target_button = ui.Button(
            (
                selectors.right - ATTACK_W - SELECTOR_GAP - TARGET_W,
                selectors.top,
                TARGET_W,
                SELECTOR_H,
            ),
            _SCREEN["no_attack_target"],
            self.cycle_target,
            font_size=12,
        )
        self.attack_button = ui.Button(
            (
                selectors.right - ATTACK_W,
                selectors.top,
                ATTACK_W,
                SELECTOR_H,
            ),
            _SCREEN["attack_button"],
            self.attack_selected,
            accent=True,
            font_size=13,
        )
        self.district_button.rect.width = (
            self.target_button.rect.left - SELECTOR_GAP - selectors.left
        )

        self.type_buttons: dict[str, ui.Button] = {}
        for index, key in enumerate(CATALOG.formations_order):
            definition = CATALOG.formations[key]
            self.type_buttons[key] = ui.Button(
                (0, 0, LEFT_PANEL_W - 24, TYPE_BUTTON_H),
                definition.name,
                lambda formation_key=key: self.select_type(formation_key),
                font_size=12,
                icon=definition.icon or None,
            )

        self.create_button = ui.Button(
            (
                self.action_rect.right - CREATE_W,
                self.action_rect.top,
                CREATE_W,
                36,
            ),
            _SCREEN["create_label"],
            self.create_selected_type,
            accent=True,
            font_size=14,
        )

        self.sex_button = ui.Button(
            (self.details_rect.left, self.details_rect.bottom - 36, 100, 28),
            _SCREEN["shares_preset_sex_label"],
            self.cycle_sex_shares,
            font_size=11,
        )
        self.age_button = ui.Button(
            (self.details_rect.left, self.details_rect.bottom - 36, 100, 28),
            _SCREEN["shares_preset_age_label"],
            self.cycle_age_shares,
            font_size=11,
        )
        self.share_buttons: dict[tuple[str, str, str], ui.Button] = {}
        for kind in ("sex", "age"):
            for key in demography_cfg.shares_order(kind):
                for direction, delta, text_key in (
                    ("down", -1, "share_decrease_label"),
                    ("up", 1, "share_increase_label"),
                ):
                    self.share_buttons[(kind, key, direction)] = ui.Button(
                        (0, 0, COMP_BUTTON_W, COMP_ROW_H),
                        _SCREEN[text_key],
                        lambda k=kind, cat=key, sign=delta: (
                            self.adjust_share_by_step(k, cat, sign)
                        ),
                        font_size=12,
                    )
        self.shares_step_field = ui.InputField(
            (0, 0, SHARE_FIELD_W, SHARE_FIELD_H),
            "",
            placeholder=_SCREEN["shares_step_placeholder"],
            max_length=3,
            digits_only=True,
            font_size=12,
            on_submit=self._on_shares_step_submit,
        )
        self._share_label_rects: dict[tuple[str, str], pygame.Rect] = {}
        self.composition_step_field = self.shares_step_field

        self.academy_pool_y = body.top + 16
        assign_y = body.top + 48
        self.formation_button = ui.Button(
            (
                body.left + 16,
                assign_y,
                FORMATION_SELECT_W,
                SELECTOR_H,
            ),
            _SCREEN["no_formations"],
            self.cycle_formation,
            font_size=12,
        )
        assign_right = body.right - 16
        self.assign_general_button = ui.Button(
            (assign_right - ASSIGN_W, assign_y, ASSIGN_W, SELECTOR_H),
            _SCREEN["assign_general_label"],
            lambda: self.assign_rank("general"),
            font_size=12,
        )
        self.assign_officer_button = ui.Button(
            (
                self.assign_general_button.rect.left - SELECTOR_GAP - ASSIGN_W,
                assign_y,
                ASSIGN_W,
                SELECTOR_H,
            ),
            _SCREEN["assign_officer_label"],
            lambda: self.assign_rank("officer"),
            font_size=12,
        )
        self.academy_buttons: dict[str, ui.Button] = {}
        for key in CATALOG.academies_order:
            academy = CATALOG.academies[key]
            self.academy_buttons[key] = ui.Button(
                (0, 0, ACADEMY_BUTTON_W, 36),
                _SCREEN["academy_open_label"],
                lambda academy_key=key: self.open_academy(academy_key),
                accent=True,
                font_size=12,
                icon=academy.icon or None,
            )

        self.disband_buttons: dict[str, ui.Button] = {}
        self.move_buttons: dict[str, ui.Button] = {}
        self.select_unit_buttons: dict[int, ui.Button] = {}
        self.select_child_buttons: dict[str, ui.Button] = {}
        self._sync_tabs()
        self._layout_static_buttons()
        self._sync_composition_labels()

    # ------------------------------------------------------------- построение

    def _build_tabs(self, content: pygame.Rect) -> None:
        """Раскладывает вкладки в строку по ширине подписей."""

        tabs = CATALOG.tabs
        gap_total = TAB_GAP * max(0, len(tabs) - 1)
        font_size = 13
        base: list[int] = []
        for candidate in range(13, 8, -1):
            font_size = candidate
            base = [
                ui.Button.required_width(
                    tab.title,
                    self.app.fonts,
                    font_size=candidate,
                    accent=True,
                    icon=tab.icon or None,
                    height=TAB_H,
                )
                for tab in tabs
            ]
            if sum(base) + gap_total <= content.width:
                break
        extra = max(0, content.width - gap_total - sum(base))
        add, remainder = divmod(extra, max(1, len(base)))
        widths = [
            width + add + (1 if index < remainder else 0)
            for index, width in enumerate(base)
        ]
        x = content.left
        y = content.top + 60
        for tab, width in zip(tabs, widths):
            self.tab_buttons.append(
                (
                    tab.key,
                    ui.Button(
                        (x, y, width, TAB_H),
                        tab.title,
                        lambda key=tab.key: self.select_tab(key),
                        font_size=font_size,
                        icon=tab.icon or None,
                    ),
                )
            )
            x += width + TAB_GAP

    def _set_button_label(self, button: ui.Button, label: str) -> None:
        """Ставит подпись кнопки, гарантированно помещающуюся в её ширину."""

        font = self.app.fonts.get(button.font_size, bold=button.accent)
        limit = button.available_label_width()
        if limit > 0 and ui.ellipsize(label, font, limit) != label:
            label = ui.ellipsize(label, font, limit)
        button.label = label

    def _context(self) -> dict[str, str]:
        """Показатели партии для шаблонов экрана."""

        if self.state is None:
            return {}
        return military.build_context(self.state)

    def _sync_tabs(self) -> None:
        for key, button in self.tab_buttons:
            button.accent = key == self.active_key

    def _district_keys(self) -> list[str]:
        """Ключи военных округов, доступных игроку."""

        if self.state is None:
            return []
        return [province.key for province in self.state.player_provinces]

    def _selected_district(self):
        """Текущая выбранная провинция-округ или ``None``."""

        if self.state is None or not self.selected_district_key:
            return None
        return self.state.get_province(self.selected_district_key)

    def _targets(self) -> list:
        """Соседние вражеские округа для выбранного округа."""

        if self.state is None or not self.selected_district_key:
            return []
        return military.attack_targets(self.state, self.selected_district_key)

    def _selected_target(self):
        """Цель наступления или ``None``."""

        targets = self._targets()
        for target in targets:
            if target.key == self.target_key:
                return target
        if targets:
            self.target_key = targets[0].key
            return targets[0]
        self.target_key = ""
        return None

    def _type_definition(self) -> FormationType | None:
        """Выбранный тип подразделения."""

        return CATALOG.formations.get(self.selected_type)

    def _free_units(self) -> list:
        """Свободные бойцы в округе, подходящие выбранному типу."""

        definition = self._type_definition()
        if (
            self.state is None
            or definition is None
            or not definition.base
            or not self.selected_district_key
        ):
            return []
        result = []
        for instance in self.state.unit_instances:
            if (
                instance.owner != "player"
                or instance.district != self.selected_district_key
                or instance.formation_id
            ):
                continue
            unit = UNITS.get(instance.unit_key)
            if unit is None or unit.domain != definition.domain:
                continue
            result.append(instance)
        result.sort(key=lambda item: (item.unit_key, item.id))
        return result

    def _child_formations(self) -> list:
        """Свободные дочерние формирования выбранного типа."""

        definition = self._type_definition()
        if (
            self.state is None
            or definition is None
            or definition.base
            or not self.selected_district_key
        ):
            return []
        return sorted(
            (
                formation
                for formation in self.state.formations
                if formation.owner == "player"
                and formation.district == self.selected_district_key
                and not formation.parent_id
                and formation.type == definition.child_type
            ),
            key=lambda item: item.id,
        )

    def _formations_in_district(self) -> list:
        """Корневые подразделения игрока в выбранном округе."""

        if self.state is None or not self.selected_district_key:
            return []
        return sorted(
            (
                formation
                for formation in self.state.formations
                if formation.owner == "player"
                and formation.district == self.selected_district_key
                and not formation.parent_id
            ),
            key=lambda item: item.id,
        )

    def _player_formations(self) -> list:
        """Все корневые подразделения игрока для назначения выпускников."""

        if self.state is None:
            return []
        return sorted(
            (
                formation
                for formation in self.state.formations
                if formation.owner == "player" and not formation.parent_id
            ),
            key=lambda item: item.id,
        )

    def _selected_assignment_formation(self):
        """Подразделение, выбранное для назначения выпускника."""

        formations = self._player_formations()
        for formation in formations:
            if formation.id == self.assignment_formation_id:
                return formation
        if formations:
            self.assignment_formation_id = formations[0].id
            return formations[0]
        self.assignment_formation_id = ""
        return None

    # --------------------------------------------------------------- действия

    def _shares_text(self, kind: str, shares) -> str:
        """Человекочитаемая строка пропорций пола или возраста."""

        rules = (
            demography_cfg.CATALOG.sexes
            if kind == "sex"
            else demography_cfg.CATALOG.age_groups
        )
        labels = (
            rules.labels
            if kind == "sex"
            else rules.short_labels
        )
        parts = [
            render(
                _SCREEN["share_format"],
                label=labels.get(key, key),
                percent=shares.get(key, 0),
            )
            for key in demography_cfg.shares_order(kind)
        ]
        return _SCREEN["share_separator"].join(parts)

    def _sync_composition_labels(self) -> None:
        """Обновляет подписи кнопок пропорций и раскладывает их."""

        self._set_button_label(
            self.sex_button, _SCREEN["shares_preset_sex_label"]
        )
        self._set_button_label(
            self.age_button, _SCREEN["shares_preset_age_label"]
        )
        for (kind, _key, direction), button in self.share_buttons.items():
            label_key = (
                "share_decrease_label"
                if direction == "down"
                else "share_increase_label"
            )
            self._set_button_label(button, _SCREEN[label_key])
        self._layout_composition()

    def _layout_composition(self) -> None:
        """Раскладывает поле шага, пресеты и кнопки категорий пропорций."""

        rect = self.details_rect
        inner_left = rect.left + 14
        inner_right = rect.right - 14
        header_y = rect.top + COMP_HEADER_Y
        field = self.shares_step_field
        field.rect = pygame.Rect(
            inner_right - SHARE_FIELD_W,
            header_y + 1,
            SHARE_FIELD_W,
            SHARE_FIELD_H,
        )
        preset_x = inner_left + PRESET_TITLE_W
        self.sex_button.rect = pygame.Rect(
            preset_x, header_y, PRESET_SEX_W, COMP_ROW_H
        )
        self.age_button.rect = pygame.Rect(
            self.sex_button.rect.right + 6,
            header_y,
            PRESET_AGE_W,
            COMP_ROW_H,
        )
        available_w = inner_right - inner_left
        self._share_label_rects = {}
        sex_order = demography_cfg.shares_order("sex")
        sex_count = max(1, len(sex_order))
        sex_group_w = (
            available_w - COMP_GROUP_GAP * (sex_count - 1)
        ) // sex_count
        sex_y = rect.top + COMP_SEX_Y
        for index, key in enumerate(sex_order):
            group_x = inner_left + index * (sex_group_w + COMP_GROUP_GAP)
            plus = self.share_buttons[("sex", key, "up")]
            minus = self.share_buttons[("sex", key, "down")]
            plus.rect = pygame.Rect(
                group_x + sex_group_w - COMP_BUTTON_W,
                sex_y,
                COMP_BUTTON_W,
                COMP_ROW_H,
            )
            minus.rect = pygame.Rect(
                plus.rect.left - COMP_BUTTON_GAP - COMP_BUTTON_W,
                sex_y,
                COMP_BUTTON_W,
                COMP_ROW_H,
            )
            self._share_label_rects[("sex", key)] = pygame.Rect(
                group_x,
                sex_y,
                max(1, minus.rect.left - group_x - 6),
                COMP_ROW_H,
            )
        age_y = rect.top + COMP_AGE_Y
        for index, key in enumerate(demography_cfg.shares_order("age")):
            row_y = age_y + index * COMP_AGE_STEP
            plus = self.share_buttons[("age", key, "up")]
            minus = self.share_buttons[("age", key, "down")]
            plus.rect = pygame.Rect(
                inner_right - COMP_BUTTON_W,
                row_y,
                COMP_BUTTON_W,
                COMP_ROW_H,
            )
            minus.rect = pygame.Rect(
                plus.rect.left - COMP_BUTTON_GAP - COMP_BUTTON_W,
                row_y,
                COMP_BUTTON_W,
                COMP_ROW_H,
            )
            self._share_label_rects[("age", key)] = pygame.Rect(
                inner_left,
                row_y,
                max(1, minus.rect.left - inner_left - 8),
                COMP_ROW_H,
            )

    def shares_step(self) -> int:
        """Шаг изменения пропорций из поля ввода в пределах правил."""

        composition = demography_cfg.CATALOG.composition
        raw = self.shares_step_field.text.strip()
        if not raw.isdigit():
            return composition.step
        value = int(raw)
        return max(composition.step_min, min(composition.step_max, value))

    def _on_shares_step_submit(self) -> None:
        """Завершает ввод шага пропорций по Enter."""

        self.shares_step_field.focused = False

    def adjust_share_by_step(
        self, kind: str, category: str, direction: int
    ) -> None:
        """Меняет долю категории на введённый шаг в заданную сторону."""

        sign = 1 if int(direction) >= 0 else -1
        self._adjust_shares(kind, category, sign * self.shares_step())

    @property
    def captures_text(self) -> bool:
        """Перехватывает ли экран цифры для поля шага пропорций."""

        return self.shares_step_field.focused

    def handle_escape(self) -> bool:
        """Снимает фокус с поля шага; иначе ESC открывает паузу."""

        if self.shares_step_field.focused:
            self.shares_step_field.focused = False
            return True
        return False

    def set_composition(
        self, sex_shares=None, age_shares=None
    ) -> None:
        """Задаёт пропорции пола и возраста для создаваемых подразделений."""

        if sex_shares is not None:
            self.sex_shares = demography_cfg.normalize_shares(
                sex_shares, "sex"
            )
        if age_shares is not None:
            self.age_shares = demography_cfg.normalize_shares(
                age_shares, "age"
            )
        self.composition_touched = True

    def cycle_sex_shares(self) -> None:
        """Переключает пресет пропорций мужчин и женщин."""

        self.sex_shares = demography_cfg.cycle_preset(
            self.sex_shares, "sex"
        )
        self.composition_touched = True

    def cycle_age_shares(self) -> None:
        """Переключает пресет пропорций возрастных групп."""

        self.age_shares = demography_cfg.cycle_preset(
            self.age_shares, "age"
        )
        self.composition_touched = True

    cycle_sex_preset = cycle_sex_shares
    cycle_age_preset = cycle_age_shares

    def _adjust_shares(self, kind: str, key: str, delta: int) -> None:
        """Меняет одну долю на шаг, перераспределяя остаток между прочими."""

        order = demography_cfg.shares_order(kind)
        if key not in order:
            raise ValueError(f"неизвестная категория «{key}»")
        current = dict(
            self.sex_shares if kind == "sex" else self.age_shares
        )
        current = demography_cfg.normalize_shares(current, kind)
        target = current[key] + int(delta)
        target = max(target, 0)
        target = min(target, 100)
        real_delta = target - current[key]
        others = [item for item in order if item != key]
        if real_delta > 0:
            remaining = real_delta
            for other in reversed(others):
                take = min(current[other], remaining)
                current[other] -= take
                remaining -= take
            current[key] = target - remaining
        elif real_delta < 0:
            remaining = -real_delta
            current[key] = target
            for other in others:
                add = remaining
                current[other] += add
                remaining = 0
                break
        result = demography_cfg.normalize_shares(current, kind)
        if kind == "sex":
            self.sex_shares = result
        else:
            self.age_shares = result
        self.composition_touched = True

    def adjust_sex_share(self, key: str, delta: int) -> None:
        """Меняет долю пола на указанный шаг."""

        self._adjust_shares("sex", key, delta)

    def adjust_age_share(self, key: str, delta: int) -> None:
        """Меняет долю возрастной группы на указанный шаг."""

        self._adjust_shares("age", key, delta)

    def select_tab(self, key: str) -> None:
        """Переключает вкладку и сбрасывает прокрутку."""

        if key not in CATALOG.tab_keys:
            return
        if key != self.active_key:
            self.active_key = key
            self._dragging_scroll = False
            self.shares_step_field.focused = False
        self._sync_tabs()

    def select_type(self, key: str) -> None:
        """Выбирает тип подразделения в конструкторе."""

        if key not in CATALOG.formations:
            return
        if key != self.selected_type:
            self.selected_type = key
            self.selected_units.clear()
            self.selected_children.clear()
            self.scroll = 0.0

    def cycle_district(self) -> None:
        """Переключает выбранный военный округ по кругу."""

        keys = self._district_keys()
        if not keys:
            self.selected_district_key = ""
            return
        if self.selected_district_key in keys:
            index = keys.index(self.selected_district_key)
            self.selected_district_key = keys[(index + 1) % len(keys)]
        else:
            self.selected_district_key = keys[0]
        self.target_key = ""
        self.selected_units.clear()
        self.selected_children.clear()
        self.scroll = 0.0

    def cycle_target(self) -> None:
        """Переключает соседний вражеский округ для наступления."""

        targets = self._targets()
        if not targets:
            self.target_key = ""
            return
        keys = [target.key for target in targets]
        if self.target_key in keys:
            index = keys.index(self.target_key)
            self.target_key = keys[(index + 1) % len(keys)]
        else:
            self.target_key = keys[0]

    def toggle_unit(self, instance_id: int) -> None:
        """Добавляет или убирает бойца из выбранного состава."""

        if instance_id in self.selected_units:
            self.selected_units.remove(instance_id)
        elif any(instance.id == instance_id for instance in self._free_units()):
            self.selected_units.add(instance_id)

    def toggle_child(self, formation_id: str) -> None:
        """Добавляет или убирает дочернее подразделение из состава."""

        if formation_id in self.selected_children:
            self.selected_children.remove(formation_id)
        elif any(
            formation.id == formation_id
            for formation in self._child_formations()
        ):
            self.selected_children.add(formation_id)

    def create_selected_type(self) -> None:
        """Создаёт подразделение выбранного типа из отмеченных сил."""

        if self.state is None or not self.selected_type:
            return
        definition = self._type_definition()
        if definition is None:
            return
        unit_ids = list(self.selected_units) if definition.base else []
        child_ids = list(self.selected_children) if not definition.base else []
        ok, message = military.create_formation(
            self.state,
            self.selected_type,
            self.selected_district_key,
            unit_ids=unit_ids,
            child_ids=child_ids,
            sex_shares=(
                self.sex_shares if self.composition_touched else None
            ),
            age_shares=(
                self.age_shares if self.composition_touched else None
            ),
        )
        self.notify(message, error=not ok)
        if ok:
            self.selected_units.clear()
            self.selected_children.clear()
            self.scroll = 0.0

    def attack_selected(self) -> None:
        """Начинает бой за выбранный соседний вражеский округ."""

        if self.state is None:
            return
        target = self._selected_target()
        if target is None:
            self.notify(_SCREEN["no_attack_target"], error=True)
            return
        source_key = self.selected_district_key
        ok, message = military.attack_district(
            self.state, source_key, target.key
        )
        self.notify(message, error=not ok)
        if ok:
            self.selected_district_key = target.key
            self.target_key = ""
            self.selected_units.clear()
            self.selected_children.clear()
            self.scroll = 0.0

    def cycle_formation(self) -> None:
        """Переключает подразделение для назначения выпускника."""

        formations = self._player_formations()
        if not formations:
            self.assignment_formation_id = ""
            return
        ids = [formation.id for formation in formations]
        if self.assignment_formation_id in ids:
            index = ids.index(self.assignment_formation_id)
            self.assignment_formation_id = ids[(index + 1) % len(ids)]
        else:
            self.assignment_formation_id = ids[0]

    def assign_rank(self, rank: str) -> None:
        """Назначает выпускника академии в выбранное подразделение."""

        if self.state is None:
            return
        formation = self._selected_assignment_formation()
        formation_id = formation.id if formation is not None else ""
        ok, message = military.assign_graduate(
            self.state, formation_id, rank
        )
        self.notify(message, error=not ok)

    def open_academy(self, key: str) -> None:
        """Открывает выбранную офицерскую академию."""

        if self.state is None:
            return
        ok, message = military.open_academy(self.state, key)
        self.notify(message, error=not ok)
