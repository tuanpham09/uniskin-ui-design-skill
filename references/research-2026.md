# Nghiên cứu thêm 30/11/2026 — Học từ các trang thiết kế + đề xuất cho UniSkin

Nguồn đã đọc: Mobbin / Pttrns / Screenlane / PageFlows, Material 3 Expressive (Google I/O 2025), Apple HIG Liquid Glass 2026, Appetite UI / gluestack / Tamagui / OpenVibe Snow, meta/astryx.

## 1. Học được gì
- **Mobbin là nguồn thật nhất:** màn hình thật của app thật, tìm theo flow (login, onboarding, checkout, settings). Dribbble chỉ để lấy ý tưởng visual, không copy nguyên vì shot concept không có ràng buộc thật.
- **Onboarding kiểu mới (Brilliant, Nibble, UNIQLO):** 1 câu hỏi / 1 màn, progress bar mỏng trên đầu, CTA full-width pill dính đáy và disabled cho tới khi chọn xong, tạo tài khoản để cuối cùng, có màn priming trước khi xin quyền notification.
- **Paywall chuẩn:** nút X góc phải, benefit checklist (kết quả cụ thể, không phải tính năng), tối đa 2 gói, gói khuyên dùng preselect + badge, ghi rõ giá gia hạn + ngày tính tiền, có trial timeline Day 0 / nhắc / ngày trừ tiền.
- **Material 3 Expressive (2025):** không phải M4, là M3 nâng cấp. Motion lò xo thay easing cố định, shape morphing (nút bấm biến hình), typography nhấn mạnh to + đậm hơn, FAB menu chính thức (đúng dạng speed dial UniSkin đã làm), button group, floating toolbar. Google nghiên cứu 46 study / 18.000 người, key action được thấy nhanh hơn tới 4x.
- **iOS Liquid Glass (2026):** dùng vật liệu blur + layer, không phải màu phẳng. Chỉ nên lấy ý blur nhẹ cho soft style, không làm glassmorphism trang trí quá đà.
- **Kit cho agent đang thắng:** Appetite UI, gluestack, Tamagui đều có 3 thứ — luật viết cho agent đọc, token có tên (không hard-code hex), màn hoàn chỉnh để copy pattern. OpenVibe Snow dùng chuẩn W3C Design Tokens (DTCG), 1 file JSON sinh ra CSS + Compose + SwiftUI + Flutter + Figma. meta/astryx 33.8k star với khẩu hiệu "agent ready".

## 2. Đề xuất cho UniSkin (theo thứ tự ưu tiên)
1. **Thêm 6 pattern còn thiếu, học từ Mobbin:** paywall, permission priming, bottom sheet, search, checkout, settings/profile. Mỗi pattern 1 file trong `templates/`, luật như login đã có.
2. **Thêm check script `UniSkin check`:** chạy 1 lệnh kiểm tra — không hex lẻ ngoài tokens, không emoji/icon text, tối đa 5 tab, contrast ≥ 4.5:1, touch ≥ 44/48. Đây là thứ làm UniSkin khác kit thường: agent tự kiểm được.
3. **Xuất token chuẩn DTCG:** thêm `tokens/tokens.json` theo format W3C, để dùng được với Style Dictionary / Tokens Studio / Figma. Generator hiện tại đã sinh Dart/Kotlin/Swift/CSS, thêm DTCG là đủ bộ.
4. **Thêm `llms.txt` + README có GIF demo:** kit cho agent cần file agent đọc được trong 1 lần, cộng GIF 5 style trên cùng 1 màn. Đây là lý do Appetite UI / gluestack được agent chọn.
5. **Motion kiểu Expressive, không thêm style mới:** giữ 5 style, thêm dial motion lò xo + shape morphing cho bold/soft, chỉ 1–2 hero moment / app, không hiệu ứng ở mọi màn.
6. **Adaptive sau V3:** tablet rail đã có, thêm foldable / màn lớn (list-detail, supporting pane) khi làm web. Dark mode để sau, vì nền sáng đã chốt là mặc định — chỉ thêm khi có token dark riêng, không phá lock sáng.

## 3. Không nên làm
- Không copy shot Dribbble nguyên si, không làm glassmorphism nặng, không thêm dark mode bắt buộc, không thêm style thứ 6 chỉ vì "cho nhiều".
