#!/usr/bin/env python3
"""UniSkin check — `UniSkin check` / `python3 scripts/check.py`
Fails (exit 1) if any Global rule is broken. Pass = all green.
Checks:
  C1 lock exists and locked=true
  C2 no hard-coded hex outside tokens/
  C3 no emoji / text-icon characters in .md/.json/.css/.py/.dart/.kt/.swift
  C4 contrast WCAG: text/bg, muted/bg, white/primary >= 4.5:1
  C5 nav maxTabs <= 5, fab speedDialMax <= 3, touch targets in config
  C6 generated platform files agree on primary color — read from the
     tokens/ dir NEXT TO THE LOCK being checked (project tokens/ when
     --root points at a project, skill tokens/ only for the sample lock).
     Never compare a project lock against the skill's own token files.
  C7 typography scale present, icon set == lucide
  C8 every skin in skins.json passes contrast+touch+motion+font
  C9 custom colors (references/custom-colors.md): when lock has a "custom"
     block, text/bg, white/primary, white/button, muted/bg >= 4.5:1,
     border/bg >= 1.3:1 (visible), white/secondary >= 4.5:1 if set.
     Missing custom keys fall back to the locked palette/style.
  C10 shadow switch (references/color-system.md §10): lock["shadow"]
     ["mode"] must be "on" or "off"; generated token files next to the
     lock must agree — mode=off means every generated shadow token is
     "none", mode=on means at least one generated shadow is a real
     box-shadow (not "none").
  C11 border style (references/color-system.md §11): lock["border"]
     ["style"] must be full/top/bottom/left/right/none and ["width"]
     must be 1/2/3; generated token files next to the lock must agree —
     web tokens.css carries --uniskin-border-style / --uniskin-border-
     width and one --uniskin-border-<side> per side (a side has the
     "Npx solid <border-color>" value exactly when the style covers
     it, "none" otherwise), and the Flutter file carries the same
     UniSkinBorder.style.
  C13 border per component (references/color-system.md §11b): lock
     ["border"]["components"] (optional — old locks without it fall
     back to the default table) must only name the 7 known components
     (card/input/buttonPrimary/buttonSecondary/listRow/divider/chip)
     with a valid style/width each; generated web tokens must agree
     per component (--uniskin-border-<component>-style/width and one
     --uniskin-border-<component>-<side> per side).
  C14 screen variants, OPT-IN per screen (references/variants.md,
     user chốt 01/12/2026 ~00:52): lock["variants"] only lists screens
     the user explicitly picked — a missing screen means default
     variant 1, never an error. Listed keys must be known screens and
     values must be ints in 1..max (login 1-11, dashboard 1-3, chat 1-3,
     every other screen 1-3). Mascot variants (login 6, dashboard 3)
     require lock["mascot"]["enabled"] to be true.
  C15 components picked to use later (references/navigation-bar.md,
     references/form-controls.md, references/toast.md,
     references/fab.md, user chốt 01/12/2026 ~00:54 + mở rộng 27 thành
     phần 01/12/2026 ~00:58 — references/pagination-breadcrumb.md,
     references/table-data.md, references/date-time-picker.md,
     references/slider-upload.md, references/buttons-feedback.md,
     references/tooltip-popover.md, references/accordion-comment.md):
     lock ["components"] (optional — old locks without it fall back to
     the defaults) must only name the 31 known keys (dropdown/nav/
     toast/fab + breadcrumb/pagination/stepper/backButton/table/
     progress/chart/image/videoPlayer/datePicker/timePicker/calendar/
     slider/fileUpload/autocomplete/map/ghostButton/dangerButton/
     buttonLoading/tooltip/popover/spinner/notification/accordion/
     collapsible/rating/comment) with values in the allowed sets
     (dropdown sheet/menu/search, nav bottom-tab/pill/rail/top/
     fab-notch/segmented/side-nav, toast bottom/top/left/right, fab
     single/speed-dial/extended/draggable, breadcrumb compact/full/
     dropdown, pagination numbers/prev-next/infinite, stepper dots/
     numbered/bar, backButton icon/icon-label/text, table clean/zebra/
     card, progress bar/ring/text, chart bar/line/spark, image rounded/
     full-bleed/thumb, videoPlayer minimal/full/vertical, datePicker
     month/wheel/typed, timePicker wheel/clock/typed, calendar month/
     multi/events, slider single/range/withInput, fileUpload dragdrop/
     button/camera, autocomplete below/rich/fullscreen, map static/
     interactive/withList, ghostButton bordered/text-only/tinted,
     dangerButton solid/outlined/text-only-2step, buttonLoading
     spinner-label/spinner-verb/collapse-circle, tooltip short-dark/
     titled/with-shortcut, popover action-menu/titled-card/filter-panel,
     spinner ring/ring-label/dots, notification list/grouped-day/
     unread-only, accordion/collapsible/rating/comment 1/2/3); a missing
     key falls back to its default, never an error. One check per key
     (31) + one check for unknown keys + one check that generated
     tokens next to the lock agree — web tokens.css carries
     --uniskin-component-<kind> per kind, the Flutter file carries
     the same values in UniSkinComponents, and tokens.nav.type /
     tokens.fab.type match the picked nav / fab when present.
     tokens.fab.type match the picked nav / fab when present.
Usage: python3 scripts/check.py [--root .]
  --root <dir>  project root holding uniskin.config.json (default: search
                CWD, then tokens/uniskin.config.json in the skill folder)
Lock lookup order: --root -> CWD (project root) -> skill tokens/ (fallback).
The lock lives in the USER's project root (<project>/uniskin.config.json);
the skill folder only ships a sample lock. Windows: use `python` instead
of `python3`. Python >= 3.8, stdlib only.
"""
import argparse
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
fails, passes = [], []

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

