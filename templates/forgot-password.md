# Template: Forgot Password — `UniSkin forgot-password`

Gọi: `UniSkin forgot-password` hoặc `UniSkin forgot-password <style>`. Mặc định `clean`. Cùng style + cùng luật với Login (`templates/login.md`).

## Luật Global áp cho màn Quên mật khẩu (không được phá)
- 1 màn = 1 việc: gửi link đặt lại mật khẩu. Không nhồi đăng ký / đăng nhập vào cùng màn.
- Touch target ≥ 44/48, nút chính trong tầm ngón cái, full-width ở dưới.
- Contrast: text ≥ 4.5:1, placeholder không thay cho label (label luôn hiện trên input).
- Input: chỉ 1 ô email, có trạng thái error kèm icon + chữ (không chỉ đỏ).
- Không dùng emoji làm icon. Chỉ Lucide: Mail, ArrowLeft, CheckCircle2, Send.
- Motion ≤ 300ms. Gửi xong đổi sang trạng thái success ngay, không hiệu ứng dài.
- Hỗ trợ autofill email, keyboard type email, Enter = gửi.

## Bố cục chung (cùng nội dung cho cả 8 style)
1. Nút Back (trái, trên cùng) → quay lại `UniSkin login`
2. Tiêu đề: "Quên mật khẩu?" + mô tả 1 dòng: "Nhập email đã đăng ký, chúng tôi sẽ gửi link đặt lại mật khẩu."
3. Input Email (label luôn hiện)
4. Nút chính: Gửi link đặt lại
5. Trạng thái success (sau khi gửi): icon CheckCircle2 + "Đã gửi link tới email của bạn" + nút "Gửi lại" (chờ 60s mới bấm lại được)
6. Dòng cuối: "Nhớ mật khẩu rồi? Đăng nhập" → `UniSkin login`

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin forgot-password variant <số>` (hoặc `UniSkin forgot-password <số>`). Không kèm số → dùng biến thể đã lock cho forgot-password; lock không ghi forgot-password → variant 1. Chỉ đổi variant cho forgot-password, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | Gửi link qua email (mặc định) | Nút Back + tiêu đề "Quên mật khẩu?" + 1 ô email + nút "Gửi link đặt lại" + trạng thái success (icon Check + nút "Gửi lại" sau 60s) — cách chuẩn nhất |
| 2 | Mã OTP qua SMS | Nhập số điện thoại → gửi mã OTP 6 ô → nhập mã → đặt mật khẩu mới ngay trong màn — dùng cho app đã có SĐT user, muốn khôi phục nhanh không cần mở email |
| 3 | Xác minh 2 lớp | Nhập email → nhận mã OTP qua email → nhập mã → đặt mật khẩu mới — dùng cho app cần bảo mật cao (tài chính, sức khoẻ), chậm hơn nhưng an toàn hơn |

## Trạng thái lỗi
- Email trống / sai định dạng → báo lỗi ngay dưới field, kèm icon + chữ: "Email chưa đúng định dạng." Không mất dữ liệu đã nhập.
- Email chưa đăng ký → báo lỗi chung, không tiết lộ tài khoản có tồn tại hay không: "Nếu email này đã đăng ký, link sẽ được gửi tới bạn."
- Gửi thất bại (mất mạng) → toast error + nút "Thử lại", không reset form.

## Khác nhau theo style (chỉ đổi style, không đổi nội dung)
- `clean`: card trắng, input viền nhẹ, nút full-width xanh primary (token), radius 12.
- `bold`: nút to bo tròn 999, input nền vàng nhạt, primary của bold (token).
- `soft`: card kính mờ, input pill, nút floating pill primary của soft (token), radius 24.
- `editorial`: tiêu đề serif lớn, input underline, nút đen (token), radius 4, gần như không bóng.
- `pro`: input compact, nút navy của pro (token), radius 8.

## Checklist trước khi giao màn Quên mật khẩu
- [ ] 375px không tràn, bàn phím mở không che nút gửi
- [ ] Email sai định dạng → báo lỗi rõ, không mất dữ liệu đã nhập
- [ ] Gửi xong → trạng thái success rõ, có đếm ngược gửi lại
- [ ] Contrast tất cả text ≥ 4.5:1
- [ ] Đổi style qua `UniSkin forgot-password <style>` là đổi đủ màu + layout + nút
