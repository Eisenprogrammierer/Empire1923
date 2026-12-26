"""Диагностика карты: чистый прогон, ошибки и консольный отчёт."""

from __future__ import annotations

import json
from types import SimpleNamespace

from game.mapping import audit
from game.mapping.audit import MapAudit, MapIssue, main


def test_map_issue_string_format():
    issue = MapIssue("error", "capital", "player: нет якоря столицы")
    assert str(issue) == "[error] capital: player: нет якоря столицы"


def test_clean_map_audit_has_no_errors_or_warnings():
    issues = MapAudit().run()
    assert [issue for issue in issues if issue.severity == "error"] == []
    assert issues == []


def test_audit_reports_missing_extra_regions_and_capitals(monkeypatch):
    monkeypatch.setattr(audit, "NATION_ORDER", ("player", "ghost"))
    monkeypatch.setattr(
        audit,
        "REGION_SHAPES",
        {"player": ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0)), "extra": ()},
    )
    monkeypatch.setattr(audit, "CAPITAL_ANCHORS", {})

    issues = MapAudit().run()
    messages = {(issue.severity, issue.kind, issue.message) for issue in issues}
    assert (
        "error",
        "regions",
        "нет регионов для держав: ghost",
    ) in messages
    assert (
        "warning",
        "regions",
        "лишние регионы: extra",
    ) in messages
    assert ("error", "capital", "player: нет якоря столицы") in messages
    assert ("error", "capital", "ghost: нет якоря столицы") in messages


def test_audit_reports_config_and_point_problems(tmp_path, monkeypatch):
    configs = tmp_path / "configs"
    configs.mkdir()
    (configs / "map.json").write_text("{}", encoding="utf-8")
    (configs / "provinces.json").write_text("{broken", encoding="utf-8")
    monkeypatch.setattr(audit, "PROJECT_ROOT", tmp_path)
    monkeypatch.setattr(audit, "load_packaged", lambda _name: {})
    issues = MapAudit()._check_config_sync()
    assert any("provinces.json" in issue.message for issue in issues)
    (configs / "provinces.json").write_text(json.dumps({"a": 1}), encoding="utf-8")
    issues = MapAudit()._check_config_sync()
    assert any("не совпадает" in issue.message for issue in issues)

    auditor = MapAudit()
    monkeypatch.setattr(audit, "LAND_SHAPES", ())
    monkeypatch.setattr(audit, "LAND_HOLES", ())
    monkeypatch.setattr(
        audit,
        "REGION_SHAPES",
        {"player": ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0))},
    )
    sea_issues = auditor._check_point("полюс", (0.5, 0.5), "player", kind="province")
    assert any("точка в море" in issue.message for issue in sea_issues)
    unknown = auditor._check_point("полюс", (0.5, 0.5), "ghost", kind="province")
    assert any("неизвестный регион ghost" in issue.message for issue in unknown)


def test_audit_reports_settlement_spacing(monkeypatch):
    real = audit.build_settlements(audit.GameState().provinces)[0]
    duplicate = SimpleNamespace(
        key="duplicate",
        nx=real.nx,
        ny=real.ny,
        owner=real.owner,
    )
    monkeypatch.setattr(
        audit,
        "build_settlements",
        lambda _provinces: [real, duplicate],
    )
    issues = MapAudit(min_settlement_distance=6.0)._check_settlements()
    assert any(issue.kind == "spacing" for issue in issues)
    assert any("duplicate" in issue.message for issue in issues)


def test_map_audit_main_prints_report_and_returns_exit_code(monkeypatch, capsys):
    monkeypatch.setattr(MapAudit, "run", lambda self: [])
    assert main() == 0
    assert "0 ошибок, 0 предупреждений" in capsys.readouterr().out

    monkeypatch.setattr(
        MapAudit,
        "run",
        lambda self: [MapIssue("error", "config", "bad"), MapIssue("warning", "x", "w")],
    )
    assert main() == 1
    output = capsys.readouterr().out
    assert "[error] config: bad" in output
    assert "[warning] x: w" in output
    assert "1 ошибок, 1 предупреждений" in output
