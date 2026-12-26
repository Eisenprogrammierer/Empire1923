"""JSON-сохранения партии в четыре слота: авто + три ручных.

Формат файла::

    {
      "version": 1,
      "saved_at": "2026-12-12T18:00:00+03:00",
      "phase": "map",
      "intro_seen": true,
      "state": { ... GameState.to_dict() ... }
    }

Запись атомарная (временный файл + ``os.replace``), а загрузка тщательно
проверяет данные и превращает любую порчу в понятную ``SaveError``.
"""

from __future__ import annotations

import json
import math
import re
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from game.campaign.state import GameState, date_label_for_turn
from game.core.storage import saves_dir, write_json_atomic

SAVE_VERSION = 1
SAVE_PHASES = (
    "map",
    "economy",
    "army",
    "magic",
    "council",
    "decisions",
    "nations",
    "world",
    "diplomacy",
    "strategy",
    "institutions",
    "projects",
    "military",
    "laws",
)
AUTO_SLOT = "auto"
MANUAL_SLOTS = ("slot1", "slot2", "slot3")
ALL_SLOTS = (AUTO_SLOT, *MANUAL_SLOTS)
SLOT_LABELS = {
    AUTO_SLOT: "Автосохранение",
    "slot1": "Слот 1",
    "slot2": "Слот 2",
    "slot3": "Слот 3",
}

_SLOT_RE = re.compile(r"^[a-z0-9_-]{1,32}$")


class SaveError(Exception):
    """Понятная игроку ошибка сохранения/загрузки."""


@dataclass(frozen=True)
class SaveInfo:
    """Краткое описание слота для экрана сохранений."""

    slot: str
    title: str
    turn: int
    date_label: str
    saved_at: str
    phase: str
    money: float
    path: Path

    @property
    def slot_label(self) -> str:
        """Человекочитаемое имя слота."""

        return SLOT_LABELS.get(self.slot, self.slot)

    @property
    def saved_at_label(self) -> str:
        """Дата сохранения без секунд и часового пояса."""

        return self.saved_at.replace("T", " ")[:16]


@dataclass
class LoadedGame:
    """Результат загрузки: состояние, фаза и описание слота."""

    state: GameState
    phase: str
    intro_seen: bool
    info: SaveInfo


def _validate_slot(slot: str) -> str:
    if not isinstance(slot, str) or not _SLOT_RE.match(slot):
        raise SaveError(f"Недопустимое имя слота: {slot!r}")
    return slot


