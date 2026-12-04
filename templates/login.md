# Template: Login — `UniSkin login`

Gọi: `UniSkin login` hoặc `UniSkin login <style>` — VD `UniSkin login clean`, `UniSkin login soft`.
Không ghi style → dùng style hiện tại, mặc định `clean`.

## Luật Global áp cho màn Login (không được phá)
- 1 màn = 1 việc: đăng nhập. Không nhồi đăng ký / quảng cáo / onboarding vào cùng màn.
- Touch target ≥ 44/48, nút Login chính trong tầm ngón cái, full-width ở dưới.
- Contrast: text ≥ 4.5:1, placeholder không thay cho label (label luôn hiện trên input).
- Input: email + password, có hiện/ẩn mật khẩu, có trạng thái error kèm icon + chữ (không chỉ đỏ).
- Không dùng emoji làm icon. Chỉ Lucide: Mail, Lock, Eye / EyeOff.
- Motion ≤ 300ms. Lỗi thì rung nhẹ / hiện ngay, không hiệu ứng dài.
- Hỗ trợ autofill, keyboard type email, Enter = đăng nhập.

## Bố cục chung (cùng nội dung cho cả 8 style)
1. Logo / tên app (trên cùng)
2. Tiêu đề: "Chào mừng trở lại" + mô tả 1 dòng
3. Input Email
4. Input Mật khẩu + link "Quên mật khẩu?" ở phải
5. Nút chính: Đăng nhập
6. Divider "hoặc tiếp tục với" + nút Google / Apple (tuỳ app)
7. Dòng cuối: "Chưa có tài khoản? Đăng ký" → `UniSkin register`

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin login variant <số>` (hoặc `UniSkin login <số>`). Không kèm số → dùng biến thể đã lock cho login; lock không ghi login → variant 1. Chỉ đổi variant cho login, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | Form giữa màn (mặc định) | Logo + tiêu đề "Chào mừng trở lại" trên cùng, form email/mật khẩu ở giữa, nút Đăng nhập full-width ở dưới, divider "hoặc tiếp tục với" + nút Google/Apple, dòng cuối "Chưa có tài khoản? Đăng ký" |
| 2 | Logo lớn + form dưới | Logo/hero lớn chiếm nửa trên, tiêu đề + form email/mật khẩu + nút Đăng nhập ở nửa dưới |
| 3 | Chia đôi hình + form | Nửa trên là panel hình (ô logo mờ viền trắng, vòng tròn trang trí mờ, tiêu đề căn giữa), form nằm trong thẻ trắng gối lên mép panel |
| 4 | SĐT / OTP | Nhập số điện thoại → gửi mã OTP 6 ô → xác nhận; không có mật khẩu |
| 5 | Social login nổi bật | Nút Google/Apple đặt lên trước, to và rõ, form email/mật khẩu thu gọn phía dưới |
| 6 | Mascot (chỉ khi mascot bật) | Như biến thể 1, thêm mascot mờ ở vị trí đã chọn (lớp dưới cùng, chữ/form đè lên trên, không che nút Đăng nhập hay ô nhập) |
| 7 | Illustration Split (mẫu ASANA teal) | Panel minh họa phẳng ~55% trên, card form trắng bo 24 gối lên mép panel ~24; social Apple/Google 2 nút ngang. **ẢNH LÀ ẢNH: panel là ảnh illustration thật (do user cung cấp / nguồn có bản quyền) — CẤM vẽ lại bằng CSS/SVG.** Không có ảnh thật thì placeholder rõ ràng + ghi chú cần ảnh. Nút teal đậm lên cho đủ contrast (teal sáng của mẫu chỉ 2.61:1 — FAIL) |
| 8 | Wave (mẫu coral wave) | Nền sóng màu ~45% trên, form trắng bo theo đường sóng; input chỉ gạch dưới 1px; nút chính bo 8. **ẢNH LÀ ẢNH: mảng sóng là ảnh nền/pattern sóng thật — CẤM vẽ sóng giả bằng CSS/SVG.** Không có ảnh thật thì mảng màu trơn + bo cong theo token. Nút san hô đậm lên cho đủ contrast (san hô sáng của mẫu chỉ 2.38:1 — FAIL) |
| 9 | Minimal Mono (mẫu đen trắng) | Nền xám nhạt phẳng, xếp dọc căn giữa, social trắng bo tròn, nút chính đen duy nhất; nút chuẩn hoá lên 56 (mẫu đo được chỉ ~42–48pt) |
| 10 | Segmented Card (mẫu blue gradient) | Nền gradient xanh đậm, card trắng bo 32 gối lên ~70% chiều cao, segmented Login/Register ở đầu card; nút xanh đạt contrast 5.52:1 ngay từ gốc. **Gradient code được — CẤM thêm họa tiết vẽ (bánh răng, vòng tròn, vân) bằng CSS/SVG.** |
| 11 | Editorial Image (mẫu Legal AI) | Ảnh thật toàn màn ~60% trên (cấm ảnh AI generic), tiêu đề serif 28 semibold, nút đen full-width bo 28; tiêu đề 28 là ngoại lệ editorial. **ẢNH LÀ ẢNH: ảnh là photo thật (tượng công lý) — CẤM vẽ lại bằng CSS/SVG; không có ảnh thật thì mảng màu trơn + serif, không chèn ảnh AI.** |

Chi tiết đo thật từng mẫu (màu, tỉ lệ, contrast, xung đột): `references/reference-analysis-login.md`.

## Số đo chuẩn rút từ 5 mẫu tham khảo (Tuấn chốt 01/12/2026 ~01:03)
- Padding ngang màn/form: **24**. Input cao: **56**. Gap dọc giữa các field: **16**.
- Nút chính cao: **56**. Nút social cao: **48**. Bo góc card form gối lên panel: **24–32**, overlap ~24.
- Panel hình / nền màu: **45–55%** chiều cao màn. Tiêu đề màn: **24** (editorial serif: 28).
- Contrast nút màu: **≥ 4.5:1 đo thật** — mẫu ASANA teal (2.61:1) và coral wave (2.38:1) FAIL gốc nên phải đậm màu nút khi áp dụng (xem phân tích §7).
- Xung đột đã chốt: (1) nút mẫu C chỉ ~42–48pt → chuẩn hoá lên 56; (2) input gạch dưới 1px của mẫu Wave giữ được nhưng focus phải có indicator 2px + label luôn hiện; (3) tiêu đề editorial 28 là ngoại lệ, trần hero 24 không áp cho style này.

## Khác nhau theo style (chỉ đổi style, không đổi nội dung)
- `clean`: card trắng, input viền nhẹ, nút full-width xanh primary (token), radius 12.
- `bold`: nút to bo tròn 999, hero lệch, input nền vàng nhạt, primary của bold (token).
- `soft`: card kính mờ, input pill, nút floating pill tím primary của soft (token), radius 24.
- `editorial`: tiêu đề serif lớn, input underline, nút đen (token), radius 4, gần như không bóng.
- `pro`: 2 cột trên tablet, input compact, nút navy của pro (token) ở header, radius 8.

## Checklist trước khi giao màn Login
- [ ] 375px không tràn, bàn phím mở không che nút Login
- [ ] Email sai định dạng → báo lỗi rõ, không mất dữ liệu đã nhập
- [ ] Mật khẩu sai → báo lỗi, có nút hiện mật khẩu
- [ ] Contrast tất cả text ≥ 4.5:1 (đã kiểm trong `references/color-system.md`)
- [ ] Đổi style qua `UniSkin login <style>` là đổi đủ màu + layout + nút