def ok(name, cond, detail=""):
    (passes if cond else fails).append(f"{name}: {detail}" if detail else name)

def rel_lum(hexcol):
    h = hexcol.lstrip("#")
    r, g, b = (int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = f(r), f(g), f(b)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def contrast(a, b):
    la, lb = rel_lum(a), rel_lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)

_args = argparse.ArgumentParser()
_args.add_argument("--root", default=None, help="project root holding uniskin.config.json")
cfg_path = find_lock(_args.parse_args().root)
cfg = json.loads(cfg_path.read_text()) if cfg_path.exists() else {}
_palette_ids = [p.get("id") for p in json.loads((ROOT / "tokens" / "skins.json").read_text()).get("palettes", [])]
_bg = cfg.get("background", {})
ok("C1 lock", cfg.get("locked") is True and cfg.get("style") and str(cfg.get("palette", "")).lower() in _palette_ids and _bg.get("mode") in ("white", "color") and (_bg.get("mode") == "color" or _bg.get("color", "#FFFFFF") == "#FFFFFF"), f"locked={cfg.get('locked')} style={cfg.get('style')} palette={cfg.get('palette')} bg={_bg.get('mode')} lock={cfg_path}")

# C2: hex outside tokens/
bad = []
for p in ROOT.rglob("*"):
    if not p.is_file() or p.suffix not in (".md", ".css", ".py", ".dart", ".kt", ".swift"):
        continue
    if "tokens/" in str(p.relative_to(ROOT)) or str(p.relative_to(ROOT)).startswith("scripts/"):
        continue
    # allow hex only in color-system reference table (documented pairs),
    # in buttons-feedback.md §2a (documents the same error token
    # #DC2626 as an example — 01/12/2026, same rationale; the file itself
    # must not be edited, it is a reference doc), and in
    # reference-analysis-login.md (measured sample colors from reference
    # screenshots, 01/12/2026 ~01:03 — documents the exact hex measured
    # from the samples, including 2 that FAIL contrast on purpose; it is
    # a measurement record, not tokens to copy).
    if str(p.relative_to(ROOT)) in ("references/color-system.md",
                                    "references/buttons-feedback.md",
                                    "references/reference-analysis-login.md"):
        continue
    t = p.read_text(errors="ignore")
    # strip code fences mentioning hex in docs? keep strict: any hex counts
    for m in HEX_RE.finditer(t):
        bad.append(f"{p.relative_to(ROOT)}:{m.group(0)}")
