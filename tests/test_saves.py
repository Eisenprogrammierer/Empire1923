from __future__ import annotations

import json

import pytest
from game.saves import (
    AUTO_SLOT,
    SAVE_VERSION,
    SaveError,
    SaveRepository,
    autosave,
    delete_save,
    get_save,
    latest_save,
    list_saves,
    load_game,
    save_game,
    save_path,
)
from game.settings import (
    Settings,
    SettingsStore,
    load_settings,
    save_settings,
    settings_path,
)
from game.state import STRATEGY_KEYS, GameState
from game.storage import write_json_atomic


def test_save_load_roundtrip_keeps_state_and_phase(data_dir):
    state = GameState()
    state.develop_province("ash_fields")
    state.cast_spell("morning_prayer")
    state.end_turn()

    info = save_game(state, "slot1", phase="decisions")

    assert info.slot == "slot1"
    assert info.turn == state.turn
    assert info.phase == "decisions"
    assert save_path("slot1").exists()

    loaded = load_game("slot1")
    assert loaded.phase == "decisions"
    assert loaded.intro_seen is True
    assert loaded.state.to_dict() == state.to_dict()
    assert loaded.info.title == state.nation_name
    assert loaded.info.money == state.metrics.money


def test_new_interface_phases_roundtrip(data_dir):
    state = GameState()
    state.strategy = {
        key: 1 if key in {"economy", "military", "diplomacy"} else 0
        for key in STRATEGY_KEYS
    }
    state.strategy_target = "gallen"
    for phase in ("world", "diplomacy", "strategy", "laws"):
        info = save_game(state, "slot1", phase=phase)
        assert info.phase == phase
        loaded = load_game("slot1")
        assert loaded.phase == phase
        assert loaded.state.strategy == state.strategy
        assert loaded.state.strategy_target == "gallen"


def test_list_get_latest_and_delete(data_dir):
    state = GameState()
    save_game(state, "slot1")
    save_game(state, "slot2")

    saves = list_saves()
    assert {info.slot for info in saves} == {"slot1", "slot2"}
    assert get_save("slot1") is not None
    assert get_save("slot3") is None
    assert latest_save() is not None

    assert delete_save("slot1") is True
    assert delete_save("slot1") is False
    assert get_save("slot1") is None


def test_autosave_uses_auto_slot(data_dir):
    state = GameState()
    info = autosave(state, phase="map")
    assert info.slot == AUTO_SLOT
    assert save_path(AUTO_SLOT).exists()
    assert get_save(AUTO_SLOT) is not None


def test_overwrite_replaces_state(data_dir):
    state = GameState()
    save_game(state, "slot1")
    state.metrics.money = 12.5
    save_game(state, "slot1")
    assert load_game("slot1").state.metrics.money == 12.5
    assert len(list_saves()) == 1


def test_missing_save_raises(data_dir):
    with pytest.raises(SaveError):
        load_game("slot1")


def test_invalid_slot_name_is_rejected(data_dir):
    state = GameState()
    with pytest.raises(SaveError):
        save_game(state, "../evil")
    with pytest.raises(SaveError):
        load_game("bad slot")


def test_corrupted_json_is_reported_and_skipped(data_dir):
    path = save_path("slot1")
    path.write_text("{not json", encoding="utf-8")
    with pytest.raises(SaveError) as exc:
        load_game("slot1")
    assert "JSON" in str(exc.value)
    assert list_saves() == []
    assert get_save("slot1") is None


def test_wrong_version_is_reported(data_dir):
    path = save_path("slot1")
    path.write_text(
        json.dumps({"version": 999, "state": GameState().to_dict()}),
        encoding="utf-8",
    )
    with pytest.raises(SaveError) as exc:
        load_game("slot1")
    assert "версия" in str(exc.value).lower()
    assert list_saves() == []


def test_broken_state_is_reported(data_dir):
    path = save_path("slot1")
    path.write_text(
        json.dumps({"version": SAVE_VERSION, "state": {"metrics": {}}}),
        encoding="utf-8",
    )
    with pytest.raises(SaveError) as exc:
        load_game("slot1")
    assert "поврежд" in str(exc.value).lower()


def test_unknown_phase_falls_back_to_map(data_dir):
    state = GameState()
    payload = {
        "version": SAVE_VERSION,
        "phase": "teleport",
        "state": state.to_dict(),
    }
    save_path("slot1").write_text(
        json.dumps(payload, ensure_ascii=False),
        encoding="utf-8",
    )
    assert load_game("slot1").phase == "map"


def test_no_temporary_files_remain(data_dir):
    save_game(GameState(), "slot1")
    assert not list((data_dir / "saves").glob("*.tmp"))


def test_settings_roundtrip(data_dir):
    assert load_settings().fullscreen is False
    assert save_settings(Settings(fullscreen=True)) is True
    assert settings_path().exists()
    assert load_settings().fullscreen is True


def test_save_repository_can_use_custom_directory(tmp_path):
    repository = SaveRepository(tmp_path / "saves")
    state = GameState()
    state.metrics.money = 42.0

    info = repository.save(state, "slot1", phase="council")
    loaded = repository.load("slot1")

    assert info.path.parent == tmp_path / "saves"
    assert loaded.state.metrics.money == 42.0
    assert repository.get("slot1") is not None
    assert repository.latest() is not None
    assert repository.delete("slot1") is True
    assert repository.get("slot1") is None


def test_settings_store_can_use_custom_path(tmp_path):
    store = SettingsStore(tmp_path / "profile" / "settings.json")
    assert store.load() == Settings()
    assert store.save(Settings(fullscreen=True)) is True
    assert store.load() == Settings(fullscreen=True)
    assert store.path.parent == tmp_path / "profile"


def test_broken_settings_fall_back_to_defaults(data_dir):
    data_dir.mkdir(parents=True, exist_ok=True)
    settings_path().write_text("{broken", encoding="utf-8")
    assert load_settings().fullscreen is False


def test_settings_ignore_non_boolean_fullscreen(data_dir):
    data_dir.mkdir(parents=True, exist_ok=True)
    settings_path().write_text('{"fullscreen": "false"}', encoding="utf-8")
    assert load_settings().fullscreen is False


def test_non_finite_money_metadata_is_safe(data_dir):
    save_path("slot1").write_text(
        '{"version": 1, "state": {"turn": 1, "metrics": {"money": NaN}}}',
        encoding="utf-8",
    )

    info = get_save("slot1")

    assert info is not None
    assert info.money == 0.0


def test_write_json_atomic_removes_temporary_file_on_error(tmp_path):
    target = tmp_path / "payload.json"

    with pytest.raises(TypeError):
        write_json_atomic(target, {"bad": object()})

    assert not target.exists()
    assert list(tmp_path.glob("*.tmp")) == []


def test_write_json_atomic_replaces_file(tmp_path):
    target = tmp_path / "payload.json"
    target.write_text("old", encoding="utf-8")

    write_json_atomic(target, {"ok": True})

    assert json.loads(target.read_text(encoding="utf-8")) == {"ok": True}
    assert list(tmp_path.glob("*.tmp")) == []
