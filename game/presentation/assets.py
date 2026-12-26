"""Графические ассеты игры: загрузка, кэш, спрайты и отрисовка.

Ассеты лежат в ``assets/`` в корне проекта: гербы держав — в
``assets/coats_of_arms``, значки — в ``assets/icons*``, листы интерфейса и
рельефа — в корне и ``assets/rpg_gui_v1``. Модуль не падает, если файл
отсутствует: все функции возвращают ``None``/``False``, а экраны сохраняют
плоский фоллбек. Картинки и производные поверхности кэшируются по ключам,
поэтому повторная отрисовка не перечитывает файлы с диска.
"""

from __future__ import annotations

from pathlib import Path

import pygame

from game.presentation.asset_tables import (  # noqa: F401 — публичный реэкспорт
    COATS_DIR,
    DECISION_CATEGORY_ICONS,
    DIPLOMACY_ICONS,
    GUI_RECTS,
    GUI_SHEET,
    ICON_FILES,
    ICON_ROOTS,
    ICON_SUBDIR,
    NATION_COATS,
    NATION_ICONS,
    NATION_SPRITES,
    NAV_ICONS,
    PAPER_BACKGROUND,
    PARCHMENT_MAP,
    RESOURCE_ICONS,
    SPELL_ICONS,
    STRATEGY_ICONS,
    TILE_RECTS,
    TILES_SHEET,
    UNIT_ICONS,
    WOOD_BACKGROUND,
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
ASSETS_DIR = PROJECT_ROOT / "assets"

_raw_cache: dict[str, pygame.Surface | None] = {}
_crop_cache: dict[tuple[str, tuple[int, int, int, int]], pygame.Surface | None] = {}
_scaled_cache: dict[tuple[str, str, int, int], pygame.Surface | None] = {}
_cover_cache: dict[
    tuple[str, int, int, tuple[int, int, int] | None, int, int], pygame.Surface | None
] = {}
_nine_cache: dict[
    tuple[str, tuple[int, int, int, int], tuple[int, int], tuple[int, int, int, int]],
    pygame.Surface | None,
] = {}
_grain_cache: dict[tuple[int, int, int, int], pygame.Surface | None] = {}
_mask_cache: dict[tuple[int, int, int], pygame.Surface] = {}
_icon_cache: dict[str, pygame.Surface | None] = {}
_icon_scaled_cache: dict[
    tuple[str, int, int, tuple[int, int, int] | None], pygame.Surface | None
] = {}
_coat_scaled_cache: dict[
    tuple[str, str, int, int], pygame.Surface | None
] = {}


def asset_path(name: str) -> Path:
    """Полный путь к ассету относительно ``assets/``."""

    return ASSETS_DIR / name


def clear_cache() -> None:
    """Сбрасывает кэши загрузки (нужно тестам и смене каталога ассетов)."""

    for cache in (
        _raw_cache,
        _crop_cache,
        _scaled_cache,
        _cover_cache,
        _nine_cache,
        _grain_cache,
        _mask_cache,
        _icon_cache,
        _icon_scaled_cache,
        _coat_scaled_cache,
    ):
        cache.clear()


def raw(name: str) -> pygame.Surface | None:
    """Загружает и кэширует исходное изображение (или ``None``)."""

    if name in _raw_cache:
        return _raw_cache[name]
    path = asset_path(name)
    try:
        surface = pygame.image.load(str(path))
        if pygame.display.get_init() and pygame.display.get_surface() is not None:
            try:
                surface = surface.convert_alpha()
            except pygame.error:
                pass
        # Некоторые PNG приходят 8-битными (индексированными), а
        # smoothscale принимает только 24/32-битные поверхности. Приводим
        # их к SRCALPHA даже до создания окна (например, в тестах).
        if surface.get_bitsize() not in (24, 32):
            try:
                surface = surface.convert_alpha()
            except (pygame.error, AttributeError):
                converted = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
                converted.blit(surface, (0, 0))
                surface = converted
    except (pygame.error, FileNotFoundError, OSError):
        # Отсутствие ассета — штатный режим: экран использует фоллбек.
        surface = None
    _raw_cache[name] = surface
    return surface


def exists(name: str) -> bool:
    """Есть ли файл ассета на диске."""

    return raw(name) is not None


def coat_file(name: str, filename: str = "") -> str | None:
    """Имя файла герба: из конфига, встроенной карты или по ключу державы.

    Явное поле ``coat`` из ``nations.json`` имеет приоритет. Для новых держав
    без записи в ``NATION_COATS`` файл ищется как ``<key>.png|jpg|jpeg|webp``
    в ``assets/coats_of_arms``.
    """

    if filename:
        return filename.strip().replace("\\", "/")
    mapped = NATION_COATS.get(name)
    if mapped:
        return mapped
    for extension in ("png", "jpg", "jpeg", "webp"):
        candidate = f"{name}.{extension}"
        if asset_path(f"{COATS_DIR}/{candidate}").is_file():
            return candidate
    return None


def coat(name: str, filename: str = "") -> pygame.Surface | None:
    """Загружает герб державы из ``assets/coats_of_arms`` (или ``None``)."""

    chosen = coat_file(name, filename)
    if not chosen:
        return None
    relative = (
        chosen
        if chosen.startswith(f"{COATS_DIR}/")
        else f"{COATS_DIR}/{chosen}"
    )
    return raw(relative)


def nation_icon(name: str, icon: str = "") -> str:
    """Значок державы: явное поле ``icon``, карта ассетов или ключ-файл."""

    return icon or NATION_ICONS.get(name) or name


def nation_sprite(name: str, sprite: str = "") -> str:
    """GUI-щит державы из конфига или встроенной карты (может быть пустым)."""

    return sprite or NATION_SPRITES.get(name, "")


def unit_icon(key: str, icon: str = "") -> str:
    """Значок рода войск: поле ``icon`` из ``units.json`` или встроенная карта."""

    return icon or UNIT_ICONS.get(key) or key


def spell_icon(key: str, icon: str = "") -> str:
    """Значок заклинания: поле ``icon`` из ``spells.json`` или встроенная карта."""

    return icon or SPELL_ICONS.get(key) or key


def strategy_icon(key: str, icon: str = "") -> str:
    """Значок направления штаба из ``strategy.json`` или встроенной карты."""

    return icon or STRATEGY_ICONS.get(key) or key


def diplomacy_icon(key: str, icon: str = "") -> str:
    """Значок дипломатического действия из ``diplomacy.json`` или карты."""

    return icon or DIPLOMACY_ICONS.get(key) or key


def decision_icon(category: str, icon: str = "") -> str:
    """Значок категории решений из ``decisions.json`` или встроенной карты."""

    return icon or DECISION_CATEGORY_ICONS.get(category) or category


def _crop(name: str, rect: tuple[int, int, int, int]) -> pygame.Surface | None:
    key = (name, rect)
    if key in _crop_cache:
        return _crop_cache[key]
    sheet = raw(name)
    result: pygame.Surface | None = None
    if sheet is not None:
        x, y, w, h = rect
        clip = pygame.Rect(x, y, w, h).clip(sheet.get_rect())
        if clip.width > 0 and clip.height > 0:
            result = sheet.subsurface(clip).copy()
    _crop_cache[key] = result
    return result


def tile(name: str) -> pygame.Surface | None:
    """Спрайт рельефа из ``map_tiles.png`` по имени."""

    rect = TILE_RECTS.get(name)
    if rect is None:
        return None
    return _crop(TILES_SHEET, rect)


def gui(name: str) -> pygame.Surface | None:
    """Спрайт интерфейса из ``RPG_GUI_v1.png`` по имени."""

    rect = GUI_RECTS.get(name)
    if rect is None:
        return None
    return _crop(GUI_SHEET, rect)


def _icon_candidates(name: str) -> list[str]:
    """Пути-кандидаты для значка: алиас, ``автор/имя`` или путь от ``assets/``."""

    key = ICON_FILES.get(name, name).strip().replace("\\", "/").removesuffix(".png")
    for root in ICON_ROOTS:
        prefix = f"{root}/"
        if key.startswith(prefix):
            rest = key[len(prefix) :]
            candidates = [f"{key}.png"]
            if not rest.startswith(f"{ICON_SUBDIR}/"):
                candidates.append(f"{root}/{ICON_SUBDIR}/{rest}.png")
            return candidates
    if key.startswith(f"{ICON_SUBDIR}/"):
        return [f"{root}/{key}.png" for root in ICON_ROOTS]
    return [f"{root}/{ICON_SUBDIR}/{key}.png" for root in ICON_ROOTS]


def icon(name: str) -> pygame.Surface | None:
    """Загружает и кэширует значок из ``assets/icons*`` (или ``None``)."""

    cache_key = ICON_FILES.get(name, name)
    if cache_key in _icon_cache:
        return _icon_cache[cache_key]
    surface: pygame.Surface | None = None
    for relative in _icon_candidates(name):
        if asset_path(relative).is_file():
            surface = raw(relative)
            break
    _icon_cache[cache_key] = surface
    return surface


def _scaled_icon(
    name: str,
    max_w: int,
    max_h: int,
    color: tuple[int, int, int] | None = None,
) -> pygame.Surface | None:
    key = (ICON_FILES.get(name, name), int(max_w), int(max_h), color)
    if key in _icon_scaled_cache:
        return _icon_scaled_cache[key]
    source = icon(name)
    result: pygame.Surface | None = None
    if source is not None:
        size = _fit_size(source, max_w, max_h)
        if size[0] > 0 and size[1] > 0:
            if size == source.get_size():
                result = source.copy() if color is not None else source
            else:
                result = pygame.transform.smoothscale(source, size)
            if color is not None:
                red, green, blue = (int(channel) for channel in color[:3])
                # Исходники — чёрные маски с альфой: добавляем цвет, не трогая альфу.
                result.fill(
                    (red, green, blue, 0),
                    special_flags=pygame.BLEND_RGBA_ADD,
                )
    _icon_scaled_cache[key] = result
    return result


def draw_icon(
    surface: pygame.Surface,
    name: str,
    rect: pygame.Rect | tuple[int, int, int, int],
    *,
    anchor: str = "center",
    color: tuple[int, int, int] | None = None,
    alpha: int | None = None,
) -> pygame.Rect | None:
    """Рисует значок (при необходимости перекрашенный) и возвращает его рамку."""

    if not name:
        return None
    box = pygame.Rect(rect)
    if box.width <= 0 or box.height <= 0:
        return None
    sprite = _scaled_icon(name, box.width, box.height, color)
    if sprite is None:
        return None
    target = sprite.get_rect(**{anchor: getattr(box, anchor)})
    if alpha is not None and alpha < 255:
        copy = sprite.copy()
        copy.set_alpha(max(0, alpha))
        surface.blit(copy, target)
    else:
        surface.blit(sprite, target)
    return target


def _fit_size(source: pygame.Surface, max_w: int, max_h: int) -> tuple[int, int]:
    sw, sh = source.get_size()
    if sw <= 0 or sh <= 0 or max_w <= 0 or max_h <= 0:
        return (0, 0)
    scale = min(max_w / sw, max_h / sh)
    return (max(1, round(sw * scale)), max(1, round(sh * scale)))


def _source_sprite(kind: str, name: str) -> pygame.Surface | None:
    if kind == "tile":
        return tile(name)
    if kind == "gui":
        return gui(name)
    if kind == "coat":
        return coat(name)
    return raw(name)


def _scaled_sprite(kind: str, name: str, max_w: int, max_h: int) -> pygame.Surface | None:
    key = (kind, name, int(max_w), int(max_h))
    if key in _scaled_cache:
        return _scaled_cache[key]
    source = _source_sprite(kind, name)
    result: pygame.Surface | None = None
    if source is not None:
        size = _fit_size(source, max_w, max_h)
        if size[0] > 0 and size[1] > 0:
            if size == source.get_size():
                result = source
            else:
                result = pygame.transform.smoothscale(source, size)
    _scaled_cache[key] = result
    return result


def _scaled_coat(
    name: str,
    max_w: int,
    max_h: int,
    filename: str = "",
) -> pygame.Surface | None:
    """Масштабированный герб с учётом необязательного имени файла из JSON."""

    key = (name, filename, int(max_w), int(max_h))
    if key in _coat_scaled_cache:
        return _coat_scaled_cache[key]
    source = coat(name, filename)
    result: pygame.Surface | None = None
    if source is not None:
        size = _fit_size(source, max_w, max_h)
        if size[0] > 0 and size[1] > 0:
            result = (
                source
                if size == source.get_size()
                else pygame.transform.smoothscale(source, size)
            )
    _coat_scaled_cache[key] = result
    return result


def fit_sprite(kind: str, name: str, width: int, height: int) -> pygame.Surface | None:
    """Возвращает спрайт, вписанный в рамку с сохранением пропорций."""

    return _scaled_sprite(kind, name, width, height)


def draw_sprite(
    surface: pygame.Surface,
    kind: str,
    name: str,
    rect: pygame.Rect | tuple[int, int, int, int],
    *,
    anchor: str = "center",
    alpha: int | None = None,
) -> pygame.Rect | None:
    """Рисует спрайт внутри ``rect`` и возвращает его прямоугольник."""

    box = pygame.Rect(rect)
    sprite = _scaled_sprite(kind, name, box.width, box.height)
    if sprite is None:
        return None
    target = sprite.get_rect(**{anchor: getattr(box, anchor) if anchor != "center" else box.center})
    if alpha is not None and alpha < 255:
        copy = sprite.copy()
        copy.set_alpha(max(0, alpha))
        surface.blit(copy, target)
    else:
        surface.blit(sprite, target)
    return target


def draw_tile(
    surface: pygame.Surface,
    name: str,
    rect: pygame.Rect | tuple[int, int, int, int],
    *,
    anchor: str = "center",
    alpha: int | None = None,
) -> pygame.Rect | None:
    """Рисует спрайт рельефа из листа ``map_tiles.png``; ``None`` — нет ассета."""

    return draw_sprite(surface, "tile", name, rect, anchor=anchor, alpha=alpha)


def draw_gui(
    surface: pygame.Surface,
    name: str,
    rect: pygame.Rect | tuple[int, int, int, int],
    *,
    anchor: str = "center",
    alpha: int | None = None,
) -> pygame.Rect | None:
    """Рисует элемент интерфейса из листа ``RPG_GUI_v1.png``; ``None`` — нет ассета."""

    return draw_sprite(surface, "gui", name, rect, anchor=anchor, alpha=alpha)


def draw_coat(
    surface: pygame.Surface,
    name: str,
    rect: pygame.Rect | tuple[int, int, int, int],
    *,
    anchor: str = "center",
    radius: int = 0,
    border: tuple[int, int, int] | None = None,
    border_width: int = 1,
    alpha: int | None = None,
    filename: str = "",
) -> pygame.Rect | None:
    """Рисует герб державы, вписанный в ``rect`` с сохранением пропорций.

    ``name`` — ключ державы; ``filename`` — необязательное поле ``coat`` из
    ``nations.json`` (например, для новой державы). Если файл герба
    отсутствует, возвращает ``None``; экран сам выбирает фоллбек. Параметры
    ``radius``/``border`` позволяют оформить герб как карточку.
    """

    box = pygame.Rect(rect)
    if box.width <= 0 or box.height <= 0:
        return None
    sprite = _scaled_coat(name, box.width, box.height, filename)
    if sprite is None:
        return None
    target = sprite.get_rect(**{anchor: getattr(box, anchor)})
    picture = sprite
    if radius > 0:
        picture = pygame.Surface(sprite.get_size(), pygame.SRCALPHA)
        picture.blit(sprite, (0, 0))
        mask = _rounded_mask(
            picture.get_size(),
            min(radius, picture.get_width() // 2, picture.get_height() // 2),
        )
        picture.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    if alpha is not None and alpha < 255:
        picture = picture.copy()
        picture.set_alpha(max(0, int(alpha)))
    surface.blit(picture, target.topleft)
    if border is not None and border_width > 0:
        pygame.draw.rect(
            surface,
            border,
            target,
            width=border_width,
            border_radius=max(0, radius),
        )
    return target


def draw_coat_card(
    surface: pygame.Surface,
    name: str,
    rect: pygame.Rect | tuple[int, int, int, int],
    *,
    radius: int = 12,
    frame: tuple[int, int, int] = (86, 60, 36),
    mat: tuple[int, int, int] = (236, 218, 188),
    accent: tuple[int, int, int] = (214, 178, 96),
    filename: str = "",
) -> pygame.Rect | None:
    """Рисует герб в аккуратной прямоугольной рамке с паспарту и тенью.

    Пропорции изображения сохраняются: герб вписывается в поле паспарту,
    а рамка остаётся цельной карточкой независимо от формата исходника.
    Возвращает прямоугольник изображения или ``None``, если герба нет.
    """

    box = pygame.Rect(rect)
    if box.width < 48 or box.height < 40:
        return None
    mat_rect = box.inflate(-12, -12)
    image_rect = mat_rect.inflate(-12, -12)
    if image_rect.width <= 0 or image_rect.height <= 0:
        return None
    sprite = _scaled_coat(
        name, image_rect.width, image_rect.height, filename
    )
    if sprite is None:
        return None
    inner_radius = max(0, radius - 4)
    shadow = pygame.Surface((box.width, box.height), pygame.SRCALPHA)
    pygame.draw.rect(
        shadow,
        (0, 0, 0, 110),
        shadow.get_rect(),
        border_radius=min(radius, box.width // 2, box.height // 2),
    )
    surface.blit(shadow, (box.left + 3, box.top + 4))
    pygame.draw.rect(surface, frame, box, border_radius=radius)
    pygame.draw.rect(surface, accent, box, width=2, border_radius=radius)
    pygame.draw.rect(surface, mat, mat_rect, border_radius=inner_radius)
    pygame.draw.rect(surface, (146, 110, 64), mat_rect, width=1, border_radius=inner_radius)
    target = sprite.get_rect(center=image_rect.center)
    surface.blit(sprite, target.topleft)
    pygame.draw.rect(surface, (54, 36, 22), target.inflate(2, 2), width=1)
    return target


def scaled(name: str, size: tuple[int, int]) -> pygame.Surface | None:
    """Масштабирует изображение до точного размера."""

    w, h = int(size[0]), int(size[1])
    key = ("image", name, w, h)
    if key in _scaled_cache:
        return _scaled_cache[key]
    source = raw(name)
    result: pygame.Surface | None = None
    if source is not None and w > 0 and h > 0:
        if source.get_size() == (w, h):
            result = source
        else:
            result = pygame.transform.smoothscale(source, (w, h))
    _scaled_cache[key] = result
    return result


def cover(
    name: str,
    size: tuple[int, int],
    *,
    tint: tuple[int, int, int] | None = None,
    alpha: int = 255,
) -> pygame.Surface | None:
    """Масштабирует изображение с заполнением кадра и обрезкой по центру."""

    w, h = int(size[0]), int(size[1])
    key = (name, w, h, tint, int(alpha))
    if key in _cover_cache:
        return _cover_cache[key]
    source = raw(name)
    result: pygame.Surface | None = None
    if source is not None and w > 0 and h > 0:
        sw, sh = source.get_size()
        scale = max(w / sw, h / sh)
        scaled_w = max(w, round(sw * scale))
        scaled_h = max(h, round(sh * scale))
        scaled_surface = pygame.transform.smoothscale(source, (scaled_w, scaled_h))
        left = (scaled_w - w) // 2
        top = (scaled_h - h) // 2
        result = scaled_surface.subsurface(pygame.Rect(left, top, w, h)).copy()
        if tint is not None:
            result.fill(tint, special_flags=pygame.BLEND_RGB_MULT)
        if alpha < 255:
            result.set_alpha(max(0, int(alpha)))
    _cover_cache[key] = result
    return result


def _rounded_mask(size: tuple[int, int], radius: int) -> pygame.Surface:
    key = (size[0], size[1], radius)
    mask = _mask_cache.get(key)
    if mask is None:
        mask = pygame.Surface(size, pygame.SRCALPHA)
        pygame.draw.rect(
            mask,
            (255, 255, 255, 255),
            pygame.Rect(0, 0, size[0], size[1]),
            border_radius=radius,
        )
        _mask_cache[key] = mask
    return mask


def draw_cover(
    surface: pygame.Surface,
    name: str,
    rect: pygame.Rect | tuple[int, int, int, int],
    *,
    tint: tuple[int, int, int] | None = None,
    alpha: int = 255,
) -> bool:
    """Рисует фон с заполнением прямоугольника."""

    box = pygame.Rect(rect)
    if box.width <= 0 or box.height <= 0:
        return False
    picture = cover(name, box.size, tint=tint, alpha=alpha)
    if picture is None:
        return False
    surface.blit(picture, box.topleft)
    return True


def draw_card(
    surface: pygame.Surface,
    name: str,
    rect: pygame.Rect | tuple[int, int, int, int],
    *,
    radius: int = 10,
    tint: tuple[int, int, int] | None = None,
    border: tuple[int, int, int] | None = None,
    border_width: int = 1,
) -> bool:
    """Рисует прямоугольную карточку с картинкой, скруглением и рамкой."""

    box = pygame.Rect(rect)
    if box.width <= 0 or box.height <= 0:
        return False
    picture = cover(name, box.size, tint=tint)
    if picture is None:
        return False
    if radius > 0:
        card = picture.copy()
        card.blit(
            _rounded_mask(box.size, min(radius, box.width // 2, box.height // 2)),
            (0, 0),
            special_flags=pygame.BLEND_RGBA_MULT,
        )
        surface.blit(card, box.topleft)
    else:
        surface.blit(picture, box.topleft)
    if border is not None and border_width > 0:
        pygame.draw.rect(
            surface,
            border,
            box,
            width=border_width,
            border_radius=max(0, radius),
        )
    return True


def overlay(
    surface: pygame.Surface,
    rect: pygame.Rect | tuple[int, int, int, int],
    color: tuple[int, int, int, int],
    *,
    radius: int = 0,
) -> None:
    """Полупрозрачная заливка прямоугольника (для тонирования картинок)."""

    box = pygame.Rect(rect)
    if box.width <= 0 or box.height <= 0 or color[3] <= 0:
        return
    layer = pygame.Surface(box.size, pygame.SRCALPHA)
    layer.fill(color)
    if radius > 0:
        clipped = pygame.Surface(box.size, pygame.SRCALPHA)
        clipped.blit(
            _rounded_mask(box.size, min(radius, box.width // 2, box.height // 2)),
            (0, 0),
            special_flags=pygame.BLEND_RGBA_MULT,
        )
        layer.blit(clipped, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    surface.blit(layer, box.topleft)


def _grain(size: tuple[int, int], radius: int, alpha: int) -> pygame.Surface | None:
    key = (size[0], size[1], radius, alpha)
    if key in _grain_cache:
        return _grain_cache[key]
    wood = raw(WOOD_BACKGROUND)
    result: pygame.Surface | None = None
    if wood is not None and size[0] > 0 and size[1] > 0:
        if len(_grain_cache) > 700:
            _grain_cache.clear()
        pattern = pygame.Surface(size, pygame.SRCALPHA)
        tile_w, tile_h = wood.get_size()
        for y in range(0, size[1], tile_h):
            for x in range(0, size[0], tile_w):
                pattern.blit(wood, (x, y))
        pattern.blit(
            _rounded_mask(size, min(radius, size[0] // 2, size[1] // 2)),
            (0, 0),
            special_flags=pygame.BLEND_RGBA_MULT,
        )
        pattern.set_alpha(max(0, alpha))
        result = pattern
    _grain_cache[key] = result
    return result


def draw_grain(
    surface: pygame.Surface,
    rect: pygame.Rect | tuple[int, int, int, int],
    *,
    radius: int = 10,
    alpha: int = 16,
) -> bool:
    """Накладывает лёгкую древесную текстуру на панель."""

    box = pygame.Rect(rect)
    if box.width <= 1 or box.height <= 1:
        return False
    texture = _grain(box.size, radius, alpha)
    if texture is None:
        return False
    surface.blit(texture, box.topleft)
    return True


def nine_slice(
    name: str,
    src_rect: tuple[int, int, int, int],
    size: tuple[int, int],
    margins: tuple[int, int, int, int],
) -> pygame.Surface | None:
    """Растягивает спрайт рамки методом девяти сегментов."""

    width, height = int(size[0]), int(size[1])
    key = (name, src_rect, (width, height), margins)
    if key in _nine_cache:
        return _nine_cache[key]
    source = raw(name)
    result: pygame.Surface | None = None
    if source is not None and width > 0 and height > 0:
        if len(_nine_cache) > 300:
            _nine_cache.clear()
        rx, ry, rw, rh = src_rect
        left, right, top, bottom = margins
        sl = min(left, rw // 2)
        sr = min(right, rw // 2)
        st = min(top, rh // 2)
        sb = min(bottom, rh // 2)
        tl = min(left, width // 2)
        tr = min(right, width - tl)
        tt = min(top, height // 2)
        tb = min(bottom, height - tt)
        src_xs = (rx, rx + sl, rx + rw - sr, rx + rw)
        src_ys = (ry, ry + st, ry + rh - sb, ry + rh)
        dst_xs = (0, tl, width - tr, width)
        dst_ys = (0, tt, height - tb, height)
        result = pygame.Surface((width, height), pygame.SRCALPHA)
        for row in range(3):
            sh = src_ys[row + 1] - src_ys[row]
            dh = dst_ys[row + 1] - dst_ys[row]
            if sh <= 0 or dh <= 0:
                continue
            for col in range(3):
                sw = src_xs[col + 1] - src_xs[col]
                dw = dst_xs[col + 1] - dst_xs[col]
                if sw <= 0 or dw <= 0:
                    continue
                piece = source.subsurface(
                    pygame.Rect(src_xs[col], src_ys[row], sw, sh)
                ).copy()
                if (sw, sh) != (dw, dh):
                    piece = pygame.transform.smoothscale(piece, (dw, dh))
                result.blit(piece, (dst_xs[col], dst_ys[row]))
    _nine_cache[key] = result
    return result


# Безопасные поля девятисегментной рамки кнопки: (слева, справа, сверху,
# снизу). Широкие кнопки используют ``bar`` с более крупными угловыми
# орнаментами; компактные — ``bar_plain``. Подпись и значок должны
# находиться внутри этих полей, иначе текст наезжает на орнамент.
BUTTON_COMPACT_WIDTH = 180
BUTTON_MARGINS_COMPACT = (18, 18, 12, 12)
BUTTON_MARGINS_WIDE = (26, 26, 12, 12)


def button_margins(width: int) -> tuple[int, int, int, int]:
    """Безопасные поля рамки кнопки данной ширины в порядке (л, п, в, н)."""

    if int(width) < BUTTON_COMPACT_WIDTH:
        return BUTTON_MARGINS_COMPACT
    return BUTTON_MARGINS_WIDE


def draw_button(
    surface: pygame.Surface,
    rect: pygame.Rect,
    *,
    accent: bool = False,
    hovered: bool = False,
    enabled: bool = True,
) -> bool:
    """Рисует кнопку из набора RPG GUI; ``False``, если ассет недоступен."""

    if rect.width < 84 or rect.height < 26:
        return False
    compact = rect.width < BUTTON_COMPACT_WIDTH
    suffix = ""
    if not enabled:
        suffix = "_dim"
    elif accent:
        suffix = "_hover" if hovered else "_accent"
    elif hovered:
        suffix = "_hover"
    sprite = ("bar_plain" if compact else "bar") + suffix
    margins = button_margins(rect.width)
    image = nine_slice(
        GUI_SHEET, GUI_RECTS[sprite], rect.size, margins
    )
    if image is None:
        return False
    surface.blit(image, rect.topleft)
    return True


def draw_scroll(
    surface: pygame.Surface,
    name: str,
    rect: pygame.Rect | tuple[int, int, int, int],
    *,
    anchor: str = "center",
) -> pygame.Rect | None:
    """Рисует свиток/конверт/карту из ``assets`` с сохранением пропорций."""

    return draw_sprite(surface, "raw", name, rect, anchor=anchor)
