"""Инфляция золотых цен: прозрачный детерминированный множитель.

Параметры формулы живут в ``configs/projects.json → inflation``. Инфляция
растёт от трёх независимых источников:

* избыток золота в казне сверх ``free_gold`` (шаг ``gold_step`` даёт
  ``gold_step_rate``);
* каждое завершённое проектное сооружение или операция (``project_rate``);
* избыток людских ресурсов сверх ``free_manpower`` (шаг ``manpower_step``
  даёт ``manpower_step_rate``).

Сумма ограничена сверху ``max_inflation``. На старте (казны и людей ровно
на пороге, завершённых проектов нет) инфляция равна нулю, а множитель — 1.0.
Модуль не зависит от pygame и не хранит состояние: множитель всегда
пересчитывается из текущих показателей партии.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from game.politics.projects.catalog import CATALOG

if TYPE_CHECKING:
    from game.campaign.state import GameState


def completed_project_count(state: GameState) -> int:
    """Число завершённых проектов в провинциях игрока."""

    from game.politics.projects.operations import active_records

    return sum(1 for _building, _record in active_records(state))


def inflation_parts(state: GameState) -> dict[str, float]:
    """Слагаемые инфляции и итоговая доля (0.0 — цены без наценки)."""

    rules = CATALOG.inflation
    money = max(0.0, float(state.metrics.money))
    gold_pressure = (
        max(0.0, money - rules.free_gold) / rules.gold_step * rules.gold_step_rate
    )
    project_pressure = completed_project_count(state) * rules.project_rate
    manpower = max(0, int(state.metrics.total_manpower))
    manpower_pressure = (
        max(0, manpower - rules.free_manpower)
        / rules.manpower_step
        * rules.manpower_step_rate
    )
    total = gold_pressure + project_pressure + manpower_pressure
    return {
        "gold": max(0.0, gold_pressure),
        "projects": max(0.0, project_pressure),
        "manpower": max(0.0, manpower_pressure),
        "inflation": min(rules.max_inflation, max(0.0, total)),
    }


def inflation_rate(state: GameState) -> float:
    """Текущая инфляция как доля (0.0 — нулевая, 0.25 — рост цен на 25%)."""

    return inflation_parts(state)["inflation"]


def inflation_multiplier(state: GameState) -> float:
    """Множитель золотых цен: ``1.0 + inflation_rate(state)``."""

    return 1.0 + inflation_rate(state)


def inflated_money(state: GameState, base_cost: int) -> int:
    """Золотая цена с учётом инфляции, округлённая до целого золота."""

    if base_cost <= 0:
        return 0
    return round(base_cost * inflation_multiplier(state))


def inflated_price(state: GameState, money: int, mana: int) -> tuple[int, int]:
    """Пара ``(золото, мана)``: инфляция затрагивает только золотую часть."""

    return inflated_money(state, money), int(mana)