ok("C2 no hard-coded hex outside tokens/", not bad, "; ".join(bad[:5]) or "none found")

# C3: emoji / text icons
bad_emoji = []
for p in ROOT.rglob("*"):
    if not p.is_file() or p.suffix not in (".md", ".json", ".css", ".py", ".dart", ".kt", ".swift"):
        continue
    t = p.read_text(errors="ignore")
    if any(ord(ch) >= 0x1F300 for ch in t):
        bad_emoji.append(str(p.relative_to(ROOT)))
ok("C3 no emoji/text-icons", not bad_emoji, "; ".join(bad_emoji) or "none found")

# C4: contrast
c = cfg.get("tokens", {}).get("colors", {})
if c:
    for name, a, b in [("text/bg", c["text"], c["bg"]), ("muted/bg", c["muted"], c["bg"]), ("white/primary", "#FFFFFF", c["primary"])]:
        ratio = contrast(a, b)
        ok(f"C4 contrast {name}", ratio >= 4.5, f"{ratio:.2f}:1")
else:
    ok("C4 contrast", False, "no colors in lock")

# C5: nav / fab limits
tok = cfg.get("tokens", {})
nav = tok.get("nav", {})
fab = tok.get("fab", {})
ok("C5 nav maxTabs<=5", nav.get("maxTabs", 99) <= 5, f"maxTabs={nav.get('maxTabs')}")
ok("C5 fab speedDialMax<=3", fab.get("speedDialMax", 99) <= 3, f"speedDialMax={fab.get('speedDialMax')}")

# C6: platform files agree on primary — token files NEXT TO THE LOCK.
# If the lock lives in a project root, generated files live in
# <project>/tokens/... (generate_tokens.py --root writes them there).
# If the lock IS the sample in the skill's tokens/, the files are there.
# BUG (fixed 01/12/2026): C6 used to always read the skill's own token
# files, so a project lock with a different primary (e.g. Ocean #0369A1)
# failed even after generate_tokens.py --root had run correctly.
if cfg_path.parent.name == "tokens":
    _tok_dir = cfg_path.parent
else:
    _tok_dir = cfg_path.parent / "tokens"
primary = c.get("primary", "").upper()
checks = {
    "flutter": (_tok_dir / "flutter/uniskin_theme.dart", "0xFF" + primary.lstrip("#")),
    "kotlin": (_tok_dir / "android/UniSkinColors.kt", "0xFF" + primary.lstrip("#")),
    "swift": (_tok_dir / "ios/UniSkinColors.swift", primary.lstrip("#")),
    "web": (_tok_dir / "web/tokens.css", primary),
}
for plat, (p, needle) in checks.items():
    ok(f"C6 {plat} primary=={primary}", p.exists() and needle.upper() in p.read_text(errors="ignore").upper(), f"{p.name} {'found' if p.exists() else 'missing — run generate_tokens.py --root <project>'}")

# C8: every skin in skins.json must pass Global rules (not just the locked one)
_skins = json.loads((ROOT / "tokens" / "skins.json").read_text()).get("skins", [])
_c8_bad = []
for s in _skins:
    cc = s.get("colors", {})
    for name, a, b in [("text/bg", cc.get("text", ""), cc.get("bg", "")), ("muted/bg", cc.get("muted", ""), cc.get("bg", "")), ("white/primary", "#FFFFFF", cc.get("primary", ""))]:
        if not a or not b or contrast(a, b) < 4.5:
            _c8_bad.append(f"{s.get('id')}:{name}")
    if s.get("button", {}).get("height", 0) < 44:
        _c8_bad.append(f"{s.get('id')}:button<44")
    if not (150 <= s.get("motion", {}).get("durationMs", 0) <= 300):
        _c8_bad.append(f"{s.get('id')}:motion")
    if not s.get("typography", {}).get("font"):
        _c8_bad.append(f"{s.get('id')}:no-font")
