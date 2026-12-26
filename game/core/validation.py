"""Общие проверки значений из JSON-конфигов и сохранений.

Раньше каждый модуль держал собственный набор функций вида ``_number`` /
``_require_int``. Из-за этого часть полей вообще не проверялась, и
некорректный конфиг мог пройти парсер, а затем уронить игру при импорте
или во время хода. Здесь собраны единые правила: числа конечные, целые —
целые, строки непустые, объекты и списки нужной формы.

Функции бросают ``ValueError`` с уже готовым контекстом ``where`` — вызывающий
модуль добавляет к нему свой префикс и превращает ошибку в фоллбек.
"""

from __future__ import annotations

import math
from collections.abc import Iterable, Mapping
from typing import Any


def number(
    value: Any,
    where: str,
    *,
    minimum: float | None = None,
    maximum: float | None = None,
) -> float:
    """Проверяет конечное число и возвращает ``float``."""

    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{where} должно быть числом")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{where} должно быть конечным числом")
    if minimum is not None and result < minimum:
        raise ValueError(f"{where} не может быть меньше {minimum}")
    if maximum is not None and result > maximum:
        raise ValueError(f"{where} не может быть больше {maximum}")
    return result


def integer(
    value: Any,
    where: str,
    *,
    minimum: int | None = None,
    maximum: int | None = None,
) -> int:
    """Проверяет целое число (``bool`` целым не считается)."""

    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{where} должно быть целым числом")
    if minimum is not None and value < minimum:
        raise ValueError(f"{where} не может быть меньше {minimum}")
    if maximum is not None and value > maximum:
        raise ValueError(f"{where} не может быть больше {maximum}")
    return value


def boolean(value: Any, where: str) -> bool:
    """Проверяет строго логическое значение (``0``/``1`` не подходят)."""

    if not isinstance(value, bool):
        raise ValueError(f"{where} должно быть логическим")
    return value


def text(value: Any, where: str, *, allow_empty: bool = False) -> str:
    """Проверяет строку; по умолчанию требует непробельное содержимое."""

    if not isinstance(value, str):
        raise ValueError(f"{where} должно быть строкой")
    if not allow_empty and not value.strip():
        raise ValueError(f"{where} должно быть непустой строкой")
    return value


def mapping(value: Any, where: str, *, non_empty: bool = True) -> dict[str, Any]:
    """Проверяет JSON-объект и при необходимости его непустоту."""

    if not isinstance(value, dict):
        raise ValueError(f"{where} должно быть объектом")
    if non_empty and not value:
        raise ValueError(f"{where} должно быть непустым объектом")
    return value


def sequence(value: Any, where: str, *, non_empty: bool = True) -> list[Any]:
    """Проверяет JSON-массив и при необходимости его непустоту."""

    if not isinstance(value, list):
        raise ValueError(f"{where} должно быть списком")
    if non_empty and not value:
        raise ValueError(f"{where} должно быть непустым списком")
    return value


def string_sequence(value: Any, where: str, *, non_empty: bool = True) -> list[str]:
    """Проверяет массив непустых строк и возвращает его копию."""

    items = sequence(value, where, non_empty=non_empty)
    for index, item in enumerate(items):
        text(item, f"{where}[{index}]")
    return [str(item) for item in items]


def require_keys(
    data: Mapping[str, Any],
    keys: Iterable[str],
    where: str,
) -> None:
    """Проверяет наличие всех обязательных ключей."""

    missing = [key for key in keys if key not in data]
    if missing:
        raise ValueError(f"{where}: нет полей {', '.join(missing)}")


def require_string_values(
    data: Mapping[str, Any],
    where: str,
    *,
    allow_empty: bool = False,
) -> None:
    """Проверяет, что все значения объекта — строки."""

    for key, value in data.items():
        text(value, f"{where}.{key}", allow_empty=allow_empty)
