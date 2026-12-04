#!/usr/bin/env python3
"""UniSkin setup — `UniSkin setup` without hand-writing JSON.

Creates <project>/uniskin.config.json from a chosen style + palette:
  python3 scripts/setup.py --style clean --palette Ocean --root <project>
  python3 scripts/setup.py --style warm --palette Honey --bg color --root <project>
  (Windows: use `python` instead of `python3`. Python >= 3.8, stdlib only.)

Rules (from SKILL.md + references/color-system.md):
  - style wins layout / radius / motion / font; palette wins colors.
  - background switch OFF by default (bg=white, plain white background);
    --bg color uses the palette bg, only when the user asks for it.
  - shadow switch ON by default (shadow=on, use the locked style's
    shadows); --shadow off makes the whole app flat, no shadows on
    cards/buttons/inputs.
  - border style full (4 sides) by default; --border-style top/bottom/
    left/right/none draws the border on one side only (left = accent
    bar); --border-width 1 (thin) / 2 (medium) / 3 (thick).
  - border per component (user chốt 01/12/2026 ~00:47): each component
    has its own border — card full 1, input full 1 (focus: 2px primary),
    buttonPrimary none (primary bg + shadow), buttonSecondary full 1,
    listRow bottom 1, divider bottom 1, chip full 1. Override with a
    repeatable --border-component NAME=STYLE[:WIDTH] (e.g. card=left:3);
    components not listed fall back to this table.
  - mascot OFF by default (--mascot off); --mascot on lets the agent
    create a per-app/per-screen background image + mascot asset and
    pick its position per screen; --mascot-position auto (default,
    agent picks per screen) or top-right/bottom-right/center/
    bottom-left.
  - variants (user chốt 01/12/2026 ~00:52, OPT-IN TỪNG MÀN): KHÔNG bắt
    chọn biến thể cho mọi màn — lock chỉ ghi màn nào user đã chọn rõ,
    màn nào thiếu key thì agent tự dùng biến thể 1 mặc định, không hỏi
    lại. Mỗi màn có các bố cục đánh số — login 1-11 (1 centered form,
    2 big logo + form below, 3 split image + form, 4 phone/OTP,
    5 social-first, 6 mascot — mascot only, 7 illustration split,
    8 wave, 9 minimal mono, 10 segmented card, 11 editorial image),
    dashboard 1-3 (1 stats,
    2 list, 3 mascot — mascot only), chat 1-3 (1 bubbles, 2 conversation
    list, 3 split tablet), mọi màn khác 1-3 (thư viện 62 biến thể, xem
    references/variants.md). Chọn bằng cờ lặp lại
    --variant SCREEN=N (e.g. --variant login=3); không truyền cờ nào
    thì lock không có key variants nào. Xem references/variants.md.
  - components (user chốt 01/12/2026 ~00:54, chọn sẵn để dùng sau):
    dropdown sheet (mặc định) / menu / search; nav bottom-tab
    (mặc định) / pill / rail / top / fab-notch / segmented / side-nav;
    toast bottom (mặc định) / top / left / right; fab single (mặc định)
    / speed-dial / extended / draggable. Cờ --dropdown / --nav /
    --toast / --fab; thiếu cờ nào thì dùng mặc định. Lock ghi block
    "components" + đồng bộ tokens.nav.type / tokens.fab.type.
    Xem references/navigation-bar.md, references/form-controls.md,
    references/toast.md, references/fab.md.
  - components mở rộng (Tuấn chốt 01/12/2026 ~00:58, 27 thành phần):
    breadcrumb compact (mặc định) / full / dropdown; pagination
    numbers / prev-next (mặc định) / infinite; stepper dots (mặc định)
    / numbered / bar; back-button icon / icon-label (mặc định) / text;
    table clean (mặc định) / zebra / card; progress bar (mặc định) /
    ring / text; chart bar (mặc định) / line / spark; image rounded
    (mặc định) / full-bleed / thumb; video-player minimal (mặc định) /
    full / vertical; date-picker month (mặc định) / wheel / typed;
    time-picker wheel (mặc định) / clock / typed; calendar month
    (mặc định) / multi / events; slider single (mặc định) / range /
    withInput; file-upload dragdrop / button (mặc định) / camera;
    autocomplete below (mặc định) / rich / fullscreen; map static
    (mặc định) / interactive / withList; ghost-button bordered
    (mặc định) / text-only / tinted; danger-button solid (mặc định) /
    outlined / text-only-2step; button-loading spinner-label (mặc định)
    / spinner-verb / collapse-circle; tooltip short-dark (mặc định) /
    titled / with-shortcut; popover action-menu (mặc định) /
    titled-card / filter-panel; spinner ring (mặc định) / ring-label /
    dots; notification list (mặc định) / grouped-day / unread-only;
    accordion / collapsible / rating / comment: style 1 (mặc định) /
    2 / 3 (file luật chỉ đánh số style, không có tên slug — xem
    references/accordion-comment.md §6). Cờ --breadcrumb ... --comment;
    thiếu cờ nào thì dùng mặc định. Lock cũ thiếu key mới vẫn dùng
    được — rơi về mặc định (check C15).
  - every palette in tokens/skins.json is pre-verified (WCAG >= 4.5:1);
    setup re-measures contrast and refuses to write a failing lock.
  - never overwrites an existing locked lock unless --force is given.
After setup, run:
  python3 scripts/generate_tokens.py --root <project>
  python3 scripts/check.py --root <project>
"""
import argparse
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKINS_PATH = ROOT / "tokens" / "skins.json"
SAMPLE_LOCK_PATH = ROOT / "tokens" / "uniskin.config.json"

