"""Нормализация и строгая проверка состояния законов для сохранений.

Функции работают со списками ``ActiveLaw`` и ``LawBill`` из состояния
партии: ``normalize_*`` безопасно чистят значения в памяти, а ``parse_*``
строго проверяют JSON сейва и бросают ``ValueError`` при повреждении.
Модуль не зависит от pygame.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from game.core.validation import sequence
from game.politics.laws.catalog import (
    CATALOG,
    ActiveLaw,
    LawBill,
    LawDefinition,
)


def _record_to_active(item: Any) -> ActiveLaw | None:
    if isinstance(item, ActiveLaw):
        return item
    if isinstance(item, Mapping):
        try:
            return ActiveLaw.from_dict(dict(item))
        except ValueError:
            return None
    return None


def _record_to_bill(item: Any) -> LawBill | None:
    if isinstance(item, LawBill):
        return item
    if isinstance(item, Mapping):
        try:
            return LawBill.from_dict(dict(item))
        except ValueError:
            return None
    return None


def _law_key(item: object) -> str:
    """Ключ закона из ActiveLaw, строки или записи сохранения."""

    if isinstance(item, str):
        return item
    if isinstance(item, Mapping):
        return str(item.get("law", ""))
    return str(getattr(item, "law", ""))


def active_conflict_law(
    law_key: str, active_laws: Any
) -> LawDefinition | None:
    """Действующий закон, взаимоисключающий указанный закон."""

    definition = CATALOG.law(law_key)
    if definition is None:
        return None
    for item in active_laws or ():
        other_key = _law_key(item)
        if not other_key or other_key == law_key:
            continue
        other = CATALOG.law(other_key)
        if other is None:
            continue
        if definition.conflicts_with(other_key) or other.conflicts_with(
            law_key
        ):
            return other
    return None


def pending_conflict_law(
    law_key: str, law_bills: Any
) -> LawDefinition | None:
    """Законопроект о принятии закона, конфликтующий с указанным."""

    definition = CATALOG.law(law_key)
    if definition is None:
        return None
    for bill in law_bills or ():
        if not isinstance(bill, LawBill):
            continue
        if bill.law == law_key or bill.kind != "enact":
            continue
        other = CATALOG.law(bill.law)
        if other is None:
            continue
        if definition.conflicts_with(bill.law) or other.conflicts_with(
            law_key
        ):
            return other
    return None


def missing_required_law(
    law_key: str, active_laws: Any
) -> LawDefinition | None:
    """Первый требуемый закон, которого нет среди действующих."""

    definition = CATALOG.law(law_key)
    if definition is None:
        return None
    active = {_law_key(item) for item in active_laws or ()}
    for required in definition.requires:
        if required not in active:
            return CATALOG.law(required)
    return None


def active_dependent_law(
    law_key: str, active_laws: Any
) -> LawDefinition | None:
    """Действующий закон, который требует указанный закон."""

    for item in active_laws or ():
        other_key = _law_key(item)
        if not other_key or other_key == law_key:
            continue
        other = CATALOG.law(other_key)
        if other is not None and law_key in other.requires:
            return other
    return None


def active_complement_law(
    law_key: str, active_laws: Any
) -> LawDefinition | None:
    """Действующий закон, дополняющий указанный (в порядке JSON)."""

    definition = CATALOG.law(law_key)
    if definition is None:
        return None
    active = {_law_key(item) for item in active_laws or ()}
    for partner in definition.complements:
        if partner == law_key or partner not in active:
            continue
        other = CATALOG.law(partner)
        if other is not None:
            return other
    return None


def normalize_active_laws(raw: Any) -> list[ActiveLaw]:
    """Оставляет совместимые действующие законы без повторов по порядку.

    Конфликтующие и лишившиеся требуемого закона записи отбрасываются:
    так старые сохранения автоматически приводятся к допустимому набору.
    """

    if not isinstance(raw, (list, tuple)):
        return []
    cleaned: list[ActiveLaw] = []
    seen: set[str] = set()
    for item in raw:
        law = _record_to_active(item)
        if law is None or CATALOG.law(law.law) is None:
            continue
        if law.law in seen:
            continue
        if active_conflict_law(law.law, cleaned) is not None:
            continue
        seen.add(law.law)
        cleaned.append(law)
    while True:
        active = {law.law for law in cleaned}
        kept = [
            law
            for law in cleaned
            if set(CATALOG.law(law.law).requires) <= active
        ]
        if len(kept) == len(cleaned):
            return kept
        cleaned = kept


def normalize_law_bills(
    raw: Any, active_laws: list[ActiveLaw] | tuple[ActiveLaw, ...] | None = None
) -> list[LawBill]:
    """Оставляет корректные законопроекты, согласованные с законами.

    Несовместимые с действующими законами, недостающие по требованиям и
    взаимно конфликтующие законопроекты отбрасываются, как и отмены законов,
    на которых держатся другие действующие законы.
    """

    if not isinstance(raw, (list, tuple)):
        return []
    active = normalize_active_laws(active_laws or [])
    active_keys = {law.law for law in active}
    cleaned: list[LawBill] = []
    pending_enacts: list[LawBill] = []
    seen: set[str] = set()
    for item in raw:
        bill = _record_to_bill(item)
        if bill is None or CATALOG.law(bill.law) is None:
            continue
        if bill.law in seen:
            continue
        if bill.kind == "enact":
            if bill.law in active_keys:
                continue
            if active_conflict_law(bill.law, active) is not None:
                continue
            if pending_conflict_law(bill.law, pending_enacts) is not None:
                continue
            if missing_required_law(bill.law, active) is not None:
                continue
            pending_enacts.append(bill)
        else:
            if bill.law not in active_keys:
                continue
            if active_dependent_law(bill.law, active) is not None:
                continue
        seen.add(bill.law)
        cleaned.append(bill)
    return cleaned


def parse_active_laws(raw: Any, turn: int) -> list[ActiveLaw]:
    """Строго разбирает ``active_laws`` из сохранения."""

    items = sequence(raw, "состояние: active_laws")
    result: list[ActiveLaw] = []
    seen: set[str] = set()
    for index, item in enumerate(items):
        where = f"состояние: active_laws[{index}]"
        if not isinstance(item, dict):
            raise ValueError(f"{where}: ожидался JSON-объект")
        if "turns_active" not in item and "enacted_turn" in item:
            # Старые сохранения не хранили прогресс силы: выводим его из ходов.
            try:
                from_dict = dict(item)
                enacted = int(from_dict["enacted_turn"])
                from_dict["turns_active"] = max(1, turn - enacted + 1)
            except (TypeError, ValueError):
                from_dict = item
        else:
            from_dict = item
        try:
            law = ActiveLaw.from_dict(from_dict)
        except ValueError as exc:
            raise ValueError(f"{where}: {exc}") from exc
        if CATALOG.law(law.law) is None:
            raise ValueError(f"{where}: неизвестный закон «{law.law}»")
        if law.law in seen:
            raise ValueError(f"{where}: закон «{law.law}» уже указан")
        if law.enacted_turn > turn:
            raise ValueError(
                f"{where}: ход вступления {law.enacted_turn} позже "
                f"текущего хода {turn}"
            )
        elapsed = turn - law.enacted_turn + 1
        if law.turns_active > elapsed:
            raise ValueError(
                f"{where}: число ходов действия {law.turns_active} больше "
                f"доступного {elapsed}"
            )
        seen.add(law.law)
        result.append(law)
    return result


def _expected_review_turns(bill: LawBill) -> int:
    definition = CATALOG.law(bill.law)
    assert definition is not None
    turns = (
        definition.review_turns
        if bill.kind == "enact"
        else definition.repeal_review_turns
    )
    return max(1, int(turns))


def parse_law_bills(
    raw: Any,
    active_laws: list[ActiveLaw],
    turn: int,
    *,
    legacy_active: Any = (),
) -> list[LawBill]:
    """Строго разбирает ``law_bills`` из сохранения.

    ``legacy_active`` перечисляет законы, отброшенные при миграции старого
    набора как несовместимые: законопроекты о них разбираются структурно и
    затем отфильтровываются ``normalize_law_bills``.
    """

    items = sequence(
        raw, "состояние: law_bills", non_empty=False
    )
    active = {law.law for law in active_laws}
    legacy = {str(key) for key in legacy_active}
    result: list[LawBill] = []
    seen: set[str] = set()
    for index, item in enumerate(items):
        where = f"состояние: law_bills[{index}]"
        if not isinstance(item, dict):
            raise ValueError(f"{where}: ожидался JSON-объект")
        try:
            bill = LawBill.from_dict(item)
        except ValueError as exc:
            raise ValueError(f"{where}: {exc}") from exc
        definition = CATALOG.law(bill.law)
        if definition is None:
            raise ValueError(f"{where}: неизвестный закон «{bill.law}»")
        if bill.law in seen:
            raise ValueError(f"{where}: закон «{bill.law}» уже внесён")
        if bill.proposed_turn > turn:
            raise ValueError(
                f"{where}: ход внесения {bill.proposed_turn} позже "
                f"текущего хода {turn}"
            )
        expected = _expected_review_turns(bill)
        if bill.decision_turn - bill.proposed_turn != expected:
            raise ValueError(
                f"{where}: срок решения должен равняться {expected} ходам"
            )
        if bill.kind == "enact" and bill.law in active:
            raise ValueError(
                f"{where}: закон «{bill.law}» уже действует"
            )
        if (
            bill.kind == "repeal"
            and bill.law not in active
            and bill.law not in legacy
        ):
            raise ValueError(
                f"{where}: отменяемый закон «{bill.law}» не действует"
            )
        seen.add(bill.law)
        result.append(bill)
    return result


def normalize_laws_state(
    active_laws: Any, law_bills: Any
) -> tuple[list[ActiveLaw], list[LawBill]]:
    """Нормализует оба списка состояния законов согласованно."""

    active = normalize_active_laws(active_laws)
    bills = normalize_law_bills(law_bills, active)
    return active, bills


def advance_active_laws(active_laws: list[ActiveLaw]) -> None:
    """Увеличивает прогресс силы всех действующих законов на ход."""

    for law in active_laws:
        if isinstance(law, ActiveLaw):
            law.turns_active = law.turns_active + 1


def initial_laws_state(turn: int = 1) -> tuple[list[ActiveLaw], list[LawBill]]:
    """Стартовые списки для новой партии и старых сохранений."""

    active = [
        ActiveLaw(key, 1, max(1, int(turn)))
        for key in CATALOG.initial_active
    ]
    return active, []


__all__ = [
    "active_complement_law",
    "active_conflict_law",
    "active_dependent_law",
    "advance_active_laws",
    "initial_laws_state",
    "missing_required_law",
    "normalize_active_laws",
    "normalize_law_bills",
    "normalize_laws_state",
    "parse_active_laws",
    "parse_law_bills",
    "pending_conflict_law",
]
