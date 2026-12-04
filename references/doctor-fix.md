# UniSkin Doctor + Fix — chẩn đoán và sửa drift

Gọi: `UniSkin doctor <đường-dẫn>` / `UniSkin fix <đường-dẫn>`.
Script: `scripts/doctor.py` (chạy bằng Python, không cần cài thêm gì).

## Doctor — quét cái gì
Quét Flutter (.dart), SwiftUI (.swift), Kotlin (.kt), Web (.css/.tsx/.js) và báo lỗi theo 6 loại, tất cả đối chiếu với token đã lock (mặc định style `clean`):
- **color:** hex lẻ / `Color(0xFF...)` không phải màu token. Gợi ý màu token gần nhất (tính theo khoảng cách RGB).
- **font-size:** cỡ chữ không nằm trong scale đã lock: 12 / 16 / 17 / 20 / 28 / 32.
- **font-family:** font lạ (VD ComicSans) — chỉ dùng font hệ thống, editorial mới dùng serif-system cho tiêu đề.
- **spacing:** padding / margin / gap / SizedBox không phải bội số của 4.
- **radius:** bo góc không nằm trong {4, 8, 12, 16, 20, 24, 999}.
- **shadow:** BoxShadow / box-shadow / elevation viết tay — phải dùng shadow token.

## Fix — sửa cái gì (chỉ sửa ca an toàn)
- Màu đúng bằng màu token → thay bằng token reference đúng nền tảng: Dart/Swift/Kotlin `UniSkinColors.primary`, Web `var(--uniskin-primary)`.
- Số spacing / radius / font-size lẻ → snap về giá trị gần nhất trong scale.
- **Không tự sửa:** màu lạ không phải token, font-family lạ, shadow viết tay — những ca này cần người quyết, Doctor chỉ báo + gợi ý.

## Kết quả kiểm chứng 30/11/2026
Project mẫu có drift cố tình (Flutter + CSS): Doctor tìm ra **15 lỗi** (color 5, font-size 2, font-family 1, spacing 3, radius 2, shadow 2). Chạy Fix: sửa được **9 ca an toàn** (VD màu primary viết cứng trong Dart → `UniSkinColors.primary`, padding 18 → 16, fontSize 18 → 17, màu primary viết cứng trong CSS → `var(--uniskin-primary)`). Còn lại **6 lỗi** cần người quyết: 3 màu lạ không phải token, 1 font lạ, 2 shadow viết tay.