ok("C8 all skins pass contrast+touch+motion+font", len(_skins) == 8 and not _c8_bad, f"{len(_skins)} skins; " + ("; ".join(_c8_bad[:5]) or "all OK"))

# C9: custom colors — only enforced when lock has a "custom" block.
# Missing keys fall back to the locked palette/style (tokens.colors).
_custom = cfg.get("custom", {})
if _custom:
    _ct = _custom.get("text") or c.get("text", "")
    _cbg = _custom.get("background") or c.get("bg", "")
    _cpri = _custom.get("primary") or c.get("primary", "")
    _cbtn = _custom.get("button") or _cpri
    _csec = _custom.get("secondary")
    _cbor = _custom.get("border")
    _cmut = c.get("muted", "")
    for _name, _a, _b, _min in [
        ("C9 custom text/bg", _ct, _cbg, 4.5),
        ("C9 custom white/primary", "#FFFFFF", _cpri, 4.5),
        ("C9 custom white/button", "#FFFFFF", _cbtn, 4.5),
        ("C9 custom muted/bg", _cmut, _cbg, 4.5),
    ]:
        _ratio = contrast(_a, _b) if _a and _b else 0
        ok(_name, _ratio >= _min, f"{_ratio:.2f}:1 (need >={_min}:1)")
    if _cbor and _cbg:
        _ratio = contrast(_cbor, _cbg)
        ok("C9 custom border/bg visible", _ratio >= 1.3, f"{_ratio:.2f}:1 (need >=1.3:1)")
    else:
        ok("C9 custom border/bg visible", True, "no custom border — using palette")
    if _csec:
        _ratio = contrast("#FFFFFF", _csec)
        ok("C9 custom white/secondary", _ratio >= 4.5, f"{_ratio:.2f}:1 (need >=4.5:1)")
    else:
        ok("C9 custom white/secondary", True, "no custom secondary — using palette")
else:
    for _name in ["C9 custom text/bg", "C9 custom white/primary", "C9 custom white/button",
                  "C9 custom muted/bg", "C9 custom border/bg visible", "C9 custom white/secondary"]:
        ok(_name, True, "no custom colors — using palette")

# C10: shadow switch + shadow style — lock mode must be on/off, style must
# be soft/lifted/tinted/hard, and generated tokens next to the lock must
# agree: off => all shadows "none"; on => token matches the chosen style
# (soft: light, alpha <= 0.12; lifted: stronger, blur/alpha up; tinted:
# rgba color = palette primary; hard: offset, no blur, solid color).
# Exception: style mono + soft has no base shadow, so all-none is correct.
_shadow_mode = cfg.get("shadow", {}).get("mode", "on")
_shadow_style = cfg.get("shadow", {}).get("style", "soft")
ok("C10 shadow mode on/off + style soft/lifted/tinted/hard",
   _shadow_mode in ("on", "off") and _shadow_style in ("soft", "lifted", "tinted", "hard"),
   f"mode={_shadow_mode} style={_shadow_style}")
