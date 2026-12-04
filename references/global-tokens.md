# Global Tokens — Đổi 1 chỗ, đổi tất cả

Quy luật (chốt 30/11/2026): **agent thiết kế chỉ được dùng màu setup global. Khi đổi màu global, tất cả chỗ khác phải đổi theo.**

## 1. Single source of truth
- Màu / radius / spacing / chữ chỉ sống ở 2 chỗ, và 2 chỗ này phải đồng bộ:
  - `uniskin.config.json` ở **project root** — lock của project (style, màu, radius, spacing, icon, motion). File `tokens/uniskin.config.json` trong thư mục skill chỉ là **mẫu**, không phải lock thật.
  - `tokens/web/tokens.css` — file CSS chuẩn duy nhất, do `scripts/generate_tokens.py` sinh ra, biến CSS `:root` với tiền tố `--uniskin-*`
- Mọi màn, mọi component chỉ được dùng `var(--uniskin-primary)`, `var(--uniskin-text)`, `var(--uniskin-radius-card)`... **CẤM hard-code `primary (token)`, `text (token)`, `12px` trực tiếp trong code màn hình.**

## 2. Đổi màu như thế nào
1. Chạy `UniSkin change style <mới>` hoặc sửa 1 lần trong `uniskin.config.json`.
2. Agent chạy `scripts/generate_tokens.py` để regenerate `tokens/web/tokens.css` từ config đó.
3. Mọi màn tự đổi theo, không sửa từng màn, không sửa từng component.
4. Chạy lại kiểm contrast (text ≥ 4.5:1) — nếu fail thì không được đổi.

## 3. Cấm
- Cấm `#hex` lẻ trong file màn hình / component. Hex chỉ được xuất hiện trong `tokens/` và `tokens/skins.json`.
- Cấm tạo biến màu mới ngoài `--uniskin-*` mà không qua change style.
- Cấm copy màu từ màn này sang màn khác bằng tay — lấy từ token.

## 4. Kiểm tra nhanh trước khi giao
- Grep toàn project: ngoài `tokens/` không còn `#` + hex 6 ký tự trong CSS / code UI.
- Đổi thử primary sang 1 màu khác, build lại, kiểm tra login + dashboard + chat đều đổi theo.
