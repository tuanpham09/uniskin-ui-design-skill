#!/usr/bin/env python3
"""UniSkin Doctor + Fix — scan a Flutter / SwiftUI / Kotlin / Web project for drift.

Usage:
  python3 scripts/doctor.py <path> [<path> ...]  # report only (Doctor)
  python3 scripts/doctor.py <path> --fix      # report + auto-fix safe cases (Fix)
  python3 scripts/doctor.py <path> --json     # machine-readable report
  python3 scripts/doctor.py <path> --root <project-root>
  (several paths may be passed at once; --root takes its own value and is
  never treated as a scan target)
Lock lookup order: --root -> CWD (project root) -> tokens/uniskin.config.json
in the skill folder (fallback). The lock lives in the USER's project root
(<project>/uniskin.config.json); the skill folder only ships a sample lock.
Windows: use `python` instead of `python3`. Python >= 3.8, stdlib only.

What it scans (A to Z, one token source):
  color      hard-coded hex / Color(0xFF...) not from tokens
  font-size  size not in the typography scale (12,16,17,20,28,32)
  font-family hard-coded family name (must be system / serif-system)
  spacing    padding / margin / gap / SizedBox not a multiple of 4
  radius     BorderRadius / cornerRadius / border-radius not in {4,8,12,16,20,24,999}
  shadow     hard-coded BoxShadow / box-shadow / elevation (must use token shadow)

Fix mode only rewrites SAFE cases:
  - a hex that exactly equals a token color -> token reference for that platform
  - a spacing / radius / font-size number -> nearest allowed value
Everything else is reported with a suggestion; the human/agent decides.
Exit code: 0 = clean, 1 = drift found.
"""
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def find_lock(root_arg):
    """Lock lookup order: --root -> CWD (project root) -> skill tokens/ (fallback)."""
    candidates = []
    if root_arg:
        p = Path(root_arg)
        candidates.append(p if p.is_file() else p / "uniskin.config.json")
    candidates.append(Path.cwd() / "uniskin.config.json")
    candidates.append(ROOT / "tokens" / "uniskin.config.json")
    for c in candidates:
        if c.exists():
            return c
    return candidates[-1]

def load_config(root_arg=None):
    """Load lock + derive token tables. Called from main() so --root is honored."""
    global CONFIG, TOKENS, STYLE, COLORS, COLOR_RGB, FONT_SIZES
    cfg_path = find_lock(root_arg)
    CONFIG = json.loads(cfg_path.read_text())
    TOKENS = CONFIG["tokens"]
    STYLE = CONFIG.get("style", "clean")
    COLORS = {k: v for k, v in TOKENS["colors"].items() if re.fullmatch(r"#[0-9A-Fa-f]{6}", v)}
    COLOR_RGB = {k: _rgb(v) for k, v in COLORS.items()}
    # (e) Custom colors in the lock are valid token colors too: a hex the
    # user picked in `custom` (incl. border #CBD5E1) must not be flagged as
    # drift. "background" maps to the "bg" role.
    for _k, _v in CONFIG.get("custom", {}).items():
        if isinstance(_v, str) and re.fullmatch(r"#[0-9A-Fa-f]{6}", _v):
            _name = "bg" if _k == "background" else _k
            COLORS[_name] = _v
            COLOR_RGB[_name] = _rgb(_v)
    FONT_SIZES = sorted({v for k, v in TOKENS["typography"].items() if isinstance(v, int)})
    return cfg_path

CONFIG = {}
TOKENS = {}
STYLE = "clean"
COLORS = {}
COLOR_RGB = {}
FONT_SIZES = []
# normalize: name -> (r,g,b)
def _rgb(hexv):
    h = hexv.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

RADII = {0, 4, 8, 12, 16, 20, 24, 999}
EXTS = {".dart", ".swift", ".kt", ".kts", ".tsx", ".ts", ".jsx", ".js", ".css", ".scss", ".html"}
SKIP_DIRS = {".git", "node_modules", "build", ".dart_tool", "Pods", "DerivedData", "__pycache__", "tokens"}

HEX_RE = re.compile(r"#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b")
ARGB_RE = re.compile(r"0xFF([0-9A-Fa-f]{6})\b")
# context patterns: (kind, regex with group 1 = number)
NUM_PATTERNS = [
    ("font-size", re.compile(r"(?:fontSize|font-size|size)\s*[:=(]\s*(\d+(?:\.\d+)?)")),
    ("spacing", re.compile(r"(?:EdgeInsets\.all|EdgeInsets\.symmetric|padding|margin|gap|SizedBox|spacing|inset)\b[^;\n]{0,80}?(\d+(?:\.\d+)?)")),
    ("radius", re.compile(r"(?:BorderRadius\.circular|cornerRadius|border-radius|radius)\s*[:=(]\s*(\d+(?:\.\d+)?)")),
    ("shadow", re.compile(r"(?:BoxShadow|box-shadow|shadowRadius|shadowOpacity|elevation)\b[^;\n]{0,120}")),
]
FONT_FAMILY_RE = re.compile(r"(?:fontFamily|font-family)\s*[:=(]\s*['\"]([^'\"]+)['\"]")

