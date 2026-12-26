from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SNAPSHOT = r"""
import json
from game.nations import NATIONS
from game.rules import MONTHS, STARTING_MONEY
from game.state import GameState
from game.units import UNITS

state = GameState()
payload = state.to_dict()
restored = GameState.from_dict(payload)
print(json.dumps({
    "money": state.metrics.money,
    "starting_money": STARTING_MONEY,
    "raven": NATIONS["raven"].name,
    "infantry_cost": UNITS["infantry"].money_cost,
    "first_month": MONTHS[0],
    "reports": state.reports,
    "roundtrip": restored.to_dict() == payload,
}, ensure_ascii=False))
"""


def _run(config_dir: Path) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["PEPEL_CONFIG_DIR"] = str(config_dir)
    return subprocess.run(
        [sys.executable, "-c", SNAPSHOT],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )


def _snapshot(config_dir: Path) -> dict:
    result = _run(config_dir)
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout.strip().splitlines()[-1])


def test_missing_config_dir_uses_builtin_defaults(tmp_path):
    data = _snapshot(tmp_path / "does-not-exist")
    assert data["money"] == 900.0
    assert data["starting_money"] == 900.0
    assert data["raven"] == "Франсуаская Республика"
    assert data["infantry_cost"] == 110
    assert data["first_month"] == "Январь"
    assert data["roundtrip"] is True
    assert any("900" in line for line in data["reports"])


def test_json_overrides_are_applied_and_state_still_serializes(tmp_path):
    (tmp_path / "rules.json").write_text(
        json.dumps({"metrics": {"starting_money": 1234}}), encoding="utf-8"
    )
    (tmp_path / "nations.json").write_text(
        json.dumps(
            {
                "nations": {
                    "raven": {"name": "Тестовый Ворон"},
                }
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    (tmp_path / "units.json").write_text(
        json.dumps({"units": {"infantry": {"money_cost": 7}}}), encoding="utf-8"
    )

    data = _snapshot(tmp_path)

    assert data["money"] == 1234.0
    assert data["starting_money"] == 1234.0
    assert data["raven"] == "Тестовый Ворон"
    assert data["infantry_cost"] == 7
    assert data["roundtrip"] is True
    assert any("1234" in line for line in data["reports"])


def test_invalid_json_falls_back_to_builtin_defaults(tmp_path):
    (tmp_path / "rules.json").write_text("не json", encoding="utf-8")

    data = _snapshot(tmp_path)

    assert data["money"] == 900.0
    assert data["roundtrip"] is True


def test_semantically_invalid_config_falls_back_to_builtin_defaults(tmp_path):
    (tmp_path / "rules.json").write_text(
        json.dumps({"metrics": {"starting_money": "много"}}), encoding="utf-8"
    )

    data = _snapshot(tmp_path)

    assert data["money"] == 900.0
    assert data["roundtrip"] is True


def test_non_finite_config_number_falls_back_to_builtin_defaults(tmp_path):
    # json.loads принимает NaN/Infinity, но игра не должна получать их в балансе.
    (tmp_path / "rules.json").write_text(
        '{"metrics": {"starting_money": NaN}}', encoding="utf-8"
    )

    data = _snapshot(tmp_path)

    assert data["money"] == 900.0
    assert data["starting_money"] == 900.0
    assert data["roundtrip"] is True


def test_shipped_configs_load_and_match_builtin_behavior():
    data = _snapshot(ROOT / "configs")
    assert data["money"] == 900.0
    assert data["raven"] == "Франсуаская Республика"
    assert data["infantry_cost"] == 110
    assert data["roundtrip"] is True


LOADERS = r"""
from game import fsm, mapdata
from game.ai import RECRUIT_COST
from game.diplomacy import GIFT_COST
from game.state import STRATEGY_ECONOMY_GOLD

print(GIFT_COST, RECRUIT_COST, STRATEGY_ECONOMY_GOLD)
print(mapdata.CANVAS_W, bool(fsm.CATALOG.greeting), bool(fsm.CATALOG.states))
"""


def test_broken_optional_configs_do_not_crash_import(tmp_path):
    (tmp_path / "ai.json").write_text(
        '{"costs": {"recruit": NaN}}', encoding="utf-8"
    )
    (tmp_path / "diplomacy.json").write_text(
        '{"gift": {"cost": NaN}}', encoding="utf-8"
    )
    (tmp_path / "strategy.json").write_text(
        '{"effects": {"economy": "oops"}}', encoding="utf-8"
    )
    (tmp_path / "map.json").write_text(
        '{"canvas": {"width": NaN}}', encoding="utf-8"
    )
    (tmp_path / "council.json").write_text(
        '{"greeting": 5}', encoding="utf-8"
    )

    env = os.environ.copy()
    env["PEPEL_CONFIG_DIR"] = str(tmp_path)
    result = subprocess.run(
        [sys.executable, "-c", LOADERS],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines() == ["120 160 25", "960 True True"]
