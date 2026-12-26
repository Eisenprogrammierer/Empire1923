# `game.mapping.mapview`

> Source: [game/mapping/mapview/__init__.py:1](../../game/mapping/mapview/__init__.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Общая отрисовка пергаментной карты мира в духе Европы.

Публичный фасад пакета: камера и LOD — в ``core.py``, геометрия — в
``geometry.py``, слои отрисовки и кэш — в ``scene.py``. Модуль используют и
экран «Карта мира», и экран «Провинции», чтобы континент, моря, рельеф и
дороги выглядели одинаково.
