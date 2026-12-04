# Typography + Icon — Font chữ và bộ icon trong UniSkin

Giống màu: **1 token duy nhất, sinh ra cho mọi platform. Không tự chọn font/icon lẻ ở từng màn.**

## 1. Font chữ — mặc định dùng font hệ thống
- Không tải font lạ, không dính bản quyền: iOS dùng SF Pro, Android dùng Roboto, Flutter dùng font hệ thống, Web dùng `system-ui`.
- Ngoại lệ duy nhất: style `editorial` dùng serif hệ thống cho tiêu đề (iOS: New York / Georgia, Android: serif, Web: Georgia, serif) — còn body vẫn sans hệ thống.
- Đổi font: chỉ đổi trong lock (`uniskin.config.json`), chạy lại generator, toàn app đổi theo.

## 2. Scale chữ (đã lock, áp cho mọi style)
| Role | Size | Weight | Line-height | Dùng cho |
|---|---|---|---|---|
| display | 32 | 700 | 1.2 | Tiêu đề lớn onboarding / hero |
| title | 28 | 700 | 1.25 | Tiêu đề màn |
| subtitle | 20 | 600 | 1.3 | Tiêu đề section |
| body | 17 iOS / 16 Android | 400 | 1.5 | Nội dung chính |
| button | 16 | 600 | 1.4 | Chữ trên nút |
| caption | 12 | 400 | 1.4 | Chữ phụ, thời gian, label nhỏ |

- Body tối thiểu 17pt iOS / 16sp Android. Không dùng chữ < 12 cho nội dung đọc được.
- Chỉ dùng các size trong bảng. Cấm size lẻ như 13, 15, 19 ở từng màn.
- Mỗi style chỉ khác weight / serif accent, không khác size: VD `bold` dùng weight 700 nhiều hơn, `soft` dùng 500–600, `editorial` dùng serif cho title.
- Ngoại lệ duy nhất về size: style `pro` (compact, mật độ cao) dùng title 24 / body 16 / caption 11. Tiêu đề chào mừng / hero ở mọi style tối đa 24, nhấn bằng weight + khoảng trắng, không nhấn bằng cỡ chữ.

## 3. Icon — chỉ 1 bộ: Lucide
- **LUÔN dùng icon từ thư viện, CẤM dùng icon dạng text (chốt 30/11/2026 — luật cứng).**
- Icon dạng text bị cấm gồm: emoji, ký tự Unicode làm icon (sao, tim, tick, dấu X, mũi tên...), chữ cái làm icon (chữ "H" thay icon Home), ký tự vẽ bằng font.
- Vì sao cấm: icon text hiển thị khác nhau trên iOS / Android / Web, có máy không hiện, có máy hiện màu khác, không đổi được size/stroke theo token, screen reader đọc sai, và phá vỡ tính nhất quán.
- **Chỉ Lucide, không emoji, không Material Icons, không SF Symbols lẻ, không trộn 2 bộ.**
- Tên icon gọi theo tên Lucide: `home`, `search`, `mail`, `lock`, `eye`, `eye-off`, `send`, `bell`, `settings`, `chevron-right`.
- Size: 20 cho icon thường, 24 cho icon lớn, stroke 2. Không đổi size lẻ từng màn.
- Cách dùng theo platform:
  - Web: gói `lucide` / `lucide-react`, `<i data-lucide="home">`.
  - Flutter: gói `lucide_icons`, `LucideIcons.home`.
  - Kotlin Compose: export SVG Lucide thành vector asset, tên file = tên Lucide (`ic_home.xml`), gọi `Icon(painterResource(R.drawable.ic_home))`.
  - SwiftUI: export SVG Lucide thành asset, `Image("home")`.
- Vì Lucide là bộ web-first, với native phải export cùng 1 bộ SVG từ Lucide rồi mới dùng — không vẽ lại icon, không lấy icon chỗ khác.
- Icon-button phải có label cho VoiceOver / TalkBack, touch ≥ 44/48.

## 4. Đổi font / icon như thế nào
1. Sửa lock → chạy `scripts/generate_tokens.py` → sinh lại theme Flutter / Kotlin / Swift / Web.
2. Font mới phải có trên cả iOS + Android, hoặc phải bundle cùng 1 file cho cả 2. Không dùng font chỉ có ở 1 platform.
3. Icon mới phải có trong Lucide. Không có thì không dùng, phải chọn icon Lucide khác gần nhất.
