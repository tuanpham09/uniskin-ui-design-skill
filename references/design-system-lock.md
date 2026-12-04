# Design System Lock — Thống nhất trước, làm sau

Quy luật (chốt 30/11/2026): **không được mỗi màn một style.**
Trước khi làm bất kỳ màn nào, user phải chốt 1 bộ chuẩn duy nhất. Sau đó mọi màn đều tuân theo bộ đó.

## 1. Flow bắt buộc
1. `UniSkin setup` — agent hiện 8 style + 10 palette của từng style, user chọn 1.
2. Agent ghi lock vào `uniskin.config.json` ở **root project của user** (`<project>/uniskin.config.json`). File `tokens/uniskin.config.json` trong thư mục skill chỉ là **mẫu** — không lock thật vào đó, vì lock trong thư mục skill sẽ dùng chung cho mọi project (rò rỉ style sang project khác trên các nền tảng dùng skill global).
3. Các script tìm lock theo thứ tự: `--root <project>` → thư mục hiện tại (project root) → `tokens/uniskin.config.json` trong skill (fallback, chỉ để chạy thử khi chưa có project). Xem `README.md`.
3. Từ đó trở đi, mọi lệnh `UniSkin login`, `UniSkin dashboard`, `UniSkin chat`... đều dùng style đã lock. Không tự đổi.
4. Muốn đổi style: chỉ có 1 cách — `UniSkin change style <tên mới>`. Lệnh này đổi lock cho **toàn bộ app**, không đổi riêng 1 màn. Agent phải xác nhận: "Đổi toàn bộ sang soft nhé?" rồi mới đổi.

## 2. Cái gì bị lock
- **Style:** 1 trong 5: clean / bold / soft / editorial / pro.
- **Color:** đủ cặp role từ style đó: bg/text, surface/on-surface, primary/on-primary, muted, accent, success/warning/error. Đã kiểm contrast ≥ 4.5:1 trong `references/color-system.md`.
- **Radius:** card / button / pill — 1 bộ số duy nhất cho cả app.
- **Spacing:** base 4, section 16/24, gap giữa các element theo scale 4/8/12/16/24.
- **Typography:** title / body / caption — 1 bộ size + line-height.
- **Icon:** Lucide duy nhất, size 20 cho icon thường / 24 cho icon lớn, stroke 2. Không emoji, không icon hệ khác.
- **Motion:** duration + easing của style đó.
- **Button position:** vị trí nút chính của style đó (VD clean: full-width dưới cùng).

## 3. Agent phải làm mỗi lần được gọi
1. Đọc lock trước — tìm theo thứ tự `--root` → project root → mẫu trong skill (xem mục 1). Lock thật luôn ở project root.
2. Nếu chưa có lock (hoặc `locked: false`): **DỪNG, không làm màn**. Hỏi user chọn style qua `UniSkin setup`.
3. Nếu đã lock: dùng đúng token trong lock, không lấy token của style khác, không hard-code hex/px mới.
4. Nếu user gọi `UniSkin login soft` trong khi lock đang là `clean`: không làm ngay. Hỏi: "Lock hiện tại là clean, đổi toàn bộ sang soft không?" — chỉ đổi khi user đồng ý, và đổi là đổi toàn app.

## 4. Cấm
- Cấm mỗi màn một style, mỗi màn một radius, mỗi màn một màu primary khác nhau.
- Cấm thêm màu / radius mới ngoài lock mà không qua `UniSkin change`.
- Cấm agent tự "cho đẹp hơn" bằng cách phá lock.
