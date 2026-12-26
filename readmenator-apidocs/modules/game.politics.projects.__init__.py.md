# `game.politics.projects`

> Source: [game/politics/projects/__init__.py:1](../../game/politics/projects/__init__.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Имперские проекты: стройки, баффы державы и дебаффы соседей.

Публичный фасад пакета: каталог, датаклассы и строгий разбор JSON — в
``catalog.py``, операции над состоянием и форматирование — в
``operations.py``, инфляция золотых цен — в ``inflation.py``. Весь контент
живёт в ``configs/projects.json``; упакованный снимок
``game/defaults/projects.json`` — безопасный фоллбек. Каждый проект платный,
модуль не зависит от pygame.
