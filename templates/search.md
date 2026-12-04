# Template: Search — `UniSkin search`

Gọi: `UniSkin search` hoặc `UniSkin search <style>`.

## Bố cục chung
1. Ô search ở trên: icon Search Lucide bên trái, placeholder là gợi ý, có nút X xoá khi đã nhập.
2. Gợi ý / lịch sử: tối đa 5 dòng, mỗi dòng icon Clock Lucide + chữ, bấm vào thì tìm luôn.
3. Kết quả: list dọc, mỗi dòng tiêu đề + mô tả phụ, highlight từ khớp bằng chữ đậm (không chỉ đổi màu).
4. Không có kết quả: hình + chữ "Không tìm thấy" + 1 gợi ý khác, không để màn trắng.
5. Đang tìm: skeleton / spinner nhỏ, không chặn nhập tiếp.

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin search variant <số>` (hoặc `UniSkin search <số>`). Không kèm số → dùng biến thể đã lock cho search; lock không ghi search → variant 1. Chỉ đổi variant cho search, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | Tìm + gợi ý (mặc định) | Ô search trên cùng + gợi ý/lịch sử tối đa 5 dòng + kết quả list dọc + empty state "Không tìm thấy" — tìm kiếm chuẩn |
| 2 | Tìm + bộ lọc chip | Thêm hàng chip bộ lọc (loại, giá, danh mục...) ngay dưới ô search; kết quả lọc theo chip đang chọn — dùng cho app mua sắm, danh bạ, thư viện, khi kết quả cần lọc nhanh |
| 3 | Tìm bằng giọng nói / ảnh | Ô search có thêm nút mic (tìm bằng giọng nói) + nút camera (tìm bằng ảnh); kết quả như biến thể 1 — dùng cho app mua sắm, dịch thuật, nhận diện, khi gõ chữ không tiện |

## Luật Global
- Tìm khi user gõ, debounce 300ms, không tìm lại khi chưa đổi từ khoá.
- Kết quả phải có label rõ, không chỉ dựa vào màu để phân biệt loại kết quả.
- Bàn phím mở không che kết quả đầu tiên.
