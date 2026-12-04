# UniSkin UI Design Skill

> Read in Vietnamese: [README.vi.md](README.vi.md)

**Repo: `uniskin-ui-design-skill`** — UniSkin is a standards-based design guide for agents (not a ready-made template library to apply): the agent reads the Global UI/UX rules (Apple HIG + Material 3 + WCAG 2.2 AA), colors, typography, spacing, and motion in this skill, then designs beautiful mobile / tablet / web screens following those rules.

- One skin shared across Android + iOS + tablet, web later.
- 8 styles: `clean` / `bold` / `soft` / `editorial` / `pro` / `warm` / `mono` / `vivid` — genuinely different in color, layout, button placement, corner radius, and motion, not just a color swap.
- 10 palettes: Ocean / Forest / Sunset / Mono / Rose / Teal / Lavender / Honey / Mint / Graphite — every palette measured for real contrast (primary and muted on white are all ≥ 4.5:1).
- Custom colors: pick your own 6 colors (text / background / border / button / primary / secondary) with `UniSkin custom` — they override the palette, and contrast is checked automatically.
- Lock rule: pick 1 style + 1 palette before the first screen; changing the style changes the whole app.
- Background color has an on/off switch (default OFF — plain white background; colored background only when you ask for it).
- Each screen has exactly 1 focal point, everything else steps back, generous whitespace — so it never looks "made by AI".

## Install

### 3 steps for beginners

**Step 1 — Clone the repo:**

```bash
git clone https://github.com/tuanpham09/uniskin-ui-design-skill.git
```

**Step 2 — Copy the skill folder into your platform's path** (see the table below).

**Step 3 — Verify the install:**

```bash
# macOS / Linux
python3 scripts/check.py
# Windows
python scripts/check.py
```

Expected result: `UniSkin check — 73 passed, 0 failed`.

| Platform | How to install | Status |
|---|---|---|
| Muse | Copy the skill folder to `~/workspace/custom-skills/uniskin/` | Verified — running here |
| Claude Code (personal) | Copy the skill folder to `~/.claude/skills/uniskin/` | Verifying |
| Claude Code (project) | Copy the skill folder to `<project>/.claude/skills/uniskin/` | Verifying |
| Codex / OpenAI | Copy following the platform's open skill standard (see `AGENTS.md`) | Verifying |
| Google Anti-Gravity (workspace) | Copy the skill folder to `<workspace>/.agents/skills/uniskin/` | Verifying |
| Google Anti-Gravity (global) | Copy the skill folder to `~/.gemini/antigravity/skills/uniskin/` | Verifying |

Only paths that have been verified are listed as exact; rows marked "Verifying" will be updated to exact commands after a real install test on each platform — no paths are written from memory.

**Requirements:** Python ≥ 3.8, standard library only (stdlib), no extra packages to install.

## Setup (create the lock — no hand-written JSON)

Pick 1 style + 1 palette and let the script write the lock for you:

```bash
# macOS / Linux
python3 scripts/setup.py --style clean --palette Ocean --root <project>
# Windows
python scripts/setup.py --style clean --palette Ocean --root <project>
```

Options: `--style` (8 styles, default `clean`), `--palette` (10 palettes, default `Ocean`), `--bg white|color` (background switch, default `white` = plain white background), `--shadow on|off` (shadow switch, default `on` = use the style's shadows; `off` = flat, no shadows), `--shadow-style soft|lifted|tinted|hard` (shadow style, default `soft` = light; `lifted` = cards float; `tinted` = primary-tinted; `hard` = offset, no blur, brutalist), `--border-style full|top|bottom|left|right|none` (border style, default `full` = all 4 sides; one-side styles draw only that edge, `left` = accent bar), `--border-width 1|2|3` (border width in px, default `1` = thin), `--border-component NAME=STYLE[:WIDTH]` (repeatable per-component border override, e.g. `card=left:3`; defaults: card full 1, input full 1, buttonPrimary none, buttonSecondary full 1, listRow bottom 1, divider bottom 1, chip full 1), `--variant SCREEN=N` (repeatable, opt-in per screen: lock a variant for one screen only, e.g. `login=3`; screens not listed default to variant 1), `--dropdown sheet|menu|search` (dropdown style, default `sheet`), `--nav bottom-tab|pill|rail|top|fab-notch|segmented|side-nav` (navigation bar style, default `bottom-tab`), `--toast bottom|top|left|right` (toast direction, default `bottom`), `--fab single|speed-dial|extended|draggable` (FAB style, default `single`), `--force` (overwrite an existing locked lock). The script re-measures contrast and refuses to write a failing lock. Then generate the platform tokens and verify:

```bash
python3 scripts/generate_tokens.py --root <project>
python3 scripts/check.py --root <project>
```

## Verify after install

Run from any directory (the script finds its own path):

```bash
# macOS / Linux
python3 scripts/check.py
# Windows
python scripts/check.py
```

Expected result: `UniSkin check — 73 passed, 0 failed` (default style `clean`).
If it fails, stop, fix the listed failures, and run again — do not build new screens while the check is not PASS.

## Usage

```
UniSkin setup        # required first step: pick 1 style + 1 palette, lock it in
UniSkin login        # build the Login screen in the locked style
UniSkin dashboard    # build the Dashboard screen
UniSkin check        # run the 73 Global checks
UniSkin doctor <path>   # diagnose drift from the locked tokens
UniSkin fix <path>      # auto-fix safe drift cases
UniSkin custom ...      # override 6 colors (text/background/border/button/primary/secondary)
```

Or open the Setup Wizard and click to choose instead of memorizing commands: see `references/setup-wizard.md`.

The lock file lives in the **user's project root** (`<project>/uniskin.config.json`); the skill folder only ships a sample (`tokens/uniskin.config.json`). Scripts look up the lock in this order: `--root <path>` → current directory (project root) → `tokens/uniskin.config.json` in the skill (fallback).

Full details: `SKILL.md`. Lock rules: `references/design-system-lock.md`. Guide for all platforms: `AGENTS.md`.

## Troubleshooting

- **`check.py` reports failures:** read each FAIL line carefully (check name + details), fix that exact spot, then run again. Do not build new screens while the check is not PASS.
- **`python3: command not found` (Windows):** use `python` instead of `python3`. On macOS/Linux, use `python3`.
- **No Python installed:** install Python ≥ 3.8 from python.org, verify with `python3 --version` (or `python --version` on Windows), then run `check.py` again.
- **The agent does not recognize `UniSkin` commands:** check that the skill folder was copied to the correct path for your platform (see the install table above), then restart the agent.

## Long-term user guide

New to UniSkin? Read [docs/USER-GUIDE-EN.md](docs/USER-GUIDE-EN.md) (English) or [docs/USER-GUIDE.md](docs/USER-GUIDE.md) (Vietnamese): your first 5 minutes, daily use, when something goes wrong, updating the skill without losing your lock, and 10 frequently asked questions — written for people who do not code.
