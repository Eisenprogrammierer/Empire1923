"""Таблицы ассетов: координаты спрайтов, пути гербов и значки.

Выделено из ``game.presentation.assets`` как чистые данные без pygame:
листы рельефа и интерфейса, карты значков и гербов. Модуль можно
проверять и использовать отдельно от отрисовки.
"""

from __future__ import annotations

# Спрайты листа terrain/рельефа ``assets/map_tiles.png``.
TILE_RECTS: dict[str, tuple[int, int, int, int]] = {
    "mountain_big": (24, 3, 318, 260),
    "mountain_range": (805, 19, 386, 255),
    "mountain_mid": (381, 87, 155, 136),
    "mountain_small": (575, 140, 113, 71),
    "mountain_small2": (715, 151, 76, 50),
    "mountain_peaks": (1693, 84, 58, 85),
    "hills": (54, 314, 200, 132),
    "hills_low": (295, 319, 178, 80),
    "lake_big": (511, 294, 281, 159),
    "lake_mid": (813, 325, 188, 96),
    "lake_small": (1037, 325, 88, 68),
    "cliff": (1162, 330, 177, 53),
    "canyon": (1364, 294, 135, 90),
    "range_coast": (1496, 271, 250, 132),
    "forest": (614, 464, 284, 247),
    "oak": (49, 495, 171, 185),
    "tree_small": (271, 530, 54, 60),
    "tree_mid": (348, 512, 86, 97),
    "grove": (463, 512, 106, 97),
    "pines": (1082, 467, 167, 148),
    "pine_small": (946, 501, 36, 74),
    "pine_mid": (1013, 525, 29, 57),
    "houses": (1671, 521, 210, 52),
    "house1": (1671, 521, 39, 50),
    "house2": (1717, 521, 39, 50),
    "house3": (1762, 511, 44, 61),
    "house4": (1817, 522, 64, 51),
    "bridge1": (1298, 522, 68, 48),
    "bridge2": (1384, 522, 68, 48),
    "river_long": (637, 779, 713, 132),
    "river_bend": (27, 776, 187, 155),
    "river_mid": (273, 810, 306, 77),
    "river_right": (1382, 762, 258, 145),
}

# Спрайты набора ``assets/rpg_gui_v1/RPG_GUI_v1.png``.
GUI_RECTS: dict[str, tuple[int, int, int, int]] = {
    "bar": (13, 126, 285, 56),
    "bar_hover": (13, 204, 285, 56),
    "bar_accent": (13, 282, 285, 56),
    "bar_dim": (13, 360, 285, 56),
    "bar_plain": (39, 126, 220, 56),
    "bar_plain_hover": (39, 204, 220, 56),
    "bar_plain_accent": (39, 282, 220, 56),
    "bar_plain_dim": (39, 360, 220, 56),
    "wood_plaque": (117, 450, 82, 82),
    "wood_small": (38, 487, 46, 46),
    "coin1": (18, 14, 22, 22),
    "coin2": (53, 14, 22, 22),
    "coin3": (88, 14, 22, 22),
    "seal_square": (148, 13, 24, 24),
    "check": (148, 56, 28, 25),
    "check_gold": (193, 56, 28, 25),
    "check_done": (238, 56, 28, 25),
    "unit_infantry": (326, 17, 29, 30),
    "unit_cavalry": (422, 17, 30, 29),
    "unit_artillery": (560, 17, 29, 30),
    "unit_mages": (656, 17, 30, 29),
    "shield_player": (378, 257, 36, 38),
    "shield_raven": (460, 257, 38, 36),
    "shield_gallen": (540, 256, 36, 38),
    "rune_a": (382, 318, 29, 30),
    "rune_b": (464, 319, 30, 29),
    "rune_c": (542, 317, 29, 30),
    "rune_d": (620, 317, 30, 29),
}

NATION_SPRITES = {
    "player": "shield_player",
    "raven": "shield_raven",
    "gallen": "shield_gallen",
}

# Гербы держав из ``assets/coats_of_arms``. Ключи совпадают с ``NATIONS``;
# если файла нет, ``coat()`` возвращает ``None`` и экран рисует значок/фоллбек.
COATS_DIR = "coats_of_arms"
NATION_COATS: dict[str, str] = {
    "player": "empire.jpg",
    "raven": "republic.jpg",
    "gallen": "commonwealth.jpg",
    "entente": "antanta.jpg",
    "russy": "federation.jpg",
    "ildoa": "ildoa.jpg",
    "dacia": "principality.jpg",
    "waldstatte": "waldstatte.png",
}

# Векторные значки из каталогов ``assets/icons*``. Пути задаются
# относительно ``<корень>/000000/transparent/1x1/`` без расширения ``.png``;
# ``icon()`` сам ищет файл во всех перечисленных каталогах. Порядок важен:
# прежние каталоги идут первыми, чтобы одноимённые значки не менялись.
ICON_SUBDIR = "000000/transparent/1x1"
ICON_ROOTS = (
    "icons",
    "icons_machines",
    "icons_building",
    "icons_police",
    "icons_vehicles",
    "icons_boats",
    "icons_crosses",
    "icons_guns",
    "icons_sea",
)

