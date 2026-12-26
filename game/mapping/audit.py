"""Диагностика геометрии карты для ручной правки конфигов.

Запуск из корня проекта::

    python -m game.map_audit

Проверяются синхронность JSON-конфигов и встроенных снимков, положение
столиц, центров провинций и поселений относительно суши и регионов,
а также минимальные расстояния между поселениями.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass

import pygame

from game.campaign.state import GameState
from game.core.content import PROJECT_ROOT, load_packaged
from game.mapping import mapview
from game.world.mapdata import (
    CANVAS_H,
    CANVAS_W,
    CAPITAL_ANCHORS,
    LAND_HOLES,
    LAND_SHAPES,
    REGION_SHAPES,
)
from game.world.nations import NATION_ORDER
from game.world.settlements import build_settlements


@dataclass(frozen=True)
class MapIssue:
    """Одна находка диагностики карты."""

    severity: str
    kind: str
    message: str

    def __str__(self) -> str:
        """Строка отчёта в формате ``[severity] kind: message``."""

        return f"[{self.severity}] {self.kind}: {self.message}"


class MapAudit:
    """Проверяет канон карты и подсказывает, что именно поправить."""

    def __init__(self, *, min_settlement_distance: float = 6.0) -> None:
        """Готовит эталонную карту и порог предупреждения о тесноте поселений."""

        self.chart = pygame.Rect(0, 0, CANVAS_W, CANVAS_H)
        self.min_settlement_distance = min_settlement_distance
        self.raw_shapes = {
            key: mapview.polygon(self.chart, list(points), iterations=0)
            for key, points in REGION_SHAPES.items()
        }

    def run(self) -> list[MapIssue]:
        """Возвращает список ошибок и предупреждений."""

        issues: list[MapIssue] = []
        issues.extend(self._check_config_sync())
        issues.extend(self._check_regions())
        issues.extend(self._check_capitals())
        issues.extend(self._check_provinces())
        issues.extend(self._check_settlements())
        return issues

    def _check_config_sync(self) -> list[MapIssue]:
        issues: list[MapIssue] = []
        for name in ("map", "provinces"):
            path = PROJECT_ROOT / "configs" / f"{name}.json"
            try:
                config = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                issues.append(MapIssue("error", "config", f"{path}: {exc}"))
                continue
            if config != load_packaged(name):
                issues.append(
                    MapIssue(
                        "error",
                        "config",
                        f"configs/{name}.json не совпадает с "
                        f"game/defaults/{name}.json",
                    )
                )
        return issues

    def _check_regions(self) -> list[MapIssue]:
        issues: list[MapIssue] = []
        missing = set(NATION_ORDER) - set(REGION_SHAPES)
        extra = set(REGION_SHAPES) - set(NATION_ORDER)
        if missing:
            issues.append(
                MapIssue(
                    "error",
                    "regions",
                    f"нет регионов для держав: {', '.join(sorted(missing))}",
                )
            )
        if extra:
            issues.append(
                MapIssue(
                    "warning",
                    "regions",
                    f"лишние регионы: {', '.join(sorted(extra))}",
                )
            )
        return issues

    def _check_capitals(self) -> list[MapIssue]:
        issues: list[MapIssue] = []
        for key in NATION_ORDER:
            point = CAPITAL_ANCHORS.get(key)
            if point is None:
                issues.append(
                    MapIssue("error", "capital", f"{key}: нет якоря столицы")
                )
                continue
            issues.extend(
                self._check_point(
                    f"столица {key}",
                    point,
                    key,
                    kind="capital",
                )
            )
        return issues

    def _check_provinces(self) -> list[MapIssue]:
        issues: list[MapIssue] = []
        for province in GameState().provinces:
            if province.tier == "capital" and province.owner in CAPITAL_ANCHORS:
                point = CAPITAL_ANCHORS[province.owner]
            else:
                point = (
                    (province.x + province.w / 2) / CANVAS_W,
                    (province.y + province.h / 2) / CANVAS_H,
                )
            issues.extend(
                self._check_point(
                    f"провинция {province.key}",
                    point,
                    province.owner,
                    kind="province",
                )
            )
        return issues

    def _check_settlements(self) -> list[MapIssue]:
        issues: list[MapIssue] = []
        settlements = build_settlements(GameState().provinces)
        for settlement in settlements:
            issues.extend(
                self._check_point(
                    f"поселение {settlement.key}",
                    (settlement.nx, settlement.ny),
                    settlement.owner,
                    kind="settlement",
                )
            )
        for index, first in enumerate(settlements):
            for second in settlements[index + 1 :]:
                distance = math.hypot(
                    (first.nx - second.nx) * CANVAS_W,
                    (first.ny - second.ny) * CANVAS_H,
                )
                if distance < self.min_settlement_distance:
                    issues.append(
                        MapIssue(
                            "warning",
                            "spacing",
                            f"{first.key} и {second.key}: {distance:.1f}px",
                        )
                    )
        return issues

    def _check_point(
        self,
        label: str,
        point: tuple[float, float],
        owner: str,
        *,
        kind: str,
    ) -> list[MapIssue]:
        position = mapview.point(self.chart, *point)
        issues: list[MapIssue] = []
        if not mapview.point_on_land(
            self.chart, position, LAND_SHAPES, LAND_HOLES
        ):
            issues.append(MapIssue("error", kind, f"{label}: точка в море"))
        shape = self.raw_shapes.get(owner)
        if shape is None:
            issues.append(
                MapIssue("error", kind, f"{label}: неизвестный регион {owner}")
            )
        elif not mapview.point_in_polygon(position, shape):
            issues.append(
                MapIssue(
                    "error",
                    kind,
                    f"{label}: точка вне региона {owner}",
                )
            )
        return issues


def main() -> int:
    """Печатает отчёт и возвращает код выхода."""

    issues = MapAudit().run()
    errors = [issue for issue in issues if issue.severity == "error"]
    for issue in issues:
        print(issue)
    print(
        f"Итог: {len(errors)} ошибок, "
        f"{len(issues) - len(errors)} предупреждений"
    )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
