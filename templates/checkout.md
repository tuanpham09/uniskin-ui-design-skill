# Template: Checkout — `UniSkin checkout`

Gọi: `UniSkin checkout` hoặc `UniSkin checkout <style>`.

## Bố cục chung (1 màn = 1 bước, không nhồi 3 bước vào 1 màn)
1. Tóm tắt đơn: 3 dòng tối đa — sản phẩm, số lượng, tổng tiền to rõ.
2. Thông tin giao hàng / thanh toán: mỗi field có label luôn hiện, lỗi báo ngay dưới field.
3. Mã giảm giá: 1 ô + nút Áp dụng, báo rõ giảm bao nhiêu, không giấu phí.
4. Tổng tiền cuối: phí ship + thuế + giảm giá, mỗi dòng 1 số, tổng cuối đậm nhất.
5. Nút chính: "Thanh toán" + tổng tiền trong nút, VD "Thanh toán 250.000đ". Nút disabled cho tới khi đủ thông tin.

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin checkout variant <số>` (hoặc `UniSkin checkout <số>`). Không kèm số → dùng biến thể đã lock cho checkout; lock không ghi checkout → variant 1. Chỉ đổi variant cho checkout, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | Một trang (mặc định) | Tóm tắt đơn (≤ 3 dòng) + thông tin giao hàng/thanh toán + mã giảm giá + tổng tiền cuối + nút "Thanh toán <tổng tiền>" — checkout ngắn, 1 màn xong |
| 2 | Từng bước | Chia 3 bước: 1 Giỏ hàng → 2 Giao hàng → 3 Thanh toán; thanh tiến độ + nút "Tiếp tục" từng bước — dùng cho checkout dài, nhiều thông tin, đỡ ngợp hơn 1 trang |
| 3 | Thanh toán nhanh | Nút ví (Apple Pay / Google Pay / MoMo) đặt lên trước, to và rõ; form thẻ/giao hàng thu gọn phía dưới — dùng khi phần lớn user thanh toán bằng ví, nhanh nhất |

## Luật Global
- Không thêm phí bất ngờ ở bước cuối. Tổng tiền ở nút phải bằng tổng tiền ở tóm tắt.
- Không bắt tạo tài khoản trước khi thanh toán — cho checkout khách, tạo tài khoản để sau.
- Lỗi thanh toán phải nói rõ lý do + cách sửa, có nút thử lại.
