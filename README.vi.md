# UniSkin UI Design Skill

> Đọc bản tiếng Anh: [README.md](README.md)

**Repo: `uniskin-ui-design-skill`** — UniSkin là bộ hướng dẫn thiết kế theo chuẩn cho agent (không phải thư viện mẫu sẵn để apply): agent đọc luật UI/UX Global (Apple HIG + Material 3 + WCAG 2.2 AA), màu sắc, typography, spacing, motion trong skill này rồi tự thiết kế màn mobile / tablet / web đẹp theo luật đó.

- 1 skin dùng chung Android + iOS + tablet, sau này thêm web.
- 8 style: `clean` / `bold` / `soft` / `editorial` / `pro` / `warm` / `mono` / `vivid` — khác nhau thật về màu, bố cục, vị trí nút, bo góc, hiệu ứng, không chỉ đổi màu.
- 10 palette: Ocean / Forest / Sunset / Mono / Rose / Teal / Lavender / Honey / Mint / Graphite — mỗi palette đều đo contrast thật (primary và chữ mờ trên nền trắng đều ≥ 4.5:1).
- Màu tùy chỉnh: tự chọn 6 màu (text / background / border / button / primary / secondary) bằng `UniSkin custom` — đè lên palette, contrast được kiểm tự động.
- Luật lock: chốt 1 style + 1 palette trước khi làm màn đầu tiên; đổi style là đổi toàn app.
- Nền màu có công tắc bật/tắt (mặc định TẮT — nền trắng; chỉ bật nền màu khi bạn yêu cầu rõ).
- Mỗi màn chỉ 1 điểm nhấn duy nhất, còn lại lùi xuống, khoảng trắng lớn — chống "nhìn là biết AI làm".

## Cài đặt

### 3 bước cho người mới

**Bước 1 — Clone repo:**

```bash
git clone https://github.com/tuanpham09/uniskin-ui-design-skill.git
```

**Bước 2 — Copy thư mục skill vào đúng đường dẫn của nền tảng bạn dùng** (xem bảng dưới).

**Bước 3 — Chạy kiểm chứng:**

```bash
# macOS / Linux
python3 scripts/check.py
# Windows
python scripts/check.py
```

Kết quả mong đợi: `UniSkin check — 73 passed, 0 failed` (style mặc định `clean`).

| Nền tảng | Cách cài | Trạng thái |
|---|---|---|
| Muse | Copy thư mục skill vào `~/workspace/custom-skills/uniskin/` | Đã kiểm chứng — đang chạy ở đây |
| Claude Code (personal) | Copy thư mục skill vào `~/.claude/skills/uniskin/` | Đang kiểm chứng |
| Claude Code (project) | Copy thư mục skill vào `<project>/.claude/skills/uniskin/` | Đang kiểm chứng |
| Codex / OpenAI | Copy theo chuẩn skill mở của nền tảng (đọc `AGENTS.md`) | Đang kiểm chứng |
| Google Anti-Gravity (workspace) | Copy thư mục skill vào `<workspace>/.agents/skills/uniskin/` | Đang kiểm chứng |
| Google Anti-Gravity (global) | Copy thư mục skill vào `~/.gemini/antigravity/skills/uniskin/` | Đang kiểm chứng |

Chỉ ghi đường dẫn đã kiểm chứng được; các dòng "đang kiểm chứng" sẽ cập nhật thành lệnh chính xác sau khi cài thử thật trên từng nền tảng — không ghi đường dẫn theo trí nhớ.

**Yêu cầu:** Python ≥ 3.8, chỉ dùng thư viện chuẩn (stdlib), không cài thêm package.

## Setup (tạo lock — không viết tay JSON)

Chọn 1 style + 1 palette, script sẽ tự ghi lock cho bạn:

```bash
# macOS / Linux
python3 scripts/setup.py --style clean --palette Ocean --root <project>
# Windows
python scripts/setup.py --style clean --palette Ocean --root <project>
```

