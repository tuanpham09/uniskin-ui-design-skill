# Skeleton Loading — Trạng thái đang tải (không màn trắng, không spinner quay)

Gọi: `UniSkin skeleton`.

## 1. Nguyên tắc — skeleton là "bóng" của màn thật
- Khi app đang loading, hiển thị skeleton **giống đúng bố cục màn thật sắp hiện**, không phải màn trắng, không phải spinner quay giữa màn.
- List sắp hiện → 3–5 dòng xám (mỗi dòng: khối tròn avatar + 2 dòng chữ xám).
- Card sắp hiện → khối xám đúng tỉ lệ ảnh + 2 dòng chữ xám dưới.
- Màn chi tiết → khối ảnh lớn + tiêu đề + 3–4 dòng chữ xám.
- Form sắp hiện → các ô nhập xám đúng số lượng field thật.
- Skeleton chỉ là hình dáng, không có chữ thật, không có số liệu thật — cấm ghi số / chữ bịa vào skeleton.

## 2. Màu — chỉ xám từ token
- Khối skeleton dùng màu `surface` (nền xám nhạt của token) hoặc `muted` pha nhạt; viền (nếu có) dùng `border`.
- **Cấm** dùng màu lạ ngoài token (xanh, hồng, tím...) cho skeleton — skeleton phải "lùi xuống", không được nổi bật hơn nội dung thật.
- Nền màn khi skeleton: `bg` như màn thật (trắng mặc định), không đổi nền.

## 3. Hiệu ứng — shimmer nhẹ hoặc pulse
- Mặc định: shimmer nhẹ — vệt sáng trượt qua khối, chu kỳ **1.2s**, chỉ 1 hướng (trái → phải), không nhấp nháy nhanh.
- Hoặc pulse: khối mờ dần / đậm dần, chu kỳ 1.2s.
- Chỉ chọn 1 hiệu ứng cho toàn app (ghi trong lock qua style), không mỗi màn một kiểu.
- **Tôn trọng Reduce Motion:** user bật Reduce Motion thì TẮT shimmer/pulse, skeleton đứng yên.

## 4. Thời gian — tối đa 3 giây
- Skeleton tối đa hiện **3 giây**. Sau 3 giây phải có 1 trong 2: nội dung thật, hoặc màn báo lỗi (kèm nút Thử lại).
- **Cấm** dùng skeleton che lỗi mạng: mạng lỗi thì báo lỗi rõ, không giữ skeleton quay mãi.
- **Cấm** skeleton cho màn chỉ có 1 nút hoặc 1 dòng chữ — màn nhỏ thì hiện luôn, không cần skeleton.
- Nếu dữ liệu về nhanh (< 300ms) thì KHÔNG hiện skeleton — hiện thẳng nội dung, tránh màn chớp tắt.

## 5. Số đo
- Khối skeleton bo góc = radius `card` của style đã lock; dòng chữ xám cao 12, cách nhau 8.
- Avatar tròn skeleton: 40×40; ảnh card skeleton: đúng tỉ lệ ảnh thật (VD 16:9).
- Khoảng cách giữa các khối skeleton = spacing `gap` của token (12), không tự chế số lẻ.

## 6. Agent làm như thế nào khi user gọi
- `UniSkin skeleton` → áp skeleton cho màn đang làm, đúng bố cục màn đó.
- `UniSkin skeleton list` / `card` / `detail` / `form` → skeleton theo dạng màn đó.
- Không tự thêm skeleton vào màn không cần (màn tĩnh, màn 1 nút).
- Chạy `UniSkin check` sau khi thêm skeleton: skeleton không được vi phạm contrast (nó không chứa chữ thật nên không đo chữ, nhưng không được dùng màu ngoài token).
