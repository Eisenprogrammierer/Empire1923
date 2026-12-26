# `game.politics.laws`

> Source: [game/politics/laws/__init__.py:1](../../game/politics/laws/__init__.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Имперские законы: каталог, законопроекты и действующие законы.

Публичный фасад пакета: модели и строгий разбор ``configs/laws.json`` живут
в ``catalog.py``, эффекты действующих законов — в ``effects.py``, а строгая
проверка состояния для сохранений — в ``state.py``. Контент меняется только
правкой JSON; упакованный снимок ``game/defaults/laws.json`` — безопасный
фоллбек. Модуль не зависит от pygame.