Tùy chọn: `--style` (8 style, mặc định `clean`), `--palette` (10 palette, mặc định `Ocean`), `--bg white|color` (công tắc nền màu, mặc định `white` = nền trắng), `--shadow on|off` (công tắc bóng đổ, mặc định `on` = dùng bóng của style; `off` = phẳng, không bóng), `--shadow-style soft|lifted|tinted|hard` (kiểu bóng đổ, mặc định `soft` = nhẹ; `lifted` = nổi; `tinted` = nhuốm màu primary; `hard` = cứng, lệch góc, không blur), `--border-style full|top|bottom|left|right|none` (kiểu viền, mặc định `full` = đủ 4 cạnh; kiểu 1 cạnh chỉ vẽ cạnh đó, `left` = accent bar), `--border-width 1|2|3` (độ dày viền theo px, mặc định `1` = mỏng), `--border-component TÊN=KIỂU[:DÀY]` (ghi đè border từng thành phần, lặp lại được, VD `card=left:3`; mặc định: card full 1, input full 1, buttonPrimary none, buttonSecondary full 1, listRow bottom 1, divider bottom 1, chip full 1), `--variant MÀN=SỐ` (lặp lại được, opt-in từng màn: chỉ lock biến thể cho màn chỉ định, VD `login=3`; màn không ghi thì mặc định biến thể 1), `--dropdown sheet|menu|search` (kiểu dropdown, mặc định `sheet`), `--nav bottom-tab|pill|rail|top|fab-notch|segmented|side-nav` (kiểu navigation bar, mặc định `bottom-tab`), `--toast bottom|top|left|right` (hướng toast, mặc định `bottom`), `--fab single|speed-dial|extended|draggable` (kiểu FAB, mặc định `single`), `--force` (ghi đè lock đã khóa). Script tự đo lại contrast và từ chối ghi lock fail. Sau đó sinh token 4 nền tảng và kiểm chứng:

```bash
python3 scripts/generate_tokens.py --root <project>
python3 scripts/check.py --root <project>
```

## Kiểm chứng sau khi cài

Chạy từ bất kỳ thư mục nào (script tự tìm đường dẫn của nó):

```bash
# macOS / Linux
python3 scripts/check.py
# Windows
python scripts/check.py
```

Kết quả mong đợi: `UniSkin check — 73 passed, 0 failed` (style mặc định `clean`).
Fail thì dừng lại, sửa theo mục fail rồi chạy lại — không làm màn mới khi check chưa PASS.

## Cách dùng

```
UniSkin setup        # bước đầu tiên bắt buộc: chọn 1 style + 1 palette, lock lại
UniSkin login        # dựng màn login theo style đã lock
UniSkin dashboard    # dựng màn dashboard
UniSkin check        # chạy 73 kiểm tra Global
UniSkin doctor <đường-dẫn>   # chẩn đoán drift khỏi token
UniSkin fix <đường-dẫn>      # sửa drift an toàn tự động
UniSkin custom ...   # tự chọn 6 màu (text/background/border/button/primary/secondary), đè lên palette
```

Hoặc mở Setup Wizard để bấm chọn thay vì nhớ lệnh: xem `references/setup-wizard.md`.

Lock file sống ở **project root của user** (`<project>/uniskin.config.json`); thư mục skill chỉ chứa file mẫu (`tokens/uniskin.config.json`). Các script tìm lock theo thứ tự: `--root <đường-dẫn>` → thư mục hiện tại (project root) → `tokens/uniskin.config.json` trong skill (fallback).

## Xử lý lỗi thường gặp

- **Chạy `check.py` báo fail:** đọc kỹ từng dòng FAIL in ra (tên kiểm tra + chi tiết), sửa đúng chỗ đó rồi chạy lại. Không làm màn mới khi check chưa PASS.
- **Lỗi `python3: command not found` (Windows):** dùng `python` thay cho `python3`. Trên macOS/Linux thì dùng `python3`.
- **Chưa có Python:** cài Python ≥ 3.8 từ python.org, cài xong kiểm tra bằng `python3 --version` (hoặc `python --version` trên Windows), rồi chạy lại `check.py`.
- **Agent không nhận lệnh `UniSkin`:** kiểm tra lại thư mục skill đã copy đúng đường dẫn của nền tảng chưa (xem bảng cài đặt ở trên), rồi khởi động lại agent.

Chi tiết đầy đủ: `SKILL.md`. Luật lock: `references/design-system-lock.md`. Hướng dẫn cho mọi nền tảng: `AGENTS.md`.

## Hướng dẫn sử dụng dài hạn

Mới dùng UniSkin? Đọc [docs/USER-GUIDE.md](docs/USER-GUIDE.md) (tiếng Việt) hoặc [docs/USER-GUIDE-EN.md](docs/USER-GUIDE-EN.md) (English): 5 phút đầu, dùng hàng ngày, khi gặp vấn đề, cập nhật skill không mất lock, và 10 câu hỏi thường gặp — viết cho cả người không biết code.