ICON_FILES: dict[str, str] = {
    # Ресурсы и общие действия.
    "money": "delapouite/stockpiles",
    "manpower": "skoll/stahlhelm",
    "mana": "sbed/tesla",
    "develop": "lorc/gears",
    "tax": "delapouite/stockpiles",
    "population": "delapouite/family-house",
    "provinces": "delapouite/village",
    "chronicle": "lorc/tattered-banner",
    "relation": "delapouite/congress",
    "buildings": "delapouite/crane",
    "saves": "delapouite/stockpiles",
    "save_auto": "lorc/clockwork",
    "back": "delapouite/stairs",
    "continue": "delapouite/stairs",
    "new_game": "delapouite/tower-flag",
    "exit": "delapouite/exit-door",
    "reset": "lorc/lever",
    "communication": "delapouite/walkie-talkie",
    "orders": "delapouite/tower-flag",
}

RESOURCE_ICONS: dict[str, str] = {
    "money": "delapouite/stockpiles",
    "mana": "sbed/tesla",
    "manpower": "skoll/stahlhelm",
}

NAV_ICONS: dict[str, str] = {
    "map": "delapouite/village",
    "economy": "delapouite/bank",
    "army": "cathelineau/great-war-tank",
    "magic": "sbed/tesla",
    "council": "delapouite/walkie-talkie",
    "decisions": "delapouite/tower-flag",
    "nations": "delapouite/medieval-pavilion",
    "world": "caro-asercion/astrolabe",
    "diplomacy": "delapouite/congress",
    "strategy": "lord-berandas/diagram",
    "institutions": "lorc/capitol",
    "projects": "delapouite/crane",
    "politics": "delapouite/ancient-columns",
}

UNIT_ICONS: dict[str, str] = {
    "infantry": "skoll/lee-enfield",
    "cavalry": "delapouite/knight-banner",
    "artillery": "quoting/field-gun",
    "mages": "sbed/tesla",
    "engineers": "skoll/trench-spade",
    "stormtroopers": "skoll/mp-40",
    "guards": "delapouite/templar-shield",
    "tank": "cathelineau/great-war-tank",
    "air": "skoll/airplane",
    "alchemists": "delapouite/holy-hand-grenade",
}

SPELL_ICONS: dict[str, str] = {
    "morning_prayer": "lorc/sunrise",
    "battle_blessing": "delapouite/jerusalem-cross",
    "grace_prayer": "caro-asercion/ophanim",
    "ward_prayer": "delapouite/templar-shield",
    "abundance_ritual": "delapouite/granary",
    "steel_ritual": "skoll/bayonet",
    "arcane_ritual": "lorc/magic-gate",
    "withered_harvest": "lorc/arson",
    "broken_banner": "lorc/broken-ribbon",
    "evil_eye": "lorc/skull-crossed-bones",
    "famine_shadow": "sbed/health-decrease",
    "numbing_sorcery": "delapouite/stun-grenade",
    "fate_wheel": "caro-asercion/spinning-wheel",
}

DECISION_CATEGORY_ICONS: dict[str, str] = {
    "Казна": "delapouite/stockpiles",
    "Провинции": "delapouite/village",
    "Армия": "cathelineau/great-war-tank",
    "Магия": "sbed/tesla",
    "Указы": "lorc/tattered-banner",
    "Ведомства": "lorc/capitol",
}

DIPLOMACY_ICONS: dict[str, str] = {
    "gift": "delapouite/stockpiles",
    "trade": "delapouite/cargo-ship",
    "truce": "delapouite/congress",
    "tribute": "delapouite/stockpiles",
}

STRATEGY_ICONS: dict[str, str] = {
    "economy": "delapouite/bank",
    "military": "quoting/field-gun",
    "magic": "lorc/magic-portal",
    "diplomacy": "delapouite/congress",
    "mobilization": "delapouite/barracks-tent",
    "industry": "delapouite/factory",
    "fortification": "delapouite/rempart",
    "arcane": "caro-asercion/orrery",
}

NATION_ICONS: dict[str, str] = {
    "player": "skoll/balkenkreuz",
    "raven": "delapouite/medieval-pavilion",
    "gallen": "delapouite/castle",
    "entente": "lorc/tattered-banner",
    "russy": "skoll/allied-star",
    "ildoa": "skoll/allied-star",
    "dacia": "delapouite/medieval-pavilion",
    "waldstatte": "lorc/tattered-banner",
}

WOOD_BACKGROUND = "rpg_gui_v1/wood background.png"
PAPER_BACKGROUND = "rpg_gui_v1/paper background.png"
GUI_SHEET = "rpg_gui_v1/RPG_GUI_v1.png"
TILES_SHEET = "map_tiles.png"
PARCHMENT_MAP = "map_pergament.png"
