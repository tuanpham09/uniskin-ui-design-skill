# Template: Bottom Sheet — `UniSkin sheet`

Quy chuẩn đầy đủ (style + modal): xem `references/bottom-sheet-modal.md`.

Gọi: `UniSkin sheet`, `UniSkin bottom-sheet`.

## Bố cục chung
1. Tay cầm (handle) ở giữa trên, rộng 32, cao 4, màu muted.
2. Tiêu đề + nút đóng X ở góc phải.
3. Nội dung: tối đa 5 lựa chọn, mỗi lựa chọn 1 dòng, icon Lucide + label, touch ≥ 48.
4. Nút chính (nếu có) full-width ở dưới, trong safe area.
5. Bấm ra ngoài / vuốt xuống thì đóng. Sheet không chiếm toàn màn trừ khi nội dung dài, lúc đó có nút thu lại.

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin sheet variant <số>` (hoặc `UniSkin sheet <số>`). Không kèm số → dùng biến thể đã lock cho bottom-sheet; lock không ghi bottom-sheet → variant 1. Chỉ đổi variant cho bottom-sheet, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | Nửa màn (mặc định) | Tay cầm ở giữa trên + tiêu đề + nút đóng X + nội dung tối đa 5 lựa chọn + nút chính full-width (nếu có) + bấm ra ngoài/vuốt xuống để đóng — bố cục chuẩn |
| 2 | Toàn màn | Sheet chiếm gần toàn màn (khi nội dung dài), có nút thu lại, cuộn được bên trong — dùng cho form dài, danh sách dài mở từ sheet |
| 3 | Mini (1–2 hành động) | Sheet nhỏ chỉ có 1–2 hành động (VD "Xoá / Huỷ"), không tiêu đề dài, không list — dùng cho xác nhận nhanh, menu tác vụ của 1 mục |

## Luật Global
- Sheet mở từ dưới lên, motion 250ms, tôn trọng Reduce Motion.
- Không mở sheet trong sheet. Cần thêm lớp thì đóng sheet cũ rồi mở màn mới.
- Nội dung trong sheet phải đọc được hết, không bị bàn phím che — bàn phím mở thì sheet đẩy lên theo.
