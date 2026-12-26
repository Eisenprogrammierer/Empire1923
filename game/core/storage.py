"""Расположение пользовательских данных: сохранений и настроек.

По умолчанию всё лежит в каталоге ``data/`` рядом с проектом. Для тестов и
нестандартных установок путь переопределяется переменной ``PEPEL_DATA_DIR``.
Каталог создаётся лениво, при первом обращении.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent


def data_dir() -> Path:
    """Корневой каталог данных (создаётся при обращении)."""

    raw = os.environ.get("PEPEL_DATA_DIR")
    path = Path(raw).expanduser() if raw else PROJECT_ROOT / "data"
    path.mkdir(parents=True, exist_ok=True)
    return path


def saves_dir() -> Path:
    """Каталог слотов сохранений (создаётся при обращении)."""

    path = data_dir() / "saves"
    path.mkdir(parents=True, exist_ok=True)
    return path


def settings_path() -> Path:
    """Путь к файлу пользовательских настроек."""

    return data_dir() / "settings.json"


def write_json_atomic(path: Path, payload: Any) -> None:
    """Пишет JSON во временный файл и атомарно заменяет ``path``.

    Временный файл удаляется при любой ошибке, поэтому рядом с сохранением
    не остаётся мусора. Исключение пробрасывается вызывающему коду: он решает,
    показать ошибку игроку (сохранения) или молча продолжить (настройки).
    """

    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    try:
        tmp.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        os.replace(tmp, path)
    except Exception:
        try:
            tmp.unlink(missing_ok=True)
        except OSError:
            pass
        raise