def nearest_color(hexv):
    """Nearest token color name for a hex value (Euclidean in RGB)."""
    if len(hexv) == 4:  # #RGB -> #RRGGBB
        hexv = "#" + "".join(c * 2 for c in hexv[1:])
    target = _rgb(hexv)
    best, best_d = None, 1e18
    for name, rgb in COLOR_RGB.items():
        d = sum((a - b) ** 2 for a, b in zip(target, rgb))
        if d < best_d:
            best, best_d = name, d
    return best, math.sqrt(best_d)

def nearest_value(v, allowed):
    return min(allowed, key=lambda a: abs(a - v))

def token_ref(name, suffix):
    """Token reference for a platform, given a color name."""
    if suffix == ".dart":
        return f"UniSkinColors.{name}"
    if suffix in (".swift",):
        return f"UniSkinColors.{name}"
    if suffix in (".kt", ".kts"):
        return f"UniSkinColors.{name}"
    return f"var(--uniskin-{name})"  # css / tsx / js

def scan_file(path):
    findings = []
    text = path.read_text(errors="ignore")
    for i, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("//") and "Color" not in line:
            pass
        # colors: hex
        for m in HEX_RE.finditer(line):
            hexv = "#" + m.group(1).upper()
            if len(hexv) == 4:
                hexv = "#" + "".join(c * 2 for c in hexv[1:])
            if hexv in (v.upper() for v in COLORS.values()):
                name = next(k for k, v in COLORS.items() if v.upper() == hexv)
                findings.append(dict(file=str(path), line=i, kind="color",
                    value=hexv, suggestion=f"Use token {name} ({token_ref(name, path.suffix)}) instead of hard-coded hex",
                    severity="warn", fixable=True, token=name))
            else:
                name, dist = nearest_color(hexv)
                findings.append(dict(file=str(path), line=i, kind="color",
                    value=hexv, suggestion=f"Not a token color — nearest token is {name} ({COLORS[name]}, distance {dist:.0f}); use a token",
                    severity="error", fixable=False, token=name))
        # colors: Flutter ARGB
        for m in ARGB_RE.finditer(line):
            hexv = "#" + m.group(1).upper()
            name, dist = nearest_color(hexv)
            if hexv in (v.upper() for v in COLORS.values()):
                findings.append(dict(file=str(path), line=i, kind="color",
                    value=f"0xFF{m.group(1)}", suggestion=f"Use token {name} (UniSkinColors.{name})",
                    severity="warn", fixable=True, token=name))
            else:
                findings.append(dict(file=str(path), line=i, kind="color",
                    value=f"0xFF{m.group(1)}", suggestion=f"Not a token color — nearest token is {name} ({COLORS[name]})",
                    severity="error", fixable=False, token=name))
        # font family
        for m in FONT_FAMILY_RE.finditer(line):
            fam = m.group(1)
            if fam not in ("system", "system-ui", "serif-system"):
                findings.append(dict(file=str(path), line=i, kind="font-family",
                    value=fam, suggestion="Use system font (or serif-system for editorial titles only)",
                    severity="error", fixable=False))
        # numbers in context
        for kind, pat in NUM_PATTERNS:
            for m in pat.finditer(line):
                if kind == "shadow":
                    # (f) a shadow that references the token shadow is fine:
                    # UniSkinShadow.light / var(--uniskin-shadow-light) etc.
                    if any(t in line for t in ("UniSkinShadow", "--uniskin-shadow", "shadow-light", "shadow-medium")):
                        continue
                    findings.append(dict(file=str(path), line=i, kind="shadow",
                        value=stripped[:80], suggestion="Use token shadow (light / medium) from tokens, not a hand-written shadow",
                        severity="warn", fixable=False))
                    continue
                try:
                    v = float(m.group(1))
                except (IndexError, ValueError):
                    continue
                if kind == "font-size" and v not in FONT_SIZES:
                    findings.append(dict(file=str(path), line=i, kind="font-size",
                        value=v, suggestion=f"Not in scale {FONT_SIZES} — nearest is {nearest_value(v, FONT_SIZES)}",
                        severity="error", fixable=True, nearest=nearest_value(v, FONT_SIZES)))
                elif kind == "spacing" and (v % 4 != 0 or v > 64):
                    findings.append(dict(file=str(path), line=i, kind="spacing",
                        value=v, suggestion=f"Not a multiple of 4 — nearest is {nearest_value(v, [0,4,8,12,16,20,24,32,40,48,56,64])}",
                        severity="error", fixable=True, nearest=nearest_value(v, [0,4,8,12,16,20,24,32,40,48,56,64])))
                elif kind == "radius" and v not in RADII:
                    findings.append(dict(file=str(path), line=i, kind="radius",
                        value=v, suggestion=f"Not in radius set {sorted(RADII)} — nearest is {nearest_value(v, sorted(RADII))}",
                        severity="error", fixable=True, nearest=nearest_value(v, sorted(RADII))))
    return findings

