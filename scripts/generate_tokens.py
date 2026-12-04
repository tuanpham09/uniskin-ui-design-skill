#!/usr/bin/env python3
"""UniSkin token generator — 1 nguồn, sinh ra cho mọi platform.
Usage:
  python3 scripts/generate_tokens.py [--style clean] [--root <project-root>]
  (Windows: use `python` instead of `python3`. Python >= 3.8, stdlib only.)
Lock lookup order: --root -> CWD (project root) -> tokens/uniskin.config.json
in the skill folder (fallback). The lock lives in the USER's project root
(<project>/uniskin.config.json); the skill folder only ships a sample lock.
Reads the lock, writes generated platform files next to that lock
(<project>/tokens/... when the lock is in a project, tokens/... in the
skill folder when using the fallback sample). Generated files:
  flutter/uniskin_theme.dart, android/UniSkinColors.kt,
  ios/UniSkinColors.swift, web/tokens.css  (regenerated, do not edit by hand)
Generates every token group present in the lock: colors (incl. error /
success / warning / border), radius, spacing, typography, motion, fab, nav,
shadow (light / medium), border (style + width, one-side styles included),
components (dropdown / nav / toast / fab picked to use later + 27 thành
phần mở rộng Tuấn chốt 01/12/2026 ~00:58 — breadcrumb, pagination,
stepper, backButton, table, progress, chart, image, videoPlayer,
datePicker, timePicker, calendar, slider, fileUpload, autocomplete, map,
ghostButton, dangerButton, buttonLoading, tooltip, popover, spinner,
notification, accordion, collapsible, rating, comment — emitted as
UniSkinComponents + --uniskin-component-* and kept in sync with
tokens.nav.type / tokens.fab.type).
Border style: lock["border"]["style"] (full | top | bottom | left | right |
none, default full) + lock["border"]["width"] (1 thin | 2 medium | 3 thick,
default 1). Web emits --uniskin-border-style / --uniskin-border-width plus
one --uniskin-border-<side> var per side (value or "none"); Flutter /
Kotlin / Swift emit a UniSkinBorder group (style + width) — per-side use
is Border(top: BorderSide(...)) / BorderSide per edge, never a hand-written
border value. Color always comes from tokens.colors.border.
Border per component (color-system.md §11b, user chốt 01/12/2026 ~00:47):
lock["border"]["components"] gives each component its own border —
card full 1, input full 1, buttonPrimary none, buttonSecondary full 1,
listRow bottom 1, divider bottom 1, chip full 1 (missing components block
= this default table). LUẬT MẶC ĐỊNH ĐẦY ĐỦ (user chốt 01/12/2026
~17:22): setup.py always writes all 7 into the lock, even when the user
skips the Border step; only a type the user overrides changes, the rest
keep their defaults — so the effective table is always complete (7/7).
Emitted per component on all 4 platforms: web
--uniskin-border-<component>-style/width/<side>, Flutter/Kotlin/Swift
UniSkinBorder<Card|Input|ButtonPrimary|ButtonSecondary|ListRow|Divider|Chip>.
Shadow switch: lock["shadow"]["mode"] == "off" makes the whole app flat —
every generated shadow token becomes "none" on all 4 platforms.
Shadow style: lock["shadow"]["style"] (soft | lifted | tinted | hard,
default soft) transforms the style's base SOFT shadow values — soft = base
as-is (light, default); lifted = bigger offset/blur/opacity; tinted = same
geometry, color = palette primary; hard = offset, no blur, solid text color
(brutalist, for Mono).
Rule: never edit a generated file by hand. Change the lock, rerun this.
"""
import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def find_lock(root_arg):
    """Lock lookup order: --root -> CWD (project root) -> skill tokens/ (fallback)."""
    candidates = []
    if root_arg:
        p = pathlib.Path(root_arg)
        candidates.append(p if p.is_file() else p / "uniskin.config.json")
    candidates.append(pathlib.Path.cwd() / "uniskin.config.json")
    candidates.append(ROOT / "tokens" / "uniskin.config.json")
    for c in candidates:
        if c.exists():
            return c
    return candidates[-1]


