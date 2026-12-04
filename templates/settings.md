# Template: Settings / Profile — `UniSkin settings`

Gọi: `UniSkin settings` hoặc `UniSkin profile`.

## Bố cục chung
1. Header: avatar + tên + email, bấm vào thì sửa profile.
2. Nhóm cài đặt, mỗi nhóm có tiêu đề nhỏ: Tài khoản, Thông báo, Giao diện, Hỗ trợ.
3. Mỗi dòng: icon Lucide + label + giá trị hiện tại / switch / mũi tên phải. Touch ≥ 48.
4. Switch: chỉ dùng cho bật/tắt, trạng thái phải nhìn rõ cả khi tắt (không chỉ đổi màu).
5. Dòng nguy hiểm (Đăng xuất, Xoá tài khoản): để cuối cùng, màu error, phải xác nhận 2 bước, không đặt gần nút thường.


## Luật Global
- Tối đa 7 dòng / nhóm, quá thì tách nhóm mới.
- Thay đổi cài đặt phải lưu ngay, có phản hồi (toast / tick), không cần nút Lưu riêng trừ form dài.
- Xoá tài khoản không được giấu, không bắt user nhắn hỗ trợ mới xoá được.

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin settings variant <số>` (hoặc `UniSkin settings <số>`). Không kèm số → dùng biến thể đã lock cho settings; lock không ghi settings → variant 1. Chỉ đổi variant cho settings, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | Nhóm cài đặt chuẩn (mặc định) | Header avatar + tên + email, các nhóm cài đặt (Tài khoản, Thông báo, Giao diện, Hỗ trợ), mỗi dòng icon + label + giá trị/switch/mũi tên, dòng nguy hiểm (Đăng xuất, Xoá tài khoản) cuối cùng — bố cục chuẩn |
| 2 | List phẳng (không nhóm) | Mọi cài đặt xếp 1 list dọc dài, không chia nhóm, thứ tự theo tần suất dùng (dùng nhiều lên trước) — dùng cho app ít cài đặt (≤ 10 dòng), gọn hơn chia nhóm |
| 3 | Có thanh tìm kiếm | Thêm ô tìm kiếm trên cùng (tìm nhanh 1 cài đặt), dưới là các nhóm như biến thể 1 — dùng cho app nhiều cài đặt, user không phải nhớ cài đặt nằm nhóm nào |