if _tok_dir is not None:
    _css = _tok_dir / "web" / "tokens.css"
    _css_text = _css.read_text(errors="ignore") if _css.exists() else ""
    _shadow_vals = [v.strip() for v in re.findall(r"--uniskin-shadow-\w+:\s*([^;]+);", _css_text)]
    _rgba = re.compile(r"rgba\((\d+),(\d+),(\d+),([\d.]+)\)")
    _prim = str(tok.get("colors", {}).get("primary", "")).lstrip("#")
    _prim_rgb = tuple(int(_prim[i:i + 2], 16) for i in (0, 2, 4)) if len(_prim) == 6 else None

    def _shadow_matches_style(vals, style_name):
        if style_name == "soft":
            reals = [v for v in vals if v != "none"]
            return bool(reals) and all(float(m.group(4)) <= 0.12 for v in reals for m in [_rgba.search(v)] if m)
        if style_name == "lifted":
            for v in vals:
                m = _rgba.search(v)
                if m and (int(v.split()[2].replace("px", "")) >= 8 or float(m.group(4)) >= 0.10):
                    return True
            return False
        if style_name == "tinted":
            return bool(_prim_rgb) and any(
                (m := _rgba.search(v)) and (int(m.group(1)), int(m.group(2)), int(m.group(3))) == _prim_rgb
                for v in vals)
        if style_name == "hard":
            return any(re.match(r"^\d+px \d+px 0 #", v) for v in vals)
        return False

    if _shadow_mode == "off":
        ok("C10 generated shadows are none (mode=off)", bool(_shadow_vals) and all(v == "none" for v in _shadow_vals), f"values={_shadow_vals}")
    elif cfg.get("style") == "mono" and _shadow_style == "soft":
        ok("C10 generated shadows match style (mono+soft: no shadow)", bool(_shadow_vals) and all(v == "none" for v in _shadow_vals), f"values={_shadow_vals}")
    else:
        ok(f"C10 generated shadows match style ({_shadow_style})", bool(_shadow_vals) and _shadow_matches_style(_shadow_vals, _shadow_style), f"style={_shadow_style} values={_shadow_vals}")

# C11: border style + width — lock must name a valid style/width, and
# generated tokens next to the lock must agree: web tokens.css carries
# --uniskin-border-style / --uniskin-border-width and one
# --uniskin-border-<side> per side (side value = "Npx solid
# <border-color>" exactly when the style covers that side, "none"
# otherwise); the Flutter file carries the same UniSkinBorder.style.
_border = cfg.get("border", {})
_bstyle = _border.get("style", "full")
_bwidth = _border.get("width", 1)
ok("C11 border style full/top/bottom/left/right/none + width 1/2/3",
   _bstyle in ("full", "top", "bottom", "left", "right", "none") and _bwidth in (1, 2, 3),
   f"style={_bstyle} width={_bwidth}")
if _tok_dir is not None:
    _css2 = _tok_dir / "web" / "tokens.css"
    _css2_text = _css2.read_text(errors="ignore") if _css2.exists() else ""
    _bstyle_css = re.search(r"--uniskin-border-style:\s*([^;]+);", _css2_text)
    _bwidth_css = re.search(r"--uniskin-border-width:\s*([^;]+);", _css2_text)
    _bcolor = str(c.get("border", ""))
    _sides_ok = True
    for _side in ("top", "bottom", "left", "right"):
        _m = re.search(rf"--uniskin-border-{_side}:\s*([^;]+);", _css2_text)
        _want = f"{_bwidth}px solid {_bcolor}" if _bstyle in ("full", _side) and _bcolor else "none"
        if not _m or _m.group(1).strip().lower() != _want.lower():
            _sides_ok = False
    _dart = _tok_dir / "flutter" / "uniskin_theme.dart"
    _dart_text = _dart.read_text(errors="ignore") if _dart.exists() else ""
    ok("C11 generated border tokens match lock",
       bool(_bstyle_css) and _bstyle_css.group(1).strip() == _bstyle
       and bool(_bwidth_css) and _bwidth_css.group(1).strip() == f"{_bwidth}px"
       and _sides_ok and f"static const style = '{_bstyle}';" in _dart_text,
       f"css style={_bstyle_css.group(1).strip() if _bstyle_css else '?'} width={_bwidth_css.group(1).strip() if _bwidth_css else '?'} sides_ok={_sides_ok}")

