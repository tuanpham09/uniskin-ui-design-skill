# Template: Skeleton Loading — `UniSkin skeleton`

Gọi: `UniSkin skeleton` hoặc `UniSkin skeleton list` / `card` / `detail` / `form`.

## Bố cục chung
1. Skeleton giống đúng bố cục màn thật sắp hiện — list thì 3–5 dòng xám, card thì khối xám đúng tỉ lệ ảnh + 2 dòng chữ, detail thì ảnh lớn + tiêu đề + 3–4 dòng chữ, form thì các ô nhập xám đúng số field thật.
2. Màu khối skeleton: `surface` (xám nhạt token) hoặc `muted` pha nhạt, viền dùng `border`. Không dùng màu lạ ngoài token.
3. Hiệu ứng: shimmer nhẹ 1.2s (trái → phải) hoặc pulse 1.2s, chỉ 1 kiểu cho toàn app. Reduce Motion thì tắt hiệu ứng, skeleton đứng yên.
4. Tối đa hiện 3 giây: sau đó phải có nội dung thật hoặc màn báo lỗi + nút Thử lại. Không skeleton cho màn chỉ có 1 nút; dữ liệu về nhanh (< 300ms) thì hiện thẳng nội dung, không skeleton.
5. Số đo: khối bo góc = radius `card` của style đã lock; dòng chữ xám cao 12, cách nhau 8; avatar tròn 40×40; khoảng cách giữa các khối = spacing `gap` (12).

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin skeleton variant <số>` (hoặc `UniSkin skeleton <số>`). Không kèm số → dùng biến thể đã lock cho skeleton; lock không ghi skeleton → variant 1. Chỉ đổi variant cho skeleton, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | List (mặc định) | 3–5 dòng xám (avatar tròn + 2 dòng chữ), shimmer/pulse 1.2s, tối đa hiện 3s — dùng khi đang tải danh sách |
| 2 | Card grid | Khối xám đúng tỉ lệ ảnh + 2 dòng chữ, xếp lưới 2 cột — dùng khi đang tải lưới sản phẩm/bài viết |
| 3 | Detail | Ảnh lớn xám + tiêu đề + 3–4 dòng chữ xám — dùng khi đang tải trang chi tiết 1 mục |

## Luật Global
- Skeleton không có chữ thật, không có số liệu thật — cấm ghi số / chữ bịa vào skeleton.
- Cấm dùng skeleton che lỗi mạng: lỗi mạng thì báo lỗi rõ, không giữ skeleton quay mãi.
- Skeleton phải "lùi xuống", không nổi bật hơn nội dung thật.
- 1 màn chỉ 1 kiểu skeleton, không trộn shimmer + pulse cùng lúc.
