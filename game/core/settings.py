"""Пользовательские настройки (в первую очередь полноэкранный режим).

Файл маленький и необязательный: любая ошибка чтения приводит к настройкам
по умолчанию, чтобы игра могла запуститься.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from game.core.storage import settings_path, write_json_atomic


@dataclass
class Settings:
    """Пользовательские настройки, сохраняемые между запусками."""

    fullscreen: bool = False

    def to_dict(self) -> dict[str, object]:
        """Настройки в формате JSON."""

        return {"fullscreen": self.fullscreen}

    @classmethod
    def from_dict(cls, data: object) -> Settings:
        """Безопасно читает настройки из произвольного JSON-значения."""

        if not isinstance(data, dict):
            return cls()
        fullscreen = data.get("fullscreen", False)
        return cls(fullscreen=fullscreen if isinstance(fullscreen, bool) else False)


class SettingsStore:
    """Файловое хранилище пользовательских настроек.

    ``path=None`` означает стандартный ``settings_path()`` на момент вызова;
    явный путь используется тестами и альтернативными профилями.
    """

    def __init__(self, path: str | Path | None = None) -> None:
        """Создаёт хранилище; ``None`` разрешает путь настроек лениво."""

        self._path = Path(path).expanduser() if path is not None else None

    @property
    def path(self) -> Path:
        """Путь к JSON-файлу настроек."""

        return self._path if self._path is not None else settings_path()

    def load(self) -> Settings:
        """Читает настройки; любая ошибка даёт значения по умолчанию."""

        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return Settings()
        return Settings.from_dict(data)

    def save(self, settings: Settings) -> bool:
        """Атомарно записывает настройки; ошибки не роняют игру."""

        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            write_json_atomic(self.path, settings.to_dict())
            return True
        except OSError:
            return False


_DEFAULT_STORE = SettingsStore()


def load_settings() -> Settings:
    """Читает настройки из хранилища по умолчанию."""

    return _DEFAULT_STORE.load()


def save_settings(settings: Settings) -> bool:
    """Атомарно записывает настройки в хранилище по умолчанию."""

    return _DEFAULT_STORE.save(settings)