def out_base(lock_path):
    """tokens/ dir next to the lock: project tokens/ if lock is in a project,
    the skill's own tokens/ if the lock is the sample in the skill folder."""
    if lock_path.parent.name == "tokens":
        return lock_path.parent
    return lock_path.parent / "tokens"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--style", default=None)
    ap.add_argument("--root", default=None, help="project root holding uniskin.config.json")
    args = ap.parse_args()
    lock_path = find_lock(args.root)
    try:
        lock_label = str(lock_path.relative_to(ROOT))
    except ValueError:
        lock_label = lock_path.name + " (project root)"
    cfg = json.loads(lock_path.read_text())
    style = args.style or cfg.get("style", "clean")
    tok = cfg["tokens"]
    c = tok.get("colors", {})
    r = tok.get("radius", {})
    s = tok.get("spacing", {})
    t = tok.get("typography", {})
    m = tok.get("motion", {})
    fab = tok.get("fab", {})
    nav = tok.get("nav", {})
    shadow = tok.get("shadow", {})
    # Shadow switch (lock["shadow"]["mode"], default on): mode=off flattens
    # the whole app — every generated shadow token becomes "none".
    if cfg.get("shadow", {}).get("mode", "on") == "off":
        shadow = {k: "none" for k in shadow} if shadow else {"light": "none", "medium": "none"}
    # Shadow style (lock["shadow"]["style"], default soft): transforms the
    # style's base SOFT values. soft = base as-is (light, default);
    # lifted = bigger offset/blur/opacity; tinted = same geometry, color =
    # palette primary; hard = offset, no blur, solid text color (brutalist).
    _SHADOW_RE = re.compile(r"^(-?\d+(?:px)?) (-?\d+)px (\d+)px rgba\((\d+),(\d+),(\d+),([\d.]+)\)$")

    def _hex_rgb(h):
        h = str(h).lstrip("#")
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) if len(h) == 6 else (15, 23, 42)

    def _apply_shadow_style(base, style_name, primary, text):
        if style_name == "soft":
            return dict(base)
        out = {}
        pr, pg, pb = _hex_rgb(primary)
        for k, v in base.items():
            if v == "none":
                # mono has no base shadow; only hard gives it one.
                out[k] = ("2px 2px 0 #111111" if k == "light" else "4px 4px 0 #111111") if style_name == "hard" else "none"
                continue
            m = _SHADOW_RE.match(str(v).strip())
            if not m:
                out[k] = v
                continue
            x, y, blur, r, g, b, a = m.groups()
            x, y, blur, a = int(x), int(y), int(blur), float(a)
            if style_name == "lifted":
                if k == "light":
                    out[k] = f"{x} {y + 2}px {blur * 2}px rgba({r},{g},{b},{min(a + 0.04, 0.18):.2f})"
                else:
                    out[k] = f"{x} {y + 4}px {blur + 8}px rgba({r},{g},{b},{min(a + 0.04, 0.20):.2f})"
            elif style_name == "tinted":
                out[k] = f"{x} {y}px {blur}px rgba({pr},{pg},{pb},{min(a + 0.02, 0.16):.2f})"
            elif style_name == "hard":
                col = text if text else "#111111"
                out[k] = f"2px 2px 0 {col}" if k == "light" else f"4px 4px 0 {col}"
            else:
                out[k] = v
        return out

    _shadow_style = cfg.get("shadow", {}).get("style", "soft")
    if cfg.get("shadow", {}).get("mode", "on") != "off":
        shadow = _apply_shadow_style(shadow, _shadow_style, c.get("primary", "#2563EB"), c.get("text", "#0F172A"))

    # Border style (lock["border"], user chốt 01/12/2026 ~00:41): full =
    # all 4 sides (default); top/bottom/left/right = one side only
    # (left = accent bar); none = no border at all. width 1 thin /
    # 2 medium / 3 thick. Color always tokens.colors.border.
    _border = cfg.get("border", {})
    _bstyle = _border.get("style", "full")
    _bwidth = _border.get("width", 1)
    _bcolor = c.get("border", "")
    _border_side = {}
    for _side in ("top", "bottom", "left", "right"):
        _border_side[_side] = (f"{_bwidth}px solid {_bcolor}"
                               if _bstyle in ("full", _side) and _bcolor else "none")

    # Border per component (references/color-system.md §11b, user chốt
    # 01/12/2026 ~00:47): each component has its own border — card full 1,
    # input full 1 (focus: 2px primary, a state rule, no separate token),
    # buttonPrimary none (primary bg + shadow), buttonSecondary full 1,
    # listRow bottom 1, divider bottom 1, chip full 1. lock["border"]
    # ["components"] overrides per component; a missing components block
    # (old locks) falls back to this default table.
    _COMPONENTS = ("card", "input", "buttonPrimary", "buttonSecondary",
                   "listRow", "divider", "chip")
    _COMP_SLUG = {"card": "card", "input": "input",
                  "buttonPrimary": "button-primary",
                  "buttonSecondary": "button-secondary",
                  "listRow": "list-row", "divider": "divider", "chip": "chip"}
    _COMP_CLASS = {"card": "Card", "input": "Input",
                   "buttonPrimary": "ButtonPrimary",
                   "buttonSecondary": "ButtonSecondary",
                   "listRow": "ListRow", "divider": "Divider", "chip": "Chip"}
    _DEFAULT_COMP_BORDERS = {
        "card": ("full", 1), "input": ("full", 1),
        "buttonPrimary": ("none", 1), "buttonSecondary": ("full", 1),
        "listRow": ("bottom", 1), "divider": ("bottom", 1),
        "chip": ("full", 1),
    }
    _comp_border = {}
    for _name in _COMPONENTS:
        _spec = (_border.get("components", {}) or {}).get(_name, {}) or {}
        _comp_border[_name] = (
            _spec.get("style", _DEFAULT_COMP_BORDERS[_name][0]),
            _spec.get("width", _DEFAULT_COMP_BORDERS[_name][1]),
        )

    def _comp_side(name, side):
        _st, _w = _comp_border[name]
        return (f"{_w}px solid {_bcolor}"
                if _st in ("full", side) and _bcolor else "none")

    # Components picked to use later (lock["components"], user chốt
    # 01/12/2026 ~00:54 + mở rộng 27 thành phần 01/12/2026 ~00:58):
    # dropdown sheet/menu/search, nav bottom-tab/pill/rail/top/fab-notch/
    # segmented/side-nav, toast bottom/top/left/right, fab single/
    # speed-dial/extended/draggable; breadcrumb compact/full/dropdown,
    # pagination numbers/prev-next/infinite, stepper dots/numbered/bar,
    # backButton icon/icon-label/text, table clean/zebra/card, progress
    # bar/ring/text, chart bar/line/spark, image rounded/full-bleed/
    # thumb, videoPlayer minimal/full/vertical, datePicker month/wheel/
    # typed, timePicker wheel/clock/typed, calendar month/multi/events,
    # slider single/range/withInput, fileUpload dragdrop/button/camera,
    # autocomplete below/rich/fullscreen, map static/interactive/
    # withList, ghostButton bordered/text-only/tinted, dangerButton
    # solid/outlined/text-only-2step, buttonLoading spinner-label/
    # spinner-verb/collapse-circle, tooltip short-dark/titled/
    # with-shortcut, popover action-menu/titled-card/filter-panel,
    # spinner ring/ring-label/dots, notification list/grouped-day/
    # unread-only, accordion/collapsible/rating/comment 1/2/3 (số style,
    # xem references/accordion-comment.md §6). Missing block (old locks)
    # falls back to the defaults. Generated tokens keep nav.type /
    # fab.type in sync with the chosen kinds.
    _COMP_CHOICES = {
        "dropdown": ("sheet", ("sheet", "menu", "search")),
        "nav": ("bottom-tab", ("bottom-tab", "pill", "rail", "top", "fab-notch", "segmented", "side-nav")),
        "toast": ("bottom", ("bottom", "top", "left", "right")),
        "fab": ("single", ("single", "speed-dial", "extended", "draggable")),
        "breadcrumb": ("compact", ("compact", "full", "dropdown")),
        "pagination": ("prev-next", ("numbers", "prev-next", "infinite")),
        "stepper": ("dots", ("dots", "numbered", "bar")),
        "backButton": ("icon-label", ("icon", "icon-label", "text")),
        "table": ("clean", ("clean", "zebra", "card")),
        "progress": ("bar", ("bar", "ring", "text")),
        "chart": ("bar", ("bar", "line", "spark")),
        "image": ("rounded", ("rounded", "full-bleed", "thumb")),
        "videoPlayer": ("minimal", ("minimal", "full", "vertical")),
        "datePicker": ("month", ("month", "wheel", "typed")),
        "timePicker": ("wheel", ("wheel", "clock", "typed")),
        "calendar": ("month", ("month", "multi", "events")),
        "slider": ("single", ("single", "range", "withInput")),
        "fileUpload": ("button", ("dragdrop", "button", "camera")),
        "autocomplete": ("below", ("below", "rich", "fullscreen")),
        "map": ("static", ("static", "interactive", "withList")),
        "ghostButton": ("bordered", ("bordered", "text-only", "tinted")),
        "dangerButton": ("solid", ("solid", "outlined", "text-only-2step")),
        "buttonLoading": ("spinner-label", ("spinner-label", "spinner-verb", "collapse-circle")),
        "tooltip": ("short-dark", ("short-dark", "titled", "with-shortcut")),
        "popover": ("action-menu", ("action-menu", "titled-card", "filter-panel")),
        "spinner": ("ring", ("ring", "ring-label", "dots")),
        "notification": ("list", ("list", "grouped-day", "unread-only")),
        "accordion": ("1", ("1", "2", "3")),
        "collapsible": ("1", ("1", "2", "3")),
        "rating": ("1", ("1", "2", "3")),
        "comment": ("1", ("1", "2", "3")),
    }
    _picked = {}
    for _k, (_d, _opts) in _COMP_CHOICES.items():
        _v = (cfg.get("components", {}) or {}).get(_k, _d)
        _picked[_k] = _v if _v in _opts else _d
    nav = dict(nav)
    nav["type"] = _picked["nav"]
    fab = dict(fab)
    fab["type"] = _picked["fab"]

    def g(d, k, default=""):
        return d.get(k, default)

    def num(v):
        """True for real numbers, False for bools (bool is a subclass of int)."""
        return isinstance(v, (int, float)) and not isinstance(v, bool)

    def hex_argb(h):
        return "0xFF" + str(h).lstrip("#").upper()

    def hex_uikit(h):
        return str(h).lstrip("#").upper()

    def color_lines(prefix, fmt):
        lines = []
        for k in ("bg", "surface", "text", "muted", "primary", "onPrimary",
                  "accent", "error", "success", "warning", "border"):
            if k in c:
                lines.append(fmt(k, c[k]))
        return lines

    def shadow_lines_dart():
        return [f"  static const {k} = '{v}';" for k, v in shadow.items() if isinstance(v, str)]

    def shadow_lines_kt():
        return [f'    val {k} = "{v}"' for k, v in shadow.items() if isinstance(v, str)]

    def shadow_lines_swift():
        return [f'    static let {k} = "{v}"' for k, v in shadow.items() if isinstance(v, str)]

    dart = "\n".join([
        "// GENERATED by scripts/generate_tokens.py — do not edit by hand.",
        f"// Style: {style} — change via `UniSkin change style <name>`, then rerun.",
        "// Lock: " + lock_label,
        "import 'package:flutter/material.dart';",
        "class UniSkinColors {",
        *[f"  static const {k} = Color({hex_argb(v)});" for k, v in
          [(k, c[k]) for k in ("bg", "surface", "text", "muted", "primary", "onPrimary", "accent", "error", "success", "warning", "border") if k in c]],
        "}",
        "class UniSkinShadow {",
        *shadow_lines_dart(),
        "}",
        "class UniSkinBorder {",
        f"  static const style = '{_bstyle}';",
        f"  static const width = {_bwidth}.0;",
        "}",
        *[line for _n in _COMPONENTS for line in (
            f"class UniSkinBorder{_COMP_CLASS[_n]} {{",
            f"  static const style = '{_comp_border[_n][0]}';",
            f"  static const width = {_comp_border[_n][1]}.0;",
            "}",
        )],
        "class UniSkinRadius {",
        *[f"  static const {k} = {v}.0;" for k, v in r.items() if num(v)],
        "}",
        "class UniSkinSpacing {",
        *[f"  static const {k} = {v}.0;" for k, v in s.items() if num(v)],
        "}",
        "class UniSkinTypography {",
        *[f"  static const {k} = {v};" for k, v in t.items() if num(v)],
        *[f"  static const {k} = '{v}';" for k, v in t.items() if isinstance(v, str)],
        "}",
        "class UniSkinMotion {",
        f"  static const durationMs = {g(m, 'durationMs', 200)};",
        f"  static const easing = '{g(m, 'easing', 'system')}';",
        "}",
        "class UniSkinFab {",
        *[f"  static const {k} = {v};" for k, v in fab.items() if num(v)],
        *[f"  static const {k} = '{v}';" for k, v in fab.items() if isinstance(v, str)],
        *[f"  static const {k} = {'true' if v else 'false'};" for k, v in fab.items() if isinstance(v, bool)],
        "}",
        "class UniSkinNav {",
        *[f"  static const {k} = {v};" for k, v in nav.items() if num(v)],
        *[f"  static const {k} = '{v}';" for k, v in nav.items() if isinstance(v, str)],
        "}",
        "class UniSkinComponents {",
        *[f"  static const {k} = '{v}';" for k, v in _picked.items()],
        "}",
        "",
    ])

    kt = "\n".join([
        "// GENERATED by scripts/generate_tokens.py — do not edit by hand.",
        f"// Style: {style} — change via `UniSkin change style <name>`, then rerun.",
        "// Lock: " + lock_label,
        "package com.uniskin",
        "import androidx.compose.ui.graphics.Color",
        "object UniSkinColors {",
        *[f"    val {k} = Color({hex_argb(v)})" for k, v in
          [(k, c[k]) for k in ("bg", "surface", "text", "muted", "primary", "onPrimary", "accent", "error", "success", "warning", "border") if k in c]],
        "}",
        "object UniSkinShadow {",
        *shadow_lines_kt(),
        "}",
        "object UniSkinBorder {",
        f'    val style = "{_bstyle}"',
        f"    val width = {_bwidth}.dp",
        "}",
        *[line for _n in _COMPONENTS for line in (
            f"object UniSkinBorder{_COMP_CLASS[_n]} {{",
            f'    val style = "{_comp_border[_n][0]}"',
            f"    val width = {_comp_border[_n][1]}.dp",
            "}",
        )],
        "object UniSkinRadius {",
        *[f"    val {k} = {v}.dp" for k, v in r.items() if num(v)],
        "}",
        "object UniSkinSpacing {",
        *[f"    val {k} = {v}.dp" for k, v in s.items() if num(v)],
        "}",
        "object UniSkinTypography {",
        *[f"    val {k} = {v}" for k, v in t.items() if num(v)],
        *[f'    val {k} = "{v}"' for k, v in t.items() if isinstance(v, str)],
        "}",
        "object UniSkinMotion {",
        f"    val durationMs = {g(m, 'durationMs', 200)}",
        f'    val easing = "{g(m, "easing", "system")}"',
        "}",
        "object UniSkinFab {",
        *[f"    val {k} = {v}" for k, v in fab.items() if num(v)],
        *[f'    val {k} = "{v}"' for k, v in fab.items() if isinstance(v, str)],
        *[f"    val {k} = {'true' if v else 'false'}" for k, v in fab.items() if isinstance(v, bool)],
        "}",
        "object UniSkinNav {",
        *[f"    val {k} = {v}" for k, v in nav.items() if num(v)],
        *[f'    val {k} = "{v}"' for k, v in nav.items() if isinstance(v, str)],
        "}",
        "object UniSkinComponents {",
        *[f'    val {k} = "{v}"' for k, v in _picked.items()],
        "}",
        "",
    ])

    swift = "\n".join([
        "// GENERATED by scripts/generate_tokens.py — do not edit by hand.",
        f"// Style: {style} — change via `UniSkin change style <name>`, then rerun.",
        "// Lock: " + lock_label,
        "import SwiftUI",
        "enum UniSkinColors {",
        *[f'    static let {k} = Color(hex: "{hex_uikit(v)}")' for k, v in
          [(k, c[k]) for k in ("bg", "surface", "text", "muted", "primary", "onPrimary", "accent", "error", "success", "warning", "border") if k in c]],
        "}",
        "enum UniSkinShadow {",
        *shadow_lines_swift(),
        "}",
        "enum UniSkinBorder {",
        f'    static let style = "{_bstyle}"',
        f"    static let width: CGFloat = {_bwidth}",
        "}",
        *[line for _n in _COMPONENTS for line in (
            f"enum UniSkinBorder{_COMP_CLASS[_n]} {{",
            f'    static let style = "{_comp_border[_n][0]}"',
            f"    static let width: CGFloat = {_comp_border[_n][1]}",
            "}",
        )],
        "enum UniSkinRadius {",
        *[f"    static let {k}: CGFloat = {v}" for k, v in r.items() if num(v)],
        "}",
        "enum UniSkinTypography {",
        *[f"    static let {k}: CGFloat = {v}" for k, v in t.items() if num(v)],
        *[f'    static let {k} = "{v}"' for k, v in t.items() if isinstance(v, str)],
        "}",
        "enum UniSkinMotion {",
        f"    static let durationMs = {g(m, 'durationMs', 200)}",
        f"    static let easing = \"{g(m, 'easing', 'system')}\"",
        "}",
        "enum UniSkinFab {",
        *[f"    static let {k}: CGFloat = {v}" for k, v in fab.items() if num(v)],
        *[f'    static let {k} = "{v}"' for k, v in fab.items() if isinstance(v, str)],
        *[f"    static let {k} = {'true' if v else 'false'}" for k, v in fab.items() if isinstance(v, bool)],
        "}",
        "enum UniSkinNav {",
        *[f"    static let {k}: CGFloat = {v}" for k, v in nav.items() if num(v)],
        *[f'    static let {k} = "{v}"' for k, v in nav.items() if isinstance(v, str)],
        "}",
        "enum UniSkinComponents {",
        *[f'    static let {k} = "{v}"' for k, v in _picked.items()],
        "}",
        "",
    ])

    css_vars = []
    for k, v in c.items():
        css_vars.append((k.replace("onPrimary", "on-primary"), v))
    for k, v in r.items():
        if num(v):
            css_vars.append((f"radius-{k}", f"{v}px"))
    for k, v in s.items():
        if num(v):
            css_vars.append((f"spacing-{k}", f"{v}px"))
    for k, v in t.items():
        if num(v):
            css_vars.append((f"font-{k}", str(v) if k == "lineHeight" else f"{v}px"))
    css_vars.append(("motion-duration", f"{g(m, 'durationMs', 200)}ms"))
    css_vars.append(("motion-easing", str(g(m, "easing", "system"))))
    for k, v in fab.items():
        if num(v):
            css_vars.append((f"fab-{k}", f"{v}ms" if k == "staggerMs" else (f"{v}px" if k in ("main", "mini") else str(v))))
        elif isinstance(v, bool):
            css_vars.append((f"fab-{k}", "true" if v else "false"))
    for k, v in nav.items():
        if num(v):
            css_vars.append((f"nav-{k}", f"{v}px" if k in ("barHeight", "iconSize") else str(v)))
    for k, v in _picked.items():
        css_vars.append((f"component-{k}", v))
    for k, v in shadow.items():
        if isinstance(v, str):
            css_vars.append((f"shadow-{k}", v))
    css_vars.append(("border-style", _bstyle))
    css_vars.append(("border-width", f"{_bwidth}px"))
    for _side in ("top", "bottom", "left", "right"):
        css_vars.append((f"border-{_side}", _border_side[_side]))
    for _n in _COMPONENTS:
        _slug = _COMP_SLUG[_n]
        css_vars.append((f"border-{_slug}-style", _comp_border[_n][0]))
        css_vars.append((f"border-{_slug}-width", f"{_comp_border[_n][1]}px"))
        for _side in ("top", "bottom", "left", "right"):
            css_vars.append((f"border-{_slug}-{_side}", _comp_side(_n, _side)))
    css = ("/* GENERATED by scripts/generate_tokens.py — do not edit by hand. */\n"
           f"/* Style: {style} — Lock: {lock_label} */\n:root {{\n"
           + "".join(f"  --uniskin-{k}: {v};\n" for k, v in css_vars) + "}\n")

    base = out_base(lock_path)
    for rel, content in [
        ("flutter/uniskin_theme.dart", dart),
        ("android/UniSkinColors.kt", kt),
        ("ios/UniSkinColors.swift", swift),
        ("web/tokens.css", css),
    ]:
        p = base / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content)
        print("wrote", p)
    print(f"style={style} primary={c.get('primary')} lock={lock_label}")


if __name__ == "__main__":
    main()
