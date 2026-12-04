# Template: Detail — `UniSkin detail`

Gọi: `UniSkin detail` hoặc `UniSkin detail <style>` — VD `UniSkin detail clean`. Không ghi style → dùng style hiện tại, mặc định `clean`.

## Luật Global áp cho màn Detail (không được phá)
- 1 màn = 1 việc: xem chi tiết 1 mục (sản phẩm, bài viết, hồ sơ). Không nhồi thêm mua hàng / bình luận / màn khác vào cùng màn.
- Touch target ≥ 44/48, nút hành động chính trong tầm ngón cái, full-width ở dưới.
- Contrast: text ≥ 4.5:1, giá / số liệu quan trọng không chỉ dựa vào màu.
- Không dùng emoji làm icon. Chỉ Lucide: ArrowLeft, Share2, Heart, ShoppingCart, Star.
- Motion ≤ 300ms. Chuyển từ list sang detail dùng container transform (300–500ms) để user biết đang đi sâu vào đâu.
- Ảnh / tiêu đề không bị che bởi nút, không tràn ngang ở 375px.

## Bố cục chung (cùng nội dung cho cả 8 style)
1. Top app bar: nút Back (trái) + nút Share / Yêu thích (phải)
2. Ảnh lớn của mục (tỉ lệ 4:3, bo theo radius của style)
3. Tiêu đề (title 28, tối đa 2 dòng) + 1 dòng mô tả ngắn
4. Hàng giá / số liệu: giá chính (button 16, đậm) + giá cũ gạch ngang nếu có
5. Phần mô tả chi tiết (body 17, line-height 1.5)
6. Nút chính: hành động chính của mục (VD "Thêm vào giỏ") — full-width ở dưới
7. Link phụ: "Xem thêm" / "Quay lại danh sách" → màn home

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin detail variant <số>` (hoặc `UniSkin detail <số>`). Không kèm số → dùng biến thể đã lock cho detail; lock không ghi detail → variant 1. Chỉ đổi variant cho detail, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | Ảnh lớn + nội dung dưới (mặc định) | Top bar (Back + Share/Yêu thích) + ảnh lớn 4:3 + tiêu đề + hàng giá/số liệu + mô tả chi tiết + nút chính full-width ở dưới — bố cục chuẩn của trang chi tiết |
| 2 | Hai cột (tablet/desktop) | Ảnh ở cột trái, tiêu đề + giá + mô tả + nút chính ở cột phải; mobile tự gộp thành biến thể 1 — dùng khi màn rộng, tận dụng chiều ngang |
| 3 | Gallery + card gối | Ảnh gallery cuộn ngang (nhiều ảnh), card nội dung trắng gối lên mép ảnh, tiêu đề + giá + nút chính trong card — dùng cho sản phẩm/bài viết có nhiều ảnh, muốn cảm giác "tạp chí" |

## Khác nhau theo style (chỉ đổi style, không đổi nội dung)
- `clean`: card trắng, ảnh bo 12, nút full-width xanh primary (token), radius 12.
- `bold`: nút to bo tròn 999, tiêu đề lệch trái lớn, primary của bold (token).
- `soft`: card kính mờ, ảnh bo 24, nút floating pill primary của soft (token).
- `editorial`: tiêu đề serif lớn, ảnh lớn full-bleed, nút đen (token), radius 4, gần như không bóng.
- `pro`: 2 cột trên tablet (ảnh trái, nội dung phải), nút navy của pro (token) ở header, radius 8.

## Checklist trước khi giao màn Detail
- [ ] 375px không tràn, ảnh không che tiêu đề / nút chính
- [ ] Back quay lại đúng màn list đã mở, không về home
- [ ] Giá / số liệu đọc rõ, contrast ≥ 4.5:1
- [ ] Đổi style qua `UniSkin detail <style>` là đổi đủ màu + layout + nút
