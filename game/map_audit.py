"""Диагностика геометрии карты (совместимый фасад для ``python -m``)."""

from __future__ import annotations

from game.mapping.audit import MapAudit, MapIssue, main

__all__ = ["MapAudit", "MapIssue", "main"]


if __name__ == "__main__":
    raise SystemExit(main())
