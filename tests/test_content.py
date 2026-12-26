from __future__ import annotations

import json
from pathlib import Path

import pytest

from game import content


def test_missing_file_returns_default_without_warnings(tmp_path):
    content.reset_warnings()
    result = content.load_config("absent", {"a": 1, "nested": {"b": 2}}, directory=tmp_path)
    assert result == {"a": 1, "nested": {"b": 2}}
    assert content.warnings() == ()


def test_partial_json_is_merged_with_default(tmp_path):
    (tmp_path / "partial.json").write_text(
        json.dumps({"nested": {"b": 9}, "extra": True}), encoding="utf-8"
    )
    result = content.load_config(
        "partial", {"a": 1, "nested": {"b": 2, "c": 3}}, directory=tmp_path
    )
    assert result == {"a": 1, "nested": {"b": 9, "c": 3}, "extra": True}


def test_invalid_json_falls_back_and_records_warning(tmp_path):
    content.reset_warnings()
    (tmp_path / "broken.json").write_text("{ nope", encoding="utf-8")
    result = content.load_config("broken", {"a": 1}, directory=tmp_path)
    assert result == {"a": 1}
    assert content.warnings()
    assert "broken.json" in content.warnings()[0]


def test_non_object_json_falls_back(tmp_path):
    content.reset_warnings()
    (tmp_path / "list.json").write_text("[1, 2, 3]", encoding="utf-8")
    result = content.load_config("list", {"a": 1}, directory=tmp_path)
    assert result == {"a": 1}
    assert content.warnings()


def test_config_dir_can_be_overridden(monkeypatch, tmp_path):
    monkeypatch.setenv("PEPEL_CONFIG_DIR", str(tmp_path / "custom"))
    assert content.config_dir() == tmp_path / "custom"


def test_load_validated_warns_and_returns_parsed_fallback(tmp_path):
    content.reset_warnings()
    (tmp_path / "bad.json").write_text(
        json.dumps({"value": "not a number"}), encoding="utf-8"
    )

    def parser(data):
        return {"value": int(data["value"])}

    result = content.load_validated(
        "bad", {"value": 7}, parser, directory=tmp_path
    )

    assert result == {"value": 7}
    assert content.warnings()
    assert "bad.json" in content.warnings()[0]


def test_config_loader_keeps_warnings_separate(tmp_path):
    content.reset_warnings()
    (tmp_path / "broken.json").write_text("{ nope", encoding="utf-8")
    loader = content.ConfigLoader(tmp_path)

    assert loader.load("broken", {"a": 1}) == {"a": 1}
    assert loader.warnings()
    assert content.warnings() == ()

    loader.reset_warnings()
    assert loader.warnings() == ()


def test_config_loader_directory_override_is_per_call(tmp_path):
    loader = content.ConfigLoader(tmp_path / "main")
    other = tmp_path / "other"
    other.mkdir()
    (other / "value.json").write_text('{"value": 2}', encoding="utf-8")

    assert loader.load("value", {"value": 1}, directory=other) == {"value": 2}
    assert loader.directory == tmp_path / "main"


def test_render_keeps_unknown_placeholders():
    assert content.render("Привет, {name}!", name="мир") == "Привет, мир!"
    assert content.render("{known} {unknown}", known="x") == "x {unknown}"
    assert content.render("{{literal}}") == "{literal}"


def test_shipped_configs_are_valid_json():
    root = Path(__file__).resolve().parent.parent / "configs"
    expected = {
        "nations",
        "rules",
        "units",
        "spells",
        "provinces",
        "settlements",
        "strategy",
        "decisions",
        "ai",
        "diplomacy",
        "story",
        "map",
        "council",
        "institutions",
        "projects",
        "military",
        "demography",
        "politics",
        "laws",
    }
    for name in expected:
        path = root / f"{name}.json"
        assert path.exists(), f"нет конфига {path.name}"
        data = json.loads(path.read_text(encoding="utf-8"))
        assert isinstance(data, dict), f"{path.name} должен содержать JSON-объект"


def test_default_snapshots_are_valid_and_synced_with_configs():
    root = Path(__file__).resolve().parent.parent
    shipped = sorted(path.name for path in (root / "configs").glob("*.json"))
    snapshots = sorted(
        path.name for path in (root / "game" / "defaults").glob("*.json")
    )
    assert shipped == snapshots
    assert shipped
    for name in shipped:
        config = json.loads(
            (root / "configs" / name).read_text(encoding="utf-8")
        )
        snapshot = json.loads(
            (root / "game" / "defaults" / name).read_text(encoding="utf-8")
        )
        assert isinstance(snapshot, dict), name
        assert config == snapshot, (
            f"configs/{name} и game/defaults/{name} разошлись"
        )


def test_load_packaged_returns_snapshot():
    data = content.load_packaged("units")
    assert data["units"]["infantry"]["name"] == "Пехота"


def test_load_shipped_merges_partial_config_over_snapshot(
    monkeypatch, tmp_path
):
    (tmp_path / "units.json").write_text(
        json.dumps({"units": {"infantry": {"money_cost": 7}}}),
        encoding="utf-8",
    )
    monkeypatch.setenv("PEPEL_CONFIG_DIR", str(tmp_path))

    def parser(data):
        if not isinstance(data.get("units"), dict) or not data["units"]:
            raise ValueError("units")
        return data

    merged = content.load_shipped("units", parser)
    assert merged["units"]["infantry"]["money_cost"] == 7
    assert merged["units"]["infantry"]["name"] == "Пехота"
    assert "cavalry" in merged["units"]


def test_load_shipped_invalid_config_falls_back_to_snapshot(
    monkeypatch, tmp_path
):
    (tmp_path / "units.json").write_text(
        json.dumps({"units": []}), encoding="utf-8"
    )
    monkeypatch.setenv("PEPEL_CONFIG_DIR", str(tmp_path))

    def parser(data):
        if not isinstance(data.get("units"), dict) or not data["units"]:
            raise ValueError("units")
        return data

    assert content.load_shipped("units", parser) == content.load_packaged(
        "units"
    )


def test_load_shipped_without_config_uses_snapshot(monkeypatch, tmp_path):
    monkeypatch.setenv("PEPEL_CONFIG_DIR", str(tmp_path / "absent"))
    assert content.load_shipped("rules") == content.load_packaged("rules")


@pytest.mark.parametrize("name", ["rules", "nations", "units", "spells"])
def test_shipped_configs_are_objects(name):
    root = Path(__file__).resolve().parent.parent / "configs"
    data = json.loads((root / f"{name}.json").read_text(encoding="utf-8"))
    assert data
