# AGENTS.md — UniSkin UI Design Skill (repo: uniskin-ui-design-skill)

UniSkin là bộ hướng dẫn thiết kế theo chuẩn cho agent (không phải thư viện
mẫu sẵn): agent đọc luật UI/UX Global (Apple HIG + Material 3 + WCAG 2.2 AA),
màu, typography, spacing, motion trong skill này rồi tự thiết kế màn mobile /
tablet / web đẹp theo luật đó. 1 skin dùng chung Android + iOS + tablet, sau
này thêm web. Chi tiết đầy đủ: `SKILL.md`.

## Luật lock — cao nhất, trước mọi việc
- Trước màn đầu tiên, user phải chốt 1 style + 1 palette qua `UniSkin setup`.
- Lock ghi vào `uniskin.config.json` ở **project root của user**
  (`<project>/uniskin.config.json`). Thư mục skill chỉ chứa file mẫu.
- Sau khi lock, mọi màn dùng đúng bộ đó: color, radius, spacing, icon,
  typography, motion. **Cấm mỗi màn một style.**
- Đổi style chỉ qua `UniSkin change style <mới>`, đổi toàn app, phải xác nhận.

## Cách gọi
```
UniSkin setup            # chọn style + palette, lock lại (bước đầu bắt buộc)
UniSkin custom ...       # tự chọn 6 màu (text/background/border/button/primary/secondary), đè lên palette
UniSkin <màn>            # login / dashboard / chat / form / settings ...
UniSkin check            # chạy 73 kiểm tra Global, PASS mới được làm tiếp
UniSkin doctor <path>    # chẩn đoán drift khỏi token
UniSkin fix <path>       # sửa drift an toàn tự động
```
Hoặc mở Setup Wizard để bấm chọn thay vì nhớ lệnh:
`references/setup-wizard.md`.

## Luật nhanh (vi phạm = fail, sửa trước khi giao)
- Mỗi màn chỉ **1 điểm nhấn duy nhất**; còn lại lùi xuống, khoảng trắng lớn.
- Mobile-first 375px; touch ≥ 44/48; contrast text ≥ 4.5:1.
- Màu / spacing / radius **chỉ lấy từ token**, cấm hard-code hex/px lẻ.
- Icon chỉ **Lucide**; cấm emoji làm icon.
- Motion 150–300ms, tôn trọng Reduce Motion.
- Nền nhân vật / mascot: **mặc định TẮT**, chỉ thêm khi user yêu cầu rõ.
- Tiêu đề chào mừng / hero tối đa 24; thang title chuẩn là 28.

## Chạy script
- macOS/Linux: `python3 scripts/check.py` — Windows: `python scripts/check.py`.
- Python ≥ 3.8, chỉ dùng thư viện chuẩn, không cài thêm package.
- Script chạy được từ bất kỳ thư mục nào; lock tìm theo thứ tự
  `--root` → thư mục hiện tại → mẫu trong skill (fallback).