# C12: mascot switch + position — lock["mascot"] must have enabled as
# bool and position in auto/top-right/bottom-right/center/bottom-left.
# Missing block = default OFF (mascot off), still PASS. Mascot always
# sits at the bottom layer (z-index lowest) — content stays readable;
# see references/background-mascot.md.
_mascot = cfg.get("mascot", {})
_mascot_enabled = _mascot.get("enabled", False)
_mascot_position = _mascot.get("position", "auto")
ok("C12 mascot enabled bool + position auto/top-right/bottom-right/center/bottom-left",
   isinstance(_mascot_enabled, bool) and _mascot_position in ("auto", "top-right", "bottom-right", "center", "bottom-left"),
   f"enabled={_mascot_enabled} position={_mascot_position}")

# C13: border per component — lock["border"]["components"] (optional,
# back-compat: missing block = default table in color-system.md §11b)
# must only name known components with valid style/width; generated web
# tokens next to the lock must agree per component (style/width + 4 sides).
# LUẬT MẶC ĐỊNH ĐẦY ĐỦ (user chốt 01/12/2026 ~17:22): the effective table
# always covers all 7 types — lock values where present, defaults
# otherwise — so the token check below iterates all 7, never a subset.
_COMP_NAMES = ("card", "input", "buttonPrimary", "buttonSecondary",
               "listRow", "divider", "chip")
_COMP_SLUG = {"card": "card", "input": "input",
              "buttonPrimary": "button-primary",
              "buttonSecondary": "button-secondary",
              "listRow": "list-row", "divider": "divider", "chip": "chip"}
_COMP_DEFAULTS = {"card": ("full", 1), "input": ("full", 1),
                  "buttonPrimary": ("none", 1),
                  "buttonSecondary": ("full", 1),
                  "listRow": ("bottom", 1), "divider": ("bottom", 1),
                  "chip": ("full", 1)}
_comps = _border.get("components", {}) or {}
_comp_bad = []
for _k, _v in _comps.items():
    if (_k not in _COMP_NAMES or not isinstance(_v, dict)
            or _v.get("style", "full") not in ("full", "top", "bottom", "left", "right", "none")
            or _v.get("width", 1) not in (1, 2, 3)):
        _comp_bad.append(_k)
ok("C13 border components valid (card/input/buttonPrimary/buttonSecondary/listRow/divider/chip)",
   not _comp_bad, "; ".join(_comp_bad) or "all valid / defaults")
if _tok_dir is not None:
    _css3 = _tok_dir / "web" / "tokens.css"
    _css3_text = _css3.read_text(errors="ignore") if _css3.exists() else ""
    _bcolor3 = str(c.get("border", ""))
    _comps_ok = True
    for _name in _COMP_NAMES:
        _spec = _comps.get(_name, {}) or {}
        _st = _spec.get("style", _COMP_DEFAULTS[_name][0])
        _wd = _spec.get("width", _COMP_DEFAULTS[_name][1])
        _slug = _COMP_SLUG[_name]
        _ms = re.search(rf"--uniskin-border-{_slug}-style:\s*([^;]+);", _css3_text)
        _mw = re.search(rf"--uniskin-border-{_slug}-width:\s*([^;]+);", _css3_text)
        if (not _ms or _ms.group(1).strip() != _st
                or not _mw or _mw.group(1).strip() != f"{_wd}px"):
            _comps_ok = False
            continue
        for _side in ("top", "bottom", "left", "right"):
            _m = re.search(rf"--uniskin-border-{_slug}-{_side}:\s*([^;]+);", _css3_text)
            _want = f"{_wd}px solid {_bcolor3}" if _st in ("full", _side) and _bcolor3 else "none"
            if not _m or _m.group(1).strip().lower() != _want.lower():
                _comps_ok = False
    ok("C13 generated border tokens match lock per component",
       _comps_ok, "web tokens.css per-component style/width/sides — effective table covers all 7 types (lock values or defaults)")

