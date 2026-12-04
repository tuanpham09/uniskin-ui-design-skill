# Template: Drawer — `UniSkin drawer`

Xem quy chuẩn đầy đủ ở `references/drawer.md`. Tóm tắt:

- Menu trượt từ cạnh, rộng tối đa 360dp và 80% màn, 1 app 1 drawer.
- Header avatar + tên + email, tối đa 7 mục / nhóm, mỗi mục icon Lucide + label, touch ≥ 48.
- Mục active: primary + label đậm + nền pill nhạt.
- Mở: hamburger / vuốt mép. Đóng: vuốt ngược / bấm backdrop / bấm mục.
- Mobile: modal + backdrop. Tablet: standard drawer cố định hoặc rail.

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin drawer variant <số>` (hoặc `UniSkin drawer <số>`). Không kèm số → dùng biến thể đã lock cho drawer; lock không ghi drawer → variant 1. Chỉ đổi variant cho drawer, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | Trượt trái (mặc định) | Menu trượt từ cạnh trái, rộng tối đa 360dp và 80% màn, header avatar + tên + email, tối đa 7 mục/nhóm, mục active có primary + label đậm + nền pill nhạt — drawer chuẩn |
| 2 | Trượt phải | Như biến thể 1 nhưng trượt từ cạnh phải — dùng cho app RTL (tiếng Ả Rập/Hebrew) hoặc khi nút menu đặt ở phải |
| 3 | Mini chỉ icon (rail) | Drawer thu gọn chỉ còn cột icon (rộng 80), không có label; bấm icon thì mở rộng ra drawer đầy đủ — dùng cho tablet, tiết kiệm chiều ngang |