DEFAULTS = {
    "error": "#DC2626",
    "success": "#15803D",
    "warning": "#B45309",
    "onPrimary": "#FFFFFF",
    "border": "#CBD5E1",
}

# Default border per component (references/color-system.md §11b, user chốt
# 01/12/2026 ~00:47): card full 1, input full 1 (focus: 2px primary),
# buttonPrimary none (primary bg + shadow), buttonSecondary full 1,
# listRow bottom 1, divider bottom 1, chip full 1.
DEFAULT_COMPONENT_BORDERS = {
    "card": ("full", 1),
    "input": ("full", 1),
    "buttonPrimary": ("none", 1),
    "buttonSecondary": ("full", 1),
    "listRow": ("bottom", 1),
    "divider": ("bottom", 1),
    "chip": ("full", 1),
}
BORDER_STYLES = ("full", "top", "bottom", "left", "right", "none")

# Screen variant registry (references/variants.md, user chốt 01/12/2026
# ~00:52, thư viện biến thể mở rộng ~00:53 + 5 biến thể login từ ảnh mẫu
# tham khảo ~01:03: mỗi màn ít nhất 3 biến thể,
# login 11, tổng 62 biến thể cho 18 màn). Screens not listed have
# exactly 1 variant. Mascot variants: login 6, dashboard 3 (require
# mascot enabled — checked by C14 in check.py).
VARIANT_MAX = {
    "login": 11,
    "dashboard": 3,
    "chat": 3,
    "settings": 3,
    "register": 3,
    "forgot-password": 3,
    "detail": 3,
    "onboarding": 3,
    "form": 3,
    "search": 3,
    "paywall": 3,
    "permission": 3,
    "bottom-sheet": 3,
    "checkout": 3,
    "edit-profile": 3,
    "toast": 3,
    "skeleton": 3,
    "drawer": 3,
}