# C14: screen variants, OPT-IN per screen (references/variants.md).
# lock["variants"] only lists screens the user explicitly picked; a
# missing screen = default variant 1, never an error. Keys must be
# known screens, values ints in 1..max (login 1-11, dashboard 1-3,
# chat 1-3, every other screen 1-3). Mascot variants (login 6,
# dashboard 3) require mascot.enabled == True.
_VARIANT_MAX = {
    "login": 11, "dashboard": 3, "chat": 3, "settings": 3,
    "register": 3, "forgot-password": 3, "detail": 3,
    "onboarding": 3, "form": 3, "search": 3, "paywall": 3,
    "permission": 3, "bottom-sheet": 3, "checkout": 3,
    "edit-profile": 3, "toast": 3, "skeleton": 3, "drawer": 3,
}
_variants = cfg.get("variants", {}) or {}
_var_bad = []
for _k, _v in _variants.items():
    if _k == "note":
        continue
    if (_k not in _VARIANT_MAX or not isinstance(_v, int)
            or isinstance(_v, bool) or not (1 <= _v <= _VARIANT_MAX[_k])):
        _var_bad.append(f"{_k}={_v}")
ok("C14 variants opt-in: known screens, number in range (login 1-11, dashboard 1-3, chat 1-3, others 1-3)",
   not _var_bad, "; ".join(_var_bad) or f"{len(_variants) - (1 if 'note' in _variants else 0)} screen(s) picked, rest default to variant 1")
_mascot_on = cfg.get("mascot", {}).get("enabled", False) is True
_mascot_var_bad = [k for k in ("login", "dashboard")
                   if (k == "login" and _variants.get("login") == 6)
                   or (k == "dashboard" and _variants.get("dashboard") == 3)]
ok("C14 mascot variant needs mascot on (login 6 / dashboard 3)",
   _mascot_on or not _mascot_var_bad,
   f"mascot_enabled={_mascot_on} mascot_variants={_mascot_var_bad or 'none'}")

# C15: components picked to use later (user chốt 01/12/2026 ~00:54 +
# mở rộng 27 thành phần 01/12/2026 ~00:58). lock["components"]
# (optional — old locks without it, or without the new keys, fall back
# to the defaults) must only name known keys with values in the allowed
# sets; one check per key (31) + one check for unknown keys + one check
# that generated tokens next to the lock agree (web
# --uniskin-component-<kind>, Flutter UniSkinComponents, and
# tokens.nav.type / tokens.fab.type when present in the lock).
# accordion/collapsible/rating/comment take the style NUMBER "1"/"2"/"3"
# (references/accordion-comment.md §6 only numbers the styles, it gives
# them no slug names) — values are strings, like every other component.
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
_picked_raw = cfg.get("components", {}) or {}
_unknown_comp = [k for k in _picked_raw if k != "note" and k not in _COMP_CHOICES]
ok("C15 components: only known keys (31: dropdown/nav/toast/fab + 27 new)",
   not _unknown_comp, "; ".join(_unknown_comp) or "all known")
for _k, (_d, _opts) in _COMP_CHOICES.items():
    _v = _picked_raw.get(_k, _d)
    ok(f"C15 components.{_k} in {'/'.join(_opts)}",
       _k not in _picked_raw or _v in _opts,
       f"{_k}={_v}" + (" (default — not locked)" if _k not in _picked_raw else ""))
