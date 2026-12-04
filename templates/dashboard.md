# Template: Dashboard — `UniSkin dashboard`

Gọi: `UniSkin dashboard` hoặc `UniSkin dashboard <style>`. Mặc định `clean`.

## Bố cục chung
1. Header: chào tên user + avatar + nút thông báo (badge số phải đủ contrast).
2. Card tổng quan: số chính to, rõ, 1 con số / 1 card, không nhồi 4 số vào 1 card.
3. Hành động nhanh: 3–4 nút, icon Lucide + label, touch ≥ 44/48.
4. List gần đây: tối đa 5 dòng, mỗi dòng có tiêu đề + mô tả phụ + mũi tên.
5. Bottom tab: tối đa 5 tab, label luôn hiện.

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin dashboard variant <số>` (hoặc `UniSkin dashboard <số>`). Không kèm số → dùng biến thể đã lock cho dashboard; lock không ghi dashboard → variant 1. Chỉ đổi variant cho dashboard, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | Thống kê (mặc định) | Header chào + avatar + chuông, card tổng quan với số chính to, 3–4 nút hành động nhanh, list gần đây tối đa 5 dòng, bottom tab |
| 2 | Danh sách | Header gọn, danh sách mục (giao dịch / công việc / bài viết) làm nội dung chính, card tổng quan thu nhỏ lên trên |
| 3 | Mascot (chỉ khi mascot bật) | Như biến thể 1, thêm mascot mờ phía sau khu vực chào/stat, chữ số liệu đè lên trên, vẫn đọc rõ |

## Luật Global
- 1 màn hình = xem nhanh trong 5 giây, thông tin chính lên trước, không cuộn nhiều mới hiểu.
- Số / tiền / trạng thái phải có label, không chỉ dựa vào màu (tăng không chỉ xanh, giảm không chỉ đỏ).
- Card dùng tone surface-container, không dùng bóng nặng để phân tầng.
- Empty state: có hình + chữ + 1 nút hành động, không để màn trắng.