class SaveRepository:
    """Файловое хранилище слотов сохранений.

    Экземпляр инкапсулирует каталог и операции над слотами. По умолчанию
    каталог берётся из ``saves_dir()`` на момент вызова, поэтому переменная
    ``PEPEL_DATA_DIR`` продолжает работать. Явный ``directory`` удобен для
    тестов и альтернативных профилей.
    """

    def __init__(self, directory: str | Path | None = None) -> None:
        """Создаёт хранилище; ``None`` разрешает каталог слотов лениво."""

        self._directory = Path(directory).expanduser() if directory is not None else None

    @property
    def directory(self) -> Path:
        """Каталог слотов (создаётся при обращении)."""

        path = self._directory if self._directory is not None else saves_dir()
        path.mkdir(parents=True, exist_ok=True)
        return path

    def path(self, slot: str) -> Path:
        """Путь к JSON-файлу слота с проверкой имени."""

        return self.directory / f"{_validate_slot(slot)}.json"

    @staticmethod
    def _read_payload(path: Path) -> dict[str, object]:
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            raise SaveError(f"Не удалось прочитать файл сохранения: {exc}") from exc
        try:
            payload = json.loads(text)
        except ValueError as exc:
            raise SaveError("Файл сохранения повреждён: это не корректный JSON.") from exc
        if not isinstance(payload, dict):
            raise SaveError("Файл сохранения повреждён: ожидался JSON-объект.")
        return payload

    @staticmethod
    def _payload_to_info(
        slot: str, payload: dict[str, object], path: Path
    ) -> SaveInfo:
        raw_state = payload.get("state")
        state = raw_state if isinstance(raw_state, dict) else {}
        raw_metrics = state.get("metrics")
        metrics = raw_metrics if isinstance(raw_metrics, dict) else {}
        raw_turn = state.get("turn")
        turn = (
            raw_turn
            if isinstance(raw_turn, int) and not isinstance(raw_turn, bool)
            else 1
        )
        raw_money = metrics.get("money")
        money = (
            float(raw_money)
            if isinstance(raw_money, (int, float))
            and not isinstance(raw_money, bool)
            and math.isfinite(raw_money)
            else 0.0
        )
        title = state.get("nation_name")
        if not isinstance(title, str) or not title.strip():
            title = "Империя 1923"
        saved_at = payload.get("saved_at")
        if not isinstance(saved_at, str):
            saved_at = ""
        phase = payload.get("phase")
        if not isinstance(phase, str) or phase not in SAVE_PHASES:
            phase = "map"
        return SaveInfo(
            slot=slot,
            title=title,
            turn=max(1, turn),
            date_label=date_label_for_turn(max(1, turn)),
            saved_at=saved_at,
            phase=phase,
            money=money,
            path=path,
        )

    def list(self) -> list[SaveInfo]:
        """Все корректные сохранения, свежие сверху; битые пропускаются."""

        infos: list[SaveInfo] = []
        for path in sorted(self.directory.glob("*.json")):
            slot = path.stem
            if not _SLOT_RE.match(slot):
                continue
            try:
                payload = self._read_payload(path)
            except SaveError:
                continue
            if payload.get("version") != SAVE_VERSION:
                continue
            if not isinstance(payload.get("state"), dict):
                continue
            infos.append(self._payload_to_info(slot, payload, path))
        infos.sort(key=lambda info: (info.saved_at, info.path.name), reverse=True)
        return infos

    def get(self, slot: str) -> SaveInfo | None:
        """Описание слота или ``None``, если файла нет/он повреждён."""

        path = self.path(slot)
        if not path.exists():
            return None
        try:
            payload = self._read_payload(path)
        except SaveError:
            return None
        if payload.get("version") != SAVE_VERSION:
            return None
        if not isinstance(payload.get("state"), dict):
            return None
        return self._payload_to_info(slot, payload, path)

    def latest(self) -> SaveInfo | None:
        """Самый свежий корректный слот или ``None``."""

        saves = self.list()
        return saves[0] if saves else None

    def save(
        self,
        state: GameState,
        slot: str,
        *,
        phase: str = "map",
        intro_seen: bool = True,
    ) -> SaveInfo:
        """Атомарно сохраняет партию и возвращает описание слота."""

        path = self.path(slot)
        if phase not in SAVE_PHASES:
            phase = "map"
        payload: dict[str, object] = {
            "version": SAVE_VERSION,
            "saved_at": datetime.now().astimezone().isoformat(timespec="seconds"),
            "phase": phase,
            "intro_seen": bool(intro_seen),
            "state": state.to_dict(),
        }
        try:
            write_json_atomic(path, payload)
        except OSError as exc:
            raise SaveError(f"Не удалось записать сохранение: {exc}") from exc
        return self._payload_to_info(slot, payload, path)

    def load(self, slot: str) -> LoadedGame:
        """Загружает состояние, фазу и признак просмотра пролога."""

        path = self.path(slot)
        if not path.exists():
            raise SaveError(f"Сохранение «{SLOT_LABELS.get(slot, slot)}» не найдено.")
        payload = self._read_payload(path)
        version = payload.get("version")
        if version != SAVE_VERSION:
            raise SaveError(
                f"Несовместимая версия сохранения ({version!r}); "
                f"ожидается {SAVE_VERSION}."
            )
        raw_state = payload.get("state")
        if not isinstance(raw_state, dict):
            raise SaveError("Файл сохранения повреждён: отсутствует состояние партии.")
        try:
            state = GameState.from_dict(raw_state)
        except ValueError as exc:
            raise SaveError(f"Повреждённое сохранение: {exc}") from exc
        phase = payload.get("phase")
        if not isinstance(phase, str) or phase not in SAVE_PHASES:
            phase = "map"
        intro_seen = payload.get("intro_seen")
        return LoadedGame(
            state=state,
            phase=phase,
            intro_seen=bool(intro_seen) if isinstance(intro_seen, bool) else True,
            info=self._payload_to_info(slot, payload, path),
        )

    def delete(self, slot: str) -> bool:
        """Удаляет слот; ``False`` — если файла уже не было."""

        path = self.path(slot)
        try:
            path.unlink()
        except FileNotFoundError:
            return False
        except OSError as exc:
            raise SaveError(f"Не удалось удалить сохранение: {exc}") from exc
        return True

    def autosave(self, state: GameState, *, phase: str = "map") -> SaveInfo:
        """Сохраняет партию в автослот."""

        return self.save(state, AUTO_SLOT, phase=phase, intro_seen=True)


_DEFAULT_REPOSITORY = SaveRepository()


def save_path(slot: str) -> Path:
    """Путь к файлу слота в хранилище по умолчанию."""

    return _DEFAULT_REPOSITORY.path(slot)


def list_saves() -> list[SaveInfo]:
    """Сохранения по умолчанию, свежие сверху."""

    return _DEFAULT_REPOSITORY.list()


def get_save(slot: str) -> SaveInfo | None:
    """Описание слота по умолчанию или ``None``."""

    return _DEFAULT_REPOSITORY.get(slot)


def latest_save() -> SaveInfo | None:
    """Самый свежий слот по умолчанию или ``None``."""

    return _DEFAULT_REPOSITORY.latest()


def save_game(
    state: GameState,
    slot: str,
    *,
    phase: str = "map",
    intro_seen: bool = True,
) -> SaveInfo:
    """Сохраняет партию в хранилище по умолчанию."""

    return _DEFAULT_REPOSITORY.save(
        state, slot, phase=phase, intro_seen=intro_seen
    )


def load_game(slot: str) -> LoadedGame:
    """Загружает слот из хранилища по умолчанию."""

    return _DEFAULT_REPOSITORY.load(slot)


def delete_save(slot: str) -> bool:
    """Удаляет слот из хранилища по умолчанию."""

    return _DEFAULT_REPOSITORY.delete(slot)


def autosave(state: GameState, *, phase: str = "map") -> SaveInfo:
    """Сохраняет партию в автослот по умолчанию."""

    return _DEFAULT_REPOSITORY.autosave(state, phase=phase)
