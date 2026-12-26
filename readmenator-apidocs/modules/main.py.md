# `main`

> Source: [main.py:1](../../main.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Точка входа: запуск прототипа гранд-стратегии.

## Contents

- **Functions:** [`main`](#main)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_main_py__main(["main"])
    n_game_presentation_app_py__App___init__["app.App.__init__"]
    n_game_presentation_app_py__App_run["app.App.run"]
    n_main_py__main -.-> n_game_presentation_app_py__App___init__
    n_main_py__main -.-> n_game_presentation_app_py__App_run
```

## Functions

<a id="main"></a>

### `main`

`function` | [main.py:10](../../main.py#L10)

```python
def main() -> None
```

Запускает приложение и корректно обрабатывает Ctrl+C.

*Calls:* [`App.__init__`](game.presentation.app.py.md#app-__init__), [`App.run`](game.presentation.app.py.md#app-run)

---
