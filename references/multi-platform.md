# Multi-platform — Flutter / Kotlin / SwiftUI / Web: 1 token, nhiều file

Câu hỏi đặt ra: Flutter và Kotlin có quy chuẩn màu khác nhau, file khác nhau thì làm sao đồng bộ?

## Đáp án: 1 nguồn JSON, sinh ra file cho từng platform
- Nguồn duy nhất: `uniskin.config.json` ở **project root** (lock) — chỉ có hex, tên role, radius, spacing. File `tokens/uniskin.config.json` trong thư mục skill chỉ là **mẫu**.
- Không ai viết màu trực tiếp trong code Flutter / Kotlin / Swift.
- Chạy `python3 scripts/generate_tokens.py` (macOS/Linux) hoặc `python scripts/generate_tokens.py` (Windows) → sinh ra 4 file, cùng 1 màu, cùng 1 giá trị. Yêu cầu Python ≥ 3.8, chỉ dùng thư viện chuẩn, không cài thêm package. Lệnh chạy được từ bất kỳ thư mục nào (script tự tìm đường dẫn của nó); lock tìm theo thứ tự `--root` → thư mục hiện tại → mẫu trong skill.

| Platform | File sinh ra | Cách dùng trong code |
|---|---|---|
| Flutter (Dart) | `tokens/flutter/uniskin_theme.dart` | `UniSkinColors.primary`, `Color(0xFF2563EB)` — Dart dùng ARGB `0xFF` + hex |
| Kotlin (Compose) | `tokens/android/UniSkinColors.kt` | `UniSkinColors.primary`, `Color(0xFF2563EB)` — Compose cũng ARGB, giống Flutter |
| iOS (SwiftUI) | `tokens/ios/UniSkinColors.swift` | `UniSkinColors.primary`, `Color(hex: "2563EB")` — Swift cần helper `Color(hex:)` |
| Web (CSS) | `tokens/web/tokens.css` | `var(--uniskin-primary)` |

## Khác nhau chỉ ở cú pháp, không khác ở giá trị
- Cùng 1 primary `primary (token)` (clean) → Flutter `0xFF2563EB`, Kotlin `0xFF2563EB`, Swift `"2563EB"`, Web `primary (token)`.
- Cùng 1 radius card 12 → Flutter `12.0`, Kotlin `12.dp`, Swift `12`, Web `12px`.
- Cùng 1 spacing base 4 → Flutter `4.0`, Kotlin `4.dp`, Swift `4`, Web `4px`.

## Quy tắc
1. Đổi màu: chỉ sửa `uniskin.config.json` (qua `UniSkin change style`), rồi chạy generator.
2. **Cấm sửa file sinh ra bằng tay.** File nào cũng có dòng `GENERATED — do not edit by hand`.
3. Màn hình ở mọi platform chỉ gọi tên role (`primary`, `text`, `surface`), không gọi hex.
4. Kiểm tra: sau khi đổi primary, build lại Flutter + Kotlin, cả 2 phải đổi cùng màu.
