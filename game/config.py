"""Константы интерфейса: размеры, палитра, подписи."""

from __future__ import annotations

from game.politics.actions import CATALOG as _POLITICS
from game.politics.laws import CATALOG as _LAWS

WIDTH = 1280
HEIGHT = 800
FPS = 60
TITLE = "Империя 1923 — гранд-стратегия"
LAWS_TOP_BAR_LABEL = _LAWS.screen["topbar_label"]
LAWS_TOP_BAR_ICON = _LAWS.screen["topbar_icon"]

TOPBAR_H = 52
NAV_W = 192
MARGIN = 16
PANEL_GAP = 14
RADIUS = 10

# Палитра
BG = (16, 18, 24)
BG_LIGHT = (22, 25, 34)
PANEL = (27, 31, 41)
PANEL_ALT = (33, 38, 50)
PANEL_HOVER = (43, 50, 66)
BORDER = (62, 71, 92)
BORDER_STRONG = (88, 100, 126)
TEXT = (228, 232, 240)
TEXT_DIM = (148, 158, 178)
TEXT_FAINT = (100, 110, 130)
GOLD = (214, 178, 96)
GOLD_DARK = (150, 120, 60)
MONEY = (226, 196, 96)
MANPOWER = (146, 196, 152)
MANA = (112, 156, 245)
DANGER = (206, 92, 92)
OK = (116, 200, 140)
WARNING = (222, 170, 88)
SHADOW = (8, 9, 13)

# Псевдо-карта
TERRAIN_COLORS = {
    "plains": (74, 82, 58),
    "forest": (52, 72, 54),
    "mountains": (72, 74, 82),
    "coast": (54, 70, 88),
    "lake": (48, 68, 84),
    "river": (58, 76, 62),
}
MAP_SEA = (24, 34, 46)

NAV_ITEMS = (
    ("map", "Провинции", "1"),
    ("economy", "Экономика", "2"),
    ("army", "Армия", "3"),
    ("magic", "Магия", "4"),
    ("council", "Совет", "5"),
    ("decisions", "Решения", "6"),
    ("nations", "Державы", "7"),
    ("world", "Карта мира", "8"),
    ("diplomacy", "Дипломатия", "9"),
    ("strategy", "Штаб", "0"),
    ("institutions", "Ведомства", "-"),
    ("projects", "Проекты", "="),
    ("politics", _POLITICS.screen["support_title"], "P"),
)