_picked = {k: _picked_raw.get(k, d) for k, (d, _o) in _COMP_CHOICES.items()}
if _tok_dir is not None:
    _css4 = _tok_dir / "web" / "tokens.css"
    _css4_text = _css4.read_text(errors="ignore") if _css4.exists() else ""
    _dart4 = _tok_dir / "flutter" / "uniskin_theme.dart"
    _dart4_text = _dart4.read_text(errors="ignore") if _dart4.exists() else ""
    _comp_ok = True
    for _k, _v in _picked.items():
        _m = re.search(rf"--uniskin-component-{_k}:\s*([^;]+);", _css4_text)
        if not _m or _m.group(1).strip() != _v:
            _comp_ok = False
        if f"static const {_k} = '{_v}';" not in _dart4_text:
            _comp_ok = False
    # nav.type / fab.type in the GENERATED Flutter file must agree with
    # the picked kinds (generate_tokens.py syncs them; the lock's own
    # tokens block may be stale on old locks — the generated file wins).
    _nav_block = re.search(r"class UniSkinNav \{(.*?)\}", _dart4_text, re.S)
    _fab_block = re.search(r"class UniSkinFab \{(.*?)\}", _dart4_text, re.S)
    _nav_type_gen = (re.search(r"type = '([^']+)'", _nav_block.group(1)).group(1)
                     if _nav_block and re.search(r"type = '([^']+)'", _nav_block.group(1)) else None)
    _fab_type_gen = (re.search(r"type = '([^']+)'", _fab_block.group(1)).group(1)
                     if _fab_block and re.search(r"type = '([^']+)'", _fab_block.group(1)) else None)
    if _nav_type_gen is not None and _nav_type_gen != _picked["nav"]:
        _comp_ok = False
    if _fab_type_gen is not None and _fab_type_gen != _picked["fab"]:
        _comp_ok = False
    ok("C15 generated component tokens match lock (web + Flutter + nav/fab type)",
       _comp_ok, f"picked={_picked} nav.type={_nav_type_gen} fab.type={_fab_type_gen}")

# C7: typography + icon
typo = tok.get("typography", {})
icon = tok.get("icon", {})
ok("C7 typography scale", all(k in typo for k in ("display", "title", "subtitle", "body", "button", "caption")), str(typo))
ok("C7 icon set==lucide", icon.get("set") == "lucide", f"set={icon.get('set')}")

# S1-S10: anti-slop — skill must carry the rules that stop generic AI-looking UI
# (from references/competitor-skills-research.md; Impeccable/Hallmark-style detector, code-enforced)
_skill = (ROOT / "SKILL.md").read_text(errors="ignore")
_color = (ROOT / "references/color-system.md").read_text(errors="ignore")
_research = ROOT / "references/competitor-skills-research.md"
_fonts = ROOT / "references/fonts-by-language.md"
ok("S1 visual thesis step", "Visual Thesis" in _skill, "SKILL.md must require a 1-line visual thesis before any screen")
ok("S2 anti-slop ban list", "competitor-skills-research.md" in _skill and _research.exists(), "ban list must exist and be referenced")
ok("S3 accent placement rule", "Accent xuất hiện ở đâu" in _color or "accent placement" in _color.lower(), "color-system.md must say where accent may appear")
ok("S4 one focal point rule", "1 điểm nhấn duy nhất" in _skill, "1 focal point per screen")
ok("S5 no purple-blue gradient in skill", "linear-gradient" not in _skill.lower() and "#8b5cf6" not in _skill.lower(), "skill must not prescribe gradients")
# scan templates for banned AI tells in prose
_banned = ["glassmorphism", "gradient tím", "3 card đều"]
_templates = "".join(p.read_text(errors="ignore") for p in (ROOT / "templates").rglob("*.md"))
ok("S6 templates avoid banned tells", not any(b in _templates for b in _banned), "templates must not prescribe banned patterns")
ok("S7 real content rule", "số liệu bịa" in _research.read_text(errors="ignore") if _research.exists() else False, "research must ban invented stats")
ok("S8 screenshot QC in checklist", "375px" in _skill, "checklist must require 375px check")
ok("S9 font pairs per language+app type", _fonts.exists() and all(
    name in _fonts.read_text(errors="ignore")
    for name in ("Be Vietnam Pro", "Noto Sans SC", "Inter", "Baloo 2", "IBM Plex Sans")),
    "fonts-by-language.md must list a real display+body pair per language and app type")
ok("S10 audit/study verbs tracked", _research.exists() and all(
    w in _research.read_text(errors="ignore").lower() for w in ("audit", "study")),
    "research must track audit/study as next verbs")

print(f"UniSkin check — style={cfg.get('style')} — {len(passes)} passed, {len(fails)} failed")
for line in passes:
    print("  PASS", line)
for line in fails:
    print("  FAIL", line)
sys.exit(1 if fails else 0)