def rel_lum(hexcol):
    h = hexcol.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = f(r), f(g), f(b)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = rel_lum(a), rel_lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def main():
    ap = argparse.ArgumentParser(description="UniSkin setup — create uniskin.config.json")
    ap.add_argument("--style", default="clean", help="style id (default: clean)")
    ap.add_argument("--palette", default="Ocean", help="palette name or id (default: Ocean)")
    ap.add_argument("--bg", default="white", choices=["white", "color"],
                    help="background switch: white (default, plain white) or color (palette bg)")
    ap.add_argument("--shadow", default="on", choices=["on", "off"],
                    help="shadow switch: on (default, style's shadows) or off (flat, no shadows)")
    ap.add_argument("--shadow-style", default="soft", choices=["soft", "lifted", "tinted", "hard"],
                    help="shadow style: soft (default, light), lifted (cards float), tinted (primary-tinted), hard (offset, no blur — brutalist)")
    ap.add_argument("--border-style", default="full", choices=["full", "top", "bottom", "left", "right", "none"],
                    help="border style: full (default, all 4 sides), top/bottom/left/right (one side only; left = accent bar), none (no border, separate with spacing/shadow)")
    ap.add_argument("--border-width", default=1, type=int, choices=[1, 2, 3],
                    help="border width in px: 1 thin (default), 2 medium, 3 thick")
    ap.add_argument("--border-component", default=[], action="append", metavar="NAME=STYLE[:WIDTH]",
                    help="per-component border override, repeatable: NAME is card/input/buttonPrimary/buttonSecondary/listRow/divider/chip, STYLE is full/top/bottom/left/right/none, WIDTH is 1/2/3 (e.g. --border-component card=left:3). Components not listed use the default table (card full 1, input full 1, buttonPrimary none, buttonSecondary full 1, listRow bottom 1, divider bottom 1, chip full 1)")
    ap.add_argument("--mascot", default="off", choices=["on", "off"],
                    help="mascot switch: off (default, no mascot/background) or on (agent creates a per-app/per-screen background + mascot asset)")
    ap.add_argument("--mascot-position", default="auto", choices=["auto", "top-right", "bottom-right", "center", "bottom-left"],
                    help="mascot position: auto (default, agent picks per screen) or top-right/bottom-right/center/bottom-left")
    ap.add_argument("--variant", default=[], action="append", metavar="SCREEN=N",
                    help="opt-in: lock a variant for ONE screen, repeatable (e.g. --variant login=3). Screens not listed are NOT written to the lock and default to variant 1 at build time — no need to pick a variant for every screen. login 1-11, dashboard 1-3, chat 1-3, every other screen 1-3; mascot variants login 6 / dashboard 3 need --mascot on. See references/variants.md")
    ap.add_argument("--dropdown", default="sheet", choices=["sheet", "menu", "search"],
                    help="dropdown style to pick later: sheet (default, bottom-sheet, long lists) / menu (popover, short lists) / search (very long lists). See references/form-controls.md")
    ap.add_argument("--nav", default="bottom-tab", choices=["bottom-tab", "pill", "rail", "top", "fab-notch", "segmented", "side-nav"],
                    help="navigation bar style to pick later: bottom-tab (default, mobile) / pill (floating pill) / rail (tablet) / top (top app bar) / fab-notch (bottom tab with FAB notch) / segmented (segmented control) / side-nav (desktop side nav). See references/navigation-bar.md")
    ap.add_argument("--toast", default="bottom", choices=["bottom", "top", "left", "right"],
                    help="toast direction to pick later: bottom (default, mobile) / top (system warnings) / left / right (tablet/web). See references/toast.md")
    ap.add_argument("--fab", default="single", choices=["single", "speed-dial", "extended", "draggable"],
                    help="FAB style to pick later: single (default, one action) / speed-dial (3 mini buttons) / extended (long button with label) / draggable (drag to snap to an edge). See references/fab.md")
    # 27 thành phần mới (Tuấn chốt 01/12/2026 ~00:58): mỗi cờ chọn 1 trong
    # 3 style, thiếu cờ thì dùng mặc định; giá trị sai bị argparse từ chối.
    # accordion/collapsible/rating/comment dùng số style 1/2/3 vì file luật
    # references/accordion-comment.md §6 chỉ đánh số style, không đặt tên slug.
    ap.add_argument("--breadcrumb", default="compact", choices=["compact", "full", "dropdown"],
                    help="breadcrumb style: compact (default, only nearest parent + current) / full (whole tree) / dropdown (current + menu). See references/pagination-breadcrumb.md")
    ap.add_argument("--pagination", default="prev-next", choices=["numbers", "prev-next", "infinite"],
                    help="pagination style: numbers (page numbers) / prev-next (default, Prev + 'Page N/M' + Next) / infinite (infinite scroll + Load more). See references/pagination-breadcrumb.md")
    ap.add_argument("--stepper", default="dots", choices=["dots", "numbered", "bar"],
                    help="stepper style: dots (default) / numbered (numbered circles + labels) / bar (progress bar + 'Step N/M'). See references/pagination-breadcrumb.md")
    ap.add_argument("--back-button", default="icon-label", choices=["icon", "icon-label", "text"],
                    help="back button style: icon (icon only) / icon-label (default, icon + 'Quay lại') / text (text + previous screen name). See references/pagination-breadcrumb.md")
    ap.add_argument("--table", default="clean", choices=["clean", "zebra", "card"],
                    help="table style: clean (default, bottom borders only) / zebra (alternating rows) / card (each row a card, mobile). See references/table-data.md")
    ap.add_argument("--progress", default="bar", choices=["bar", "ring", "text"],
                    help="progress style: bar (default, horizontal bar) / ring (circle with % inside) / text ('Done 3/5' + thin bar). See references/table-data.md")
    ap.add_argument("--chart", default="bar", choices=["bar", "line", "spark"],
                    help="mini chart style: bar (default, columns) / line (trend line) / spark (sparkline in a list row). See references/table-data.md")
    ap.add_argument("--image", default="rounded", choices=["rounded", "full-bleed", "thumb"],
                    help="image style: rounded (default, corner radius per style) / full-bleed (edge-to-edge, no radius) / thumb (small 64/96 thumbnail in list). See references/table-data.md")
    ap.add_argument("--video-player", default="minimal", choices=["minimal", "full", "vertical"],
                    help="video player style: minimal (default, play + thin progress) / full (all controls) / vertical (9:16 short video). See references/table-data.md")
    ap.add_argument("--date-picker", default="month", choices=["month", "wheel", "typed"],
                    help="date picker style: month (default, month grid) / wheel (day/month/year wheels) / typed (type dd/MM/yyyy + calendar). See references/date-time-picker.md")
    ap.add_argument("--time-picker", default="wheel", choices=["wheel", "clock", "typed"],
                    help="time picker style: wheel (default, hour/minute wheels) / clock (round clock face) / typed (type HH:mm + AM/PM). See references/date-time-picker.md")
    ap.add_argument("--calendar", default="month", choices=["month", "multi", "events"],
                    help="calendar style: month (default, 1 month + event list) / multi (2-3 months) / events (month grid + event dots by shape). See references/date-time-picker.md")
    ap.add_argument("--slider", default="single", choices=["single", "range", "withInput"],
                    help="slider style: single (default, one thumb) / range (two thumbs, min-max) / withInput (slider + number input). See references/slider-upload.md")
    ap.add_argument("--file-upload", default="button", choices=["dragdrop", "button", "camera"],
                    help="file upload style: dragdrop (drag-drop zone, web) / button (default, 'Choose file' button) / camera (open camera directly, mobile). See references/slider-upload.md")
    ap.add_argument("--autocomplete", default="below", choices=["below", "rich", "fullscreen"],
                    help="autocomplete style: below (default, suggestions under the field) / rich (suggestions + thumbnail/icon) / fullscreen (full-screen search). See references/slider-upload.md")
    ap.add_argument("--map", default="static", choices=["static", "interactive", "withList"],
                    help="map style: static (default, view-only map + one pin) / interactive (pick a point) / withList (map + nearby list, two-way sync). See references/slider-upload.md")
    ap.add_argument("--ghost-button", default="bordered", choices=["bordered", "text-only", "tinted"],
                    help="ghost button style: bordered (default, 1px border) / text-only (text + icon, no border) / tinted (tinted surface bg). See references/buttons-feedback.md")
    ap.add_argument("--danger-button", default="solid", choices=["solid", "outlined", "text-only-2step"],
                    help="danger button style: solid (default, solid error bg) / outlined (error border + text) / text-only-2step (text only, tap twice to confirm). See references/buttons-feedback.md")
    ap.add_argument("--button-loading", default="spinner-label", choices=["spinner-label", "spinner-verb", "collapse-circle"],
                    help="button loading style: spinner-label (default, spinner + same label) / spinner-verb (label changes to 'Saving...') / collapse-circle (button shrinks to a spinner circle). See references/buttons-feedback.md")
    ap.add_argument("--tooltip", default="short-dark", choices=["short-dark", "titled", "with-shortcut"],
                    help="tooltip style: short-dark (default, short text on dark bg) / titled (title + description) / with-shortcut (plus keyboard shortcut chip, web only). See references/tooltip-popover.md")
    ap.add_argument("--popover", default="action-menu", choices=["action-menu", "titled-card", "filter-panel"],
                    help="popover style: action-menu (default, action list) / titled-card (title + close button) / filter-panel (options + Reset/Apply). See references/tooltip-popover.md")
    ap.add_argument("--spinner", default="ring", choices=["ring", "ring-label", "dots"],
                    help="loading spinner style: ring (default, thin spinning ring) / ring-label (ring + status text) / dots (3 dots, chat/typing only). See references/tooltip-popover.md")
    ap.add_argument("--notification", default="list", choices=["list", "grouped-day", "unread-only"],
                    help="notification style: list (default, flat list, newest first) / grouped-day (grouped Today/Yesterday/This week) / unread-only (unread tab by default). See references/tooltip-popover.md")
    ap.add_argument("--accordion", default="1", choices=["1", "2", "3"],
                    help="accordion style number: 1 (default, divider rows) / 2 (card per item) / 3 (only one item open at a time). See references/accordion-comment.md")
    ap.add_argument("--collapsible", default="1", choices=["1", "2", "3"],
                    help="collapsible style number: 1 (default, inline 'See more') / 2 (bordered block) / 3 (step-by-step disclosure). See references/accordion-comment.md")
    ap.add_argument("--rating", default="1", choices=["1", "2", "3"],
                    help="rating style number: 1 (default, large tappable stars) / 2 (stars + description text) / 3 (distribution bars). See references/accordion-comment.md")
    ap.add_argument("--comment", default="1", choices=["1", "2", "3"],
                    help="comment style number: 1 (default, flat single column) / 2 (nested replies) / 3 (top comment pinned first). See references/accordion-comment.md")
    ap.add_argument("--root", default=None, help="project root (default: current directory)")
    ap.add_argument("--force", action="store_true", help="overwrite an existing locked lock")
    args = ap.parse_args()

    data = json.loads(SKINS_PATH.read_text())
    skins = {s["id"]: s for s in data.get("skins", [])}
    palettes = {p["id"]: p for p in data.get("palettes", [])}
    palette_by_name = {p["name"].lower(): p for p in data.get("palettes", [])}

    style_id = args.style.lower()
    if style_id not in skins:
        print(f"Unknown style: {args.style} (choose one of: {', '.join(skins)})")
        return 2
    pal = palettes.get(args.palette.lower()) or palette_by_name.get(args.palette.lower())
    if pal is None:
        print(f"Unknown palette: {args.palette} (choose one of: {', '.join(p['name'] for p in data.get('palettes', []))})")
        return 2
    skin = skins[style_id]
    pcolors = pal["colors"]

    root = pathlib.Path(args.root) if args.root else pathlib.Path.cwd()
    lock_path = root / "uniskin.config.json"
    if lock_path.exists() and not args.force:
        try:
            old = json.loads(lock_path.read_text())
        except (json.JSONDecodeError, OSError):
            old = {}
        if old.get("locked"):
            print(f"Lock already exists and is locked: {lock_path}")
            print("Use --force to overwrite, or `UniSkin change style <new>` to switch style.")
            return 2

    # palette wins colors; style wins layout / radius / motion / font.
    bg = "#FFFFFF" if args.bg == "white" else pcolors["bg"]
    colors = {
        "accent": pcolors["accent"],
        "bg": bg,
        "border": DEFAULTS["border"],
        "error": DEFAULTS["error"],
        "muted": pcolors["muted"],
        "onPrimary": DEFAULTS["onPrimary"],
        "primary": pcolors["primary"],
        "success": DEFAULTS["success"],
        "surface": pcolors["surface"],
        "text": pcolors["text"],
        "warning": DEFAULTS["warning"],
    }
    # contrast gate: refuse to write a lock that fails Global rules.
    checks = [
        ("text/bg", colors["text"], colors["bg"]),
        ("muted/bg", colors["muted"], colors["bg"]),
        ("white/primary", "#FFFFFF", colors["primary"]),
    ]
    bad = [(n, contrast(a, b)) for n, a, b in checks if contrast(a, b) < 4.5]
    if bad:
        print("Contrast check FAILED — refusing to write lock:")
        for n, r in bad:
            print(f"  {n}: {r:.2f}:1 (need >= 4.5:1)")
        return 1

    # Per-component border overrides: --border-component NAME=STYLE[:WIDTH].
    # LUẬT MẶC ĐỊNH ĐẦY ĐỦ (user chốt 01/12/2026 ~17:22): components luôn
    # ghi đủ cả 7 loại ngay khi setup (bảng mặc định dưới), kể cả khi user
    # không truyền cờ --border-component nào; chỉ loại user đổi riêng mới
    # ghi đè, các loại khác giữ nguyên mặc định.
    components = {k: {"style": s, "width": w} for k, (s, w) in DEFAULT_COMPONENT_BORDERS.items()}
    for spec in args.border_component:
        if "=" not in spec:
            print(f"Bad --border-component: {spec!r} (want NAME=STYLE[:WIDTH], e.g. card=left:3)")
            return 2
        _name, _val = spec.split("=", 1)
        _parts = _val.split(":")
        _cstyle = _parts[0]
        _cwidth = int(_parts[1]) if len(_parts) > 1 else DEFAULT_COMPONENT_BORDERS.get(_name, ("full", 1))[1]
        if _name not in DEFAULT_COMPONENT_BORDERS or _cstyle not in BORDER_STYLES or _cwidth not in (1, 2, 3):
            print(f"Bad --border-component: {spec!r} (name must be one of {', '.join(DEFAULT_COMPONENT_BORDERS)}, style one of {', '.join(BORDER_STYLES)}, width 1/2/3)")
            return 2
        components[_name] = {"style": _cstyle, "width": _cwidth}

    sample = json.loads(SAMPLE_LOCK_PATH.read_text())
    sample_tokens = sample.get("tokens", {})

    # Screen variants: --variant SCREEN=N, repeatable. Validate against
    # VARIANT_MAX; mascot variants (login 6, dashboard 3) need mascot on.
    variants = {}
    for spec in args.variant:
        if "=" not in spec:
            print(f"Bad --variant: {spec!r} (want SCREEN=N, e.g. login=3)")
            return 2
        _screen, _num = spec.split("=", 1)
        _screen = _screen.strip()
        try:
            _n = int(_num)
        except ValueError:
            print(f"Bad --variant: {spec!r} (N must be a number)")
            return 2
        if _screen not in VARIANT_MAX or not (1 <= _n <= VARIANT_MAX[_screen]):
            print(f"Bad --variant: {spec!r} (screen must be one of {', '.join(VARIANT_MAX)}, variant 1-{VARIANT_MAX.get(_screen, 1)})")
            return 2
        if (_screen, _n) in (("login", 6), ("dashboard", 3)) and args.mascot != "on":
            print(f"Bad --variant: {spec!r} (mascot variant needs --mascot on)")
            return 2
        variants[_screen] = _n

    # Components to pick later (user chốt 01/12/2026 ~00:54): keep the
    # generated nav/fab token groups in sync with the chosen kinds.
    _nav_tok = dict(sample_tokens.get("nav", {}))
    _nav_tok["type"] = args.nav
    _fab_tok = dict(sample_tokens.get("fab", {}))
    _fab_tok["type"] = args.fab

    # typography: skins only override the keys they define (title/body/
    # caption/font); the sample lock carries the full scale (display,
    # subtitle, button, lineHeight, fontEditorialTitle) — merge, don't
    # replace, or C7 (typography scale) fails on the generated lock.
    _typo = dict(sample_tokens.get("typography", {}))
    _typo.update(skin.get("typography", {}))
    lock = {
        "locked": True,
        "lockedAt": datetime.date.today().isoformat(),
        "note": f"Created by scripts/setup.py — style {style_id} (layout) + palette {pal['name']} (colors). Change via `UniSkin change style <new>` or re-run setup.py with --force.",
        "style": style_id,
        "palette": pal["name"],
        "background": {
            "mode": args.bg,
            "color": bg,
            "note": "Background switch — default OFF (mode=white, plain white #FFFFFF). Only use mode=color (palette bg) when the user asks for it.",
        },
        "shadow": {
            "mode": args.shadow,
            "style": args.shadow_style,
            "note": "Shadow switch — default ON (mode=on, use the locked style's shadows) + style soft (default, light). mode=off makes the whole app flat: no shadows on cards/buttons/inputs; generate_tokens.py emits shadow=none on all 4 platforms. style: soft (light, default) | lifted (cards float, stronger) | tinted (shadow tinted with palette primary) | hard (offset, no blur — brutalist, for Mono).",
        },
        "border": {
            "style": args.border_style,
            "width": args.border_width,
            "components": components,
            "note": "Border style (user chốt 01/12/2026 ~00:41) + border theo loại thành phần (user chốt 01/12/2026 ~00:47). LUẬT MẶC ĐỊNH ĐẦY ĐỦ (user chốt 01/12/2026 ~17:22): mặc định đã chọn đủ cả 7 loại ngay khi setup — lock luôn ghi đủ border.components cho cả 7 loại (card/input/buttonPrimary/buttonSecondary/listRow/divider/chip) kể cả khi user bỏ qua bước Viền, không để trống; chỉ loại user đổi riêng bằng --border-component mới ghi đè, các loại khác giữ nguyên mặc định. style/width ở cấp này là mặc định chung; components ghi đè từng loại — card full 1, input full 1 (focus: 2px primary), buttonPrimary none (nổi bằng màu nền + bóng), buttonSecondary full 1, listRow bottom 1, divider bottom 1, chip full 1. Màu viền lấy từ tokens.colors.border; generate_tokens.py sinh token border theo kiểu trên cả 4 nền tảng. Xem references/color-system.md §11 và §11b.",
        },
        "mascot": {
            "enabled": args.mascot == "on",
            "position": args.mascot_position,
            "note": "Mascot/nền nhân vật — mặc định TẮT (enabled=false), chỉ bật khi user yêu cầu rõ. Khi bật, agent TỰ TẠO ảnh background nền + link/asset mascot KHÁC NHAU cho phù hợp từng loại app và từng màn (không dùng một mascot cố định cho mọi app), và TỰ CHỌN VỊ TRÍ đặt cho hợp lý theo từng màn — không phải lúc nào cũng ở cuối màn. position: auto (mặc định — agent tự chọn theo màn) | top-right | bottom-right | center | bottom-left. Xem references/background-mascot.md.",
        },
        "variants": dict(variants, note="Biến thể màn đã chọn — OPT-IN TỪNG MÀN (user chốt 01/12/2026 ~00:52): lock CHỈ ghi màn nào user đã chọn rõ; màn nào thiếu key thì agent tự dùng biến thể 1 mặc định, không hỏi lại. Thư viện biến thể đầy đủ (62 biến thể, 18 màn) xem references/variants.md — login 1-11, dashboard/chat/settings/register/forgot-password/detail/onboarding/form/search/paywall/permission/bottom-sheet/checkout/edit-profile/toast/skeleton/drawer mỗi màn 1-3. `UniSkin login variant 3` chỉ đổi variant cho login, không chạm màn khác; `UniSkin variant clear <màn>` bỏ chọn biến thể của 1 màn về mặc định. Check C14 kiểm số hợp lệ + biến thể Mascot đòi mascot bật."),
        "components": {
            "dropdown": args.dropdown,
            "nav": args.nav,
            "toast": args.toast,
            "fab": args.fab,
            "breadcrumb": args.breadcrumb,
            "pagination": args.pagination,
            "stepper": args.stepper,
            "backButton": args.back_button,
            "table": args.table,
            "progress": args.progress,
            "chart": args.chart,
            "image": args.image,
            "videoPlayer": args.video_player,
            "datePicker": args.date_picker,
            "timePicker": args.time_picker,
            "calendar": args.calendar,
            "slider": args.slider,
            "fileUpload": args.file_upload,
            "autocomplete": args.autocomplete,
            "map": args.map,
            "ghostButton": args.ghost_button,
            "dangerButton": args.danger_button,
            "buttonLoading": args.button_loading,
            "tooltip": args.tooltip,
            "popover": args.popover,
            "spinner": args.spinner,
            "notification": args.notification,
            "accordion": args.accordion,
            "collapsible": args.collapsible,
            "rating": args.rating,
            "comment": args.comment,
            "note": "Thành phần đã chọn sẵn để dùng sau (user chốt 01/12/2026 ~00:54, mở rộng 27 thành phần 01/12/2026 ~00:58): dropdown sheet (mặc định) | menu | search; nav bottom-tab (mặc định) | pill | rail | top | fab-notch | segmented | side-nav; toast bottom (mặc định) | top | left | right; fab single (mặc định) | speed-dial | extended | draggable. Điều hướng: breadcrumb compact (mặc định) | full | dropdown; pagination numbers | prev-next (mặc định) | infinite; stepper dots (mặc định) | numbered | bar; backButton icon | icon-label (mặc định) | text. Dữ liệu: table clean (mặc định) | zebra | card; progress bar (mặc định) | ring | text; chart bar (mặc định) | line | spark; image rounded (mặc định) | full-bleed | thumb; videoPlayer minimal (mặc định) | full | vertical. Ngày/giờ: datePicker month (mặc định) | wheel | typed; timePicker wheel (mặc định) | clock | typed; calendar month (mặc định) | multi | events. Form: slider single (mặc định) | range | withInput; fileUpload dragdrop | button (mặc định) | camera; autocomplete below (mặc định) | rich | fullscreen; map static (mặc định) | interactive | withList. Nút: ghostButton bordered (mặc định) | text-only | tinted; dangerButton solid (mặc định) | outlined | text-only-2step; buttonLoading spinner-label (mặc định) | spinner-verb | collapse-circle. Phản hồi: tooltip short-dark (mặc định) | titled | with-shortcut; popover action-menu (mặc định) | titled-card | filter-panel; spinner ring (mặc định) | ring-label | dots; notification list (mặc định) | grouped-day | unread-only. Nội dung (số style 1/2/3, xem references/accordion-comment.md §6): accordion 1 (mặc định, dòng chia viền dưới) | 2 (card gập) | 3 (chỉ 1 mục mở); collapsible 1 (mặc định, xem thêm trong dòng) | 2 (khối gập có viền) | 3 (gập từng bước); rating 1 (mặc định, sao lớn chạm chọn) | 2 (sao + chữ mô tả) | 3 (thanh phân bổ điểm); comment 1 (mặc định, một cột phẳng) | 2 (lồng cấp trả lời) | 3 (nổi bật bình luận hay nhất). Lock cũ thiếu key mới vẫn dùng được — rơi về mặc định. Mở rộng: radio/checkbox/multi-select theo references/form-controls.md (agent tự chọn theo ngữ cảnh khi chưa lock). Xem references/setup-wizard.md mục Thành phần; check C15 kiểm giá trị hợp lệ + token sinh ra khớp.",
        },
        "custom": {
            "text": colors["text"],
            "background": colors["bg"],
            "border": colors["border"],
            "button": colors["primary"],
            "primary": colors["primary"],
            "secondary": colors["muted"],
            "note": "Custom colors of the user — override layer on top of the locked palette/style (see references/custom-colors.md). Delete this block if the user has not customized anything; check C9 skips it.",
        },
        "tokens": {
            "colors": colors,
            "icon": sample_tokens.get("icon", {"set": "lucide", "sizeLarge": 24, "sizeNormal": 20, "stroke": 2}),
            "motion": skin.get("motion", sample_tokens.get("motion", {"durationMs": 200, "easing": "system"})),
            "radius": skin.get("radius", sample_tokens.get("radius", {"button": 12, "card": 12, "pill": 999})),
            "spacing": sample_tokens.get("spacing", {"base": 4, "gap": 12, "section": 24}),
            "typography": _typo,
            "fab": _fab_tok,
            "nav": _nav_tok,
            # Base shadow = the style's own SOFT values (light by default,
            # 01/12/2026); generate_tokens.py applies lock["shadow"]["style"]
            # (soft/lifted/tinted/hard) on top of this base when emitting.
            "shadow": skin.get("shadow", sample_tokens.get("shadow", {"light": "0 1px 2px rgba(15,23,42,0.06)", "medium": "0 2px 8px rgba(15,23,42,0.08)"})),
        },
    }
    root.mkdir(parents=True, exist_ok=True)
    lock_path.write_text(json.dumps(lock, indent=2, sort_keys=True, ensure_ascii=False) + "\n")
    print(f"UniSkin setup — wrote {lock_path}")
    _comp_str = ", ".join(f"{k}={v['style']}:{v['width']}" for k, v in components.items())
    _var_str = ", ".join(f"{k}={v}" for k, v in variants.items()) or "none (all screens default to variant 1)"
    print(f"  style={style_id} palette={pal['name']} bg={args.bg} shadow={args.shadow} shadow-style={args.shadow_style} border={args.border_style} border-width={args.border_width}px border-components=[{_comp_str}] mascot={args.mascot} mascot-position={args.mascot_position} variants=[{_var_str}] components=[dropdown={args.dropdown} nav={args.nav} toast={args.toast} fab={args.fab} breadcrumb={args.breadcrumb} pagination={args.pagination} stepper={args.stepper} backButton={args.back_button} table={args.table} progress={args.progress} chart={args.chart} image={args.image} videoPlayer={args.video_player} datePicker={args.date_picker} timePicker={args.time_picker} calendar={args.calendar} slider={args.slider} fileUpload={args.file_upload} autocomplete={args.autocomplete} map={args.map} ghostButton={args.ghost_button} dangerButton={args.danger_button} buttonLoading={args.button_loading} tooltip={args.tooltip} popover={args.popover} spinner={args.spinner} notification={args.notification} accordion={args.accordion} collapsible={args.collapsible} rating={args.rating} comment={args.comment}] primary={colors['primary']}")
    for n, a, b in checks:
        print(f"  contrast {n}: {contrast(a, b):.2f}:1")
    print("Next steps:")
    print(f"  python3 scripts/generate_tokens.py --root {root}")
    print(f"  python3 scripts/check.py --root {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
