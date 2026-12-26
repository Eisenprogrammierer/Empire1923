"""Загрузка игровых данных из JSON с фоллбеком на встроенные значения.

Все игровые сущности (державы, провинции, войска, заклинания, правила,
слайды, тексты) живут в каталоге ``configs/`` рядом с проектом. Упакованные
снимки ``game/defaults/*.json`` — безопасный фоллбек: если файла нет, он
повреждён или не является JSON-объектом, игра продолжает работать на
снимке и пишет предупреждение в лог.

Каталог можно переопределить переменной окружения ``PEPEL_CONFIG_DIR``.
Частичный JSON объединяется со снимком рекурсивно, поэтому в конфиге
достаточно указать только изменяемые поля.
"""

from __future__ import annotations

import copy
import json
import logging
import os
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any, TypeVar

LOGGER = logging.getLogger(__name__)
T = TypeVar("T")
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent


def config_dir() -> Path:
    """Каталог конфигов: ``PEPEL_CONFIG_DIR`` или ``configs/`` в корне."""

    raw = os.environ.get("PEPEL_CONFIG_DIR")
    return Path(raw).expanduser() if raw else PROJECT_ROOT / "configs"


def defaults_dir() -> Path:
    """Упакованные копии конфигов для безопасного фоллбека."""

    return Path(__file__).resolve().parent.parent / "defaults"


def read_json_object(path: str | Path) -> dict[str, Any]:
    """Читает JSON-объект; при любой ошибке возвращает пустой словарь."""

    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def load_packaged(name: str) -> dict[str, Any]:
    """Читает упакованный снимок ``game/defaults/<name>.json``.

    Снимки — неприкосновенный запасной набор данных: если пользовательский
    ``configs/<name>.json`` отсутствует или повреждён, игра продолжает
    работать на этих копиях. Отсутствие снимка считается ошибкой сборки.
    """

    path = defaults_dir() / f"{name}.json"
    data = read_json_object(path)
    if not data:
        raise RuntimeError(f"{path} не найден или повреждён")
    return data


def load_shipped(
    name: str,
    parser: Callable[[dict[str, Any]], Any] | None = None,
) -> dict[str, Any]:
    """Возвращает валидный ``configs/<name>.json`` или упакованный снимок.

    Пользовательский конфиг рекурсивно накладывается на снимок, поэтому в
    ``configs`` можно переопределить только часть полей. Если файл отсутствует
    или результат не проходит проверку ``parser``, берётся
    ``game/defaults/<name>.json``. Функция используется для карты, провинций
    и поселений, где ``DEFAULT_*`` служит эталоном для тестов синхронности и
    одновременно безопасным фоллбеком.
    """

    fallback = load_packaged(name)
    candidate = read_json_object(config_dir() / f"{name}.json")
    if candidate:
        merged = deep_merge(fallback, candidate)
        try:
            if parser is not None:
                parser(merged)
        except (AttributeError, KeyError, TypeError, ValueError) as exc:
            LOGGER.warning(
                "Конфиг %s.json отклонён: %s. Используется упакованный снимок.",
                name,
                exc,
            )
        else:
            return merged
    if parser is not None:
        parser(fallback)
    return fallback


def deep_merge(base: Any, override: Any) -> Any:
    """Рекурсивно накладывает ``override`` на ``base``, не меняя аргументы."""

    if isinstance(base, dict) and isinstance(override, dict):
        merged = {key: copy.deepcopy(value) for key, value in base.items()}
        for key, value in override.items():
            if key in merged:
                merged[key] = deep_merge(merged[key], value)
            else:
                merged[key] = copy.deepcopy(value)
        return merged
    return copy.deepcopy(override)


