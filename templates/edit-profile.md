# Template: Edit Profile — `UniSkin edit-profile`

Gọi: `UniSkin edit-profile` hoặc `UniSkin profile edit`.

## Bố cục chung
1. Header: CHỈ nút Quay lại + tiêu đề "Sửa hồ sơ" — KHÔNG có nút Lưu ở header (chỉ 1 nút Lưu duy nhất, xem bước 5). Tiêu đề chào mừng tối đa 24.
2. Ảnh đại diện: vòng tròn lớn ở giữa, bấm vào thì đổi ảnh (chụp mới / chọn từ thư viện). Dưới ảnh ghi "Bấm để đổi ảnh".
3. Form, mỗi trường 1 dòng: Tên hiển thị, Số điện thoại, Email, Ngày sinh, Giới tính (picker). Touch ≥ 48.
4. Trường nào sai thì báo lỗi ngay dưới trường đó: icon + chữ đỏ, không chỉ đổi màu viền.
5. Nút Lưu: CHỈ 1 nút duy nhất — full-width ở đáy, chỉ bật khi có thay đổi. Lưu xong hiện toast "Đã lưu" trong 3 giây. Cấm thêm nút Lưu thứ hai ở header hay bất cứ đâu (mâu thuẫn đã sửa 01/12/2026: trước đây template ghi cả nút Lưu header lẫn nút Lưu đáy).

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin edit-profile variant <số>` (hoặc `UniSkin edit-profile <số>`). Không kèm số → dùng biến thể đã lock cho edit-profile; lock không ghi edit-profile → variant 1. Chỉ đổi variant cho edit-profile, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | Form 1 cột (mặc định) | Header chỉ có Quay lại + tiêu đề + avatar tròn ở giữa + form Tên / SĐT / Email / Ngày sinh / Giới tính + CHỈ 1 nút Lưu full-width ở đáy — bố cục chuẩn |
| 2 | Avatar lớn + form | Avatar chiếm nửa trên (ảnh lớn + nút đổi ảnh rõ), form xếp dưới gọn lại — dùng cho app mạng xã hội, hẹn hò, khi avatar là điểm nhấn |
| 3 | Sửa từng dòng (inline) | Không có form dài — mỗi trường là 1 dòng (label + giá trị), bấm vào dòng nào thì sửa ngay dòng đó (inline edit), lưu tự động từng dòng — dùng khi muốn sửa nhanh 1 trường, không muốn mở cả form |

## Luật Global
- Tối đa 6 trường / màn, quá thì tách thành màn riêng (ví dụ: đổi mật khẩu tách riêng).
- Không bắt user nhập lại trường đã đúng chỉ vì 1 trường sai.
- Ảnh đại diện là tuỳ chọn, không bắt buộc phải có mới lưu được.
- Lưu là hành động quan trọng: phải có phản hồi rõ (toast / tick), không im lặng.