def scan(target):
    p = Path(target)
    files = [p] if p.is_file() else [f for f in p.rglob("*") if f.suffix in EXTS and not any(part in SKIP_DIRS for part in f.parts)]
    findings = []
    for f in sorted(files):
        findings.extend(scan_file(f))
    return findings

def apply_fix(findings):
    """Rewrite only fixable findings, file by file. Returns number of edits."""
    by_file = {}
    for f in findings:
        if f.get("fixable"):
            by_file.setdefault(f["file"], []).append(f)
    edits = 0
    for fname, items in by_file.items():
        path = Path(fname)
        text = path.read_text(errors="ignore")
        for f in items:
            if f["kind"] == "color" and isinstance(f["value"], str):
                ref = token_ref(f["token"], path.suffix)
                if f["value"].startswith("0xFF"):
                    # Flutter: Color(0xFF2563EB) -> UniSkinColors.primary
                    text, n = re.subn(r"Color\(" + re.escape(f["value"]) + r"\)", ref, text, count=1)
                    edits += n
                    continue
                if not f["value"].startswith("#"):
                    continue
                # CSS: var(--uniskin-x); Dart/Swift/Kotlin: UniSkinColors.x
                if path.suffix in (".css", ".scss"):
                    text, n = re.subn(re.escape(f["value"]), ref, text, count=1)
                elif f["value"].lower() in text.lower():
                    text, n = re.subn(re.escape(f["value"]), ref, text, count=1, flags=re.I)
                else:
                    n = 0
                edits += n
            elif f["kind"] in ("font-size", "spacing", "radius") and "nearest" in f:
                # replace the literal number in that line only
                lines = text.splitlines()
                idx = f["line"] - 1
                if 0 <= idx < len(lines):
                    old = str(int(f["value"])) if float(f["value"]).is_integer() else str(f["value"])
                    new = str(int(f["nearest"])) if float(f["nearest"]).is_integer() else str(f["nearest"])
                    if old in lines[idx]:
                        lines[idx] = lines[idx].replace(old, new, 1)
                        text = "\n".join(lines) + ("\n" if text.endswith("\n") else "")
                        edits += 1
        path.write_text(text)
    return edits

def main():
    # (a) parse args properly: --root consumes its own value and is never
    # treated as a scan target; --fix / --json are flags; the rest are
    # (b) ALL scan targets, not just the first one.
    argv = sys.argv[1:]
    fix = "--fix" in argv
    as_json = "--json" in argv
    root_arg = None
    targets = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--root" and i + 1 < len(argv):
            root_arg = argv[i + 1]
            i += 2
        elif a in ("--fix", "--json"):
            i += 1
        elif a.startswith("--"):
            print(f"Unknown option: {a}")
            return 2
        else:
            targets.append(a)
            i += 1
    if not targets:
        print("Usage: doctor.py <path> [<path> ...] [--fix] [--json] [--root <project-root>]")
        return 2
    cfg_path = load_config(root_arg)
    findings = []
    for t in targets:
        findings.extend(scan(t))
    target_label = ", ".join(targets)
    if as_json:
        print(json.dumps({"style": STYLE, "findings": findings}, indent=2, default=str))
        return 1 if findings else 0
    counts = {}
    for f in findings:
        counts[f["kind"]] = counts.get(f["kind"], 0) + 1
    print(f"UniSkin Doctor — style={STYLE} — {len(findings)} drift issue(s) in {target_label}")
    for kind in ("color", "font-size", "font-family", "spacing", "radius", "shadow"):
        if counts.get(kind):
            print(f"  {kind}: {counts[kind]}")
    for f in findings:
        print(f"  {f['severity'].upper()} {f['file']}:{f['line']} [{f['kind']}] {f['value']} -> {f['suggestion']}")
    if fix and findings:
        n = apply_fix(findings)
        print(f"UniSkin Fix — applied {n} safe fix(es). Re-run doctor to verify the rest.")
        remaining = []
        for t in targets:
            remaining.extend(scan(t))
        print(f"  Remaining after fix: {len(remaining)} issue(s)")
    return 1 if findings else 0

if __name__ == "__main__":
    raise SystemExit(main())