class ConfigLoader:
    """Загрузчик JSON-конфигов с фоллбеком и журналом предупреждений.

    Экземпляр хранит собственный журнал, поэтому тесты и вложенные загрузчики
    не смешивают диагностику. ``directory=None`` означает «каталог из
    ``PEPEL_CONFIG_DIR`` на момент вызова».
    """

    def __init__(self, directory: str | Path | None = None) -> None:
        """Создаёт загрузчик; ``None`` выбирает ``config_dir()`` при каждом вызове."""

        self._directory = Path(directory).expanduser() if directory is not None else None
        self._warnings: list[str] = []

    @property
    def directory(self) -> Path:
        """Каталог конфигов: явный путь или ``config_dir()``."""

        return self._directory if self._directory is not None else config_dir()

    def warnings(self) -> tuple[str, ...]:
        """Накопленные предупреждения в порядке поступления."""

        return tuple(self._warnings)

    def reset_warnings(self) -> None:
        """Очищает журнал предупреждений."""

        self._warnings.clear()

    def warn(self, message: str) -> None:
        """Запоминает предупреждение и дублирует его в лог."""

        self._warnings.append(message)
        LOGGER.warning(message)

    def load(
        self,
        name: str,
        default: Mapping[str, Any],
        *,
        directory: str | Path | None = None,
    ) -> dict[str, Any]:
        """Читает ``<name>.json`` и рекурсивно накладывает на ``default``.

        ``directory`` переопределяет каталог только для этого вызова.
        Отсутствие файла — штатный режим; ошибки чтения и разбора дают
        предупреждение и копию ``default``.
        """

        fallback = copy.deepcopy(dict(default))
        base = (
            Path(directory).expanduser()
            if directory is not None
            else self.directory
        )
        path = base / f"{name}.json"
        try:
            raw = path.read_text(encoding="utf-8")
        except FileNotFoundError:
            return fallback
        except OSError as exc:
            self.warn(
                f"Не удалось прочитать {path}: {exc}. Используются встроенные данные."
            )
            return fallback

        try:
            data = json.loads(raw)
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            self.warn(
                f"Некорректный JSON в {path}: {exc}. Используются встроенные данные."
            )
            return fallback

        if not isinstance(data, dict):
            self.warn(f"{path}: ожидался JSON-объект. Используются встроенные данные.")
            return fallback

        return deep_merge(fallback, data)

    def load_validated(
        self,
        name: str,
        default: Mapping[str, Any],
        parser: Callable[[dict[str, Any]], T],
        *,
        fallback_note: str = "Используются встроенные данные.",
        directory: str | Path | None = None,
    ) -> T:
        """Загружает конфиг, проверяет парсером и откатывается на ``default``.

        Любая ошибка разбора или проверки данных превращается в
        предупреждение и повторный разбор встроенного фоллбека, а не в
        падение импорта игры.
        """

        raw = self.load(name, default, directory=directory)
        try:
            return parser(raw)
        except (AttributeError, KeyError, TypeError, ValueError) as exc:
            self.warn(f"Конфиг {name}.json отклонён: {exc}. {fallback_note}")
            return parser(copy.deepcopy(dict(default)))


_DEFAULT_LOADER = ConfigLoader()


def warnings() -> tuple[str, ...]:
    """Предупреждения загрузчика по умолчанию (для диагностики и тестов)."""

    return _DEFAULT_LOADER.warnings()


def reset_warnings() -> None:
    """Очищает журнал загрузчика по умолчанию."""

    _DEFAULT_LOADER.reset_warnings()


def warn(message: str) -> None:
    """Запоминает предупреждение в журнале загрузчика по умолчанию."""

    _DEFAULT_LOADER.warn(message)


def load_config(
    name: str,
    default: Mapping[str, Any],
    *,
    directory: str | Path | None = None,
) -> dict[str, Any]:
    """Совместимый фасад: ``ConfigLoader.load`` загрузчика по умолчанию."""

    return _DEFAULT_LOADER.load(name, default, directory=directory)


def load_validated(
    name: str,
    default: Mapping[str, Any],
    parser: Callable[[dict[str, Any]], T],
    *,
    fallback_note: str = "Используются встроенные данные.",
    directory: str | Path | None = None,
) -> T:
    """Совместимый фасад: ``ConfigLoader.load_validated`` по умолчанию."""

    return _DEFAULT_LOADER.load_validated(
        name,
        default,
        parser,
        fallback_note=fallback_note,
        directory=directory,
    )


class _SafeValues(dict):
    def __missing__(self, key: str) -> str:
        return "{" + key + "}"


def render(template: Any, /, **values: Any) -> str:
    """Подставляет значения в шаблон, не падая на незнакомых ключах."""

    if not isinstance(template, str):
        return str(template)
    try:
        return template.format_map(_SafeValues(values))
    except (ValueError, IndexError):
        return template
