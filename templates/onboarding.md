# Template: Onboarding / Walkthrough — `UniSkin onboarding`

Gọi: `UniSkin onboarding` hoặc `UniSkin walkthrough`. Mặc định `clean`.

## Bố cục chung
- 3 bước tối đa, mỗi bước 1 ý chính: hình minh hoạ + tiêu đề lớn + 1 dòng mô tả.
- Dots chỉ bước hiện tại (đủ contrast, bước active khác hẳn inactive, không chỉ đổi màu nhẹ).
- Nút chính: "Tiếp tục" → bước cuối đổi thành "Bắt đầu".
- Nút phụ: "Bỏ qua" ở góc trên, luôn bấm được, không giấu.
- Vuốt ngang được, nhưng nút vẫn là cách chính để đi tiếp (không bắt user phải biết vuốt).

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin onboarding variant <số>` (hoặc `UniSkin onboarding <số>`). Không kèm số → dùng biến thể đã lock cho onboarding; lock không ghi onboarding → variant 1. Chỉ đổi variant cho onboarding, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | Vuốt 3 trang (mặc định) | Tối đa 3 bước, mỗi bước 1 ý chính: hình minh hoạ + tiêu đề + 1 dòng mô tả; dots chỉ bước, nút "Tiếp tục" → bước cuối thành "Bắt đầu", nút "Bỏ qua" luôn bấm được — cách onboarding quen thuộc nhất |
| 2 | Một trang cuộn | Tất cả lợi ích (3 ý) xếp dọc trong 1 màn cuộn + nút "Bắt đầu" ghim đáy, không cần vuốt qua từng bước — dùng khi onboarding ngắn, muốn user thấy hết ngay |
| 3 | Ảnh toàn màn + CTA | Ảnh full-bleed chiếm toàn màn, tiêu đề + mô tả đè lên ảnh (có lớp nền mờ đủ contrast), 1 nút CTA lớn ở đáy — dùng cho app du lịch, ảnh đẹp, fitness, khi hình ảnh là điểm bán chính |

## Luật Global
- Text trên hình phải có lớp nền tối/mờ đủ contrast ≥ 4.5:1, không đặt chữ sáng trực tiếp lên hình sáng.
- Không autoplay dài, không hiệu ứng > 300ms. Tôn trọng Reduce Motion.
- Bước cuối phải có CTA rõ, không kết thúc lửng.
