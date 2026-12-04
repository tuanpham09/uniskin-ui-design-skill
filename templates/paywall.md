# Template: Paywall — `UniSkin paywall`

Gọi: `UniSkin paywall` hoặc `UniSkin paywall <style>`. Mặc định style đã lock.

## Bố cục chung (học từ Mobbin: Alma, Brilliant, Apple News+)
1. Nút X đóng ở góc phải trên, luôn bấm được, không giấu.
2. Icon app + tiêu đề lớn: lợi ích cụ thể, không phải tính năng ("Học 10 từ mỗi ngày" chứ không phải "Mở khóa Pro").
3. Benefit checklist: 3–4 dòng, mỗi dòng icon Check Lucide + kết quả cụ thể.
4. Tối đa 2 gói: tháng / năm, gói khuyên dùng preselect + badge "Tiết kiệm 40%".
5. Trial timeline: Day 0 bắt đầu → ngày nhắc → ngày trừ tiền, ghi rõ ngày tháng.
6. Nút chính: "Bắt đầu dùng thử miễn phí" — ghi rõ giá gia hạn + kỳ hạn ngay dưới nút, không giấu giá.
7. Dòng nhỏ: "Hủy bất cứ lúc nào trong Cài đặt".

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin paywall variant <số>` (hoặc `UniSkin paywall <số>`). Không kèm số → dùng biến thể đã lock cho paywall; lock không ghi paywall → variant 1. Chỉ đổi variant cho paywall, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | So sánh 2 gói (mặc định) | Nút X luôn bấm được + tiêu đề lợi ích + benefit checklist 3–4 dòng + tối đa 2 gói (tháng/năm, gói khuyên dùng preselect) + trial timeline + nút "Bắt đầu dùng thử miễn phí" + giá gia hạn ngay dưới nút — bố cục chuẩn |
| 2 | Một gói nổi bật | Chỉ 1 gói duy nhất, trình bày lớn như hero (giá to + lợi ích + trial timeline), không cần so sánh — dùng khi app chỉ có 1 gói Pro duy nhất |
| 3 | Dùng thử miễn phí nổi bật | Trial timeline làm điểm nhấn chính (Day 0 bắt đầu → ngày nhắc → ngày trừ tiền, ghi rõ ngày tháng), gói + giá xếp sau — dùng khi muốn user yên tâm thử trước, sợ bị trừ tiền oan |

## Luật Global
- Không dùng countdown giả, không dùng "chỉ còn 1 suất", không chặn nút X.
- Giá, kỳ hạn, ngày trừ tiền phải đọc được rõ, contrast ≥ 4.5:1.
- 1 màn chỉ bán 1 thứ, không nhồi thêm onboarding.
