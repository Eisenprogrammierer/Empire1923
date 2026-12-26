# Subsystem: misc

## game/screens/__init__.py
- Doc: Экраны игры: реализация разложена по тематическим подпакетам.  Старые пути импорта вроде...
- Layer: presentation
- Language: py
- Depends on: `game/__init__.py`

## main.py
- Doc: main: Запускает приложение и корректно обрабатывает Ctrl+C.
- Layer: utility
- Language: py
- Symbols:
  - `main` (function, line 10) `def main()`
- Depends on: `game/app.py`
