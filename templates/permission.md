# Template: Permission Priming — `UniSkin permission`

Gọi: `UniSkin permission`, `UniSkin permission notification`, `UniSkin permission location`, `UniSkin permission camera`.

## Bố cục chung (học từ Nibble, UNIQLO, HelloFresh)
1. Hình minh hoạ 1 ý: quyền này giúp gì cho user.
2. Tiêu đề: lợi ích, không phải tên quyền ("Nhận nhắc học lúc 8h tối" chứ không phải "Cho phép thông báo").
3. Mô tả 1 dòng: dùng khi nào, dữ liệu đi đâu.
4. Nút chính: "Cho phép" / "Bật thông báo" — bấm xong mới hiện hộp thoại hệ thống.
5. Nút phụ: "Để sau" — luôn có, không ép buộc. User từ chối thì app vẫn dùng được, chỉ thiếu tính năng đó.

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin permission variant <số>` (hoặc `UniSkin permission <số>`). Không kèm số → dùng biến thể đã lock cho permission; lock không ghi permission → variant 1. Chỉ đổi variant cho permission, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | Xin 1 quyền (mặc định) | Hình minh hoạ 1 ý + tiêu đề lợi ích + mô tả 1 dòng + nút chính "Cho phép" + nút phụ "Để sau" luôn có — xin đúng lúc user sắp dùng tính năng |
| 2 | Xin nhiều quyền gộp | Checklist các quyền cần xin (thông báo, vị trí, camera...), mỗi dòng icon + lợi ích + switch/bật riêng, nút "Bật tất cả" + "Để sau" — dùng khi onboarding cần xin 2–3 quyền cùng lúc, cho user tự chọn từng cái |
| 3 | Xin trong ngữ cảnh (inline) | Không có màn riêng — lời xin quyền nằm ngay trong màn tính năng (VD banner nhỏ trên màn chụp ảnh: "Cho phép dùng camera để chụp?") — dùng khi muốn xin quyền nhẹ nhàng, không chặn luồng dùng app |

## Luật Global
- Chỉ xin quyền khi user sắp dùng tính năng đó, không xin dồn 3 quyền lúc mở app.
- Không xin quyền trước khi user thấy giá trị của app.
- Từ chối 1 lần thì không hỏi lại ngay màn sau; hỏi lại khi user tự bấm vào tính năng đó.
