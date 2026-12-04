# Template: Register — `UniSkin register`

Gọi: `UniSkin register` hoặc `UniSkin register <style>`. Mặc định `clean`.

## Bố cục chung
1. Tiêu đề: "Tạo tài khoản" + 1 dòng mô tả
2. Input: Tên hiển thị, Email, Mật khẩu, Nhập lại mật khẩu
3. Checkbox đồng ý điều khoản (chữ ≥ 4.5:1, ô tick ≥ 44px vùng chạm)
4. Nút chính: Đăng ký
5. Divider "hoặc tiếp tục với" + Google / Apple
6. Dòng cuối: "Đã có tài khoản? Đăng nhập" → `UniSkin login`

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin register variant <số>` (hoặc `UniSkin register <số>`). Không kèm số → dùng biến thể đã lock cho register; lock không ghi register → variant 1. Chỉ đổi variant cho register, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | Form giữa màn (mặc định) | Tiêu đề "Tạo tài khoản" + form Tên / Email / Mật khẩu / Nhập lại mật khẩu + checkbox điều khoản + nút Đăng ký full-width + divider social — đăng ký 1 màn duy nhất |
| 2 | Từng bước (stepper) | Chia 3 bước: 1 Tài khoản (email + mật khẩu) → 2 Hồ sơ (tên + avatar) → 3 Xác nhận; thanh tiến độ + nút "Tiếp tục" từng bước, quay lại được bước trước — dùng khi form đăng ký dài |
| 3 | Social nổi bật | Nút Google/Apple lên trước, to và rõ; form đăng ký thu gọn phía dưới (chỉ email + mật khẩu) — dùng khi muốn user đăng ký nhanh nhất bằng tài khoản sẵn có |

## Luật Global
- Mỗi input có label luôn hiện, không dùng placeholder thay label. Lỗi từng field báo ngay dưới field đó, kèm icon + chữ.
- Mật khẩu có meter mạnh/yếu + nút hiện/ẩn. Không bắt quá phức tạp ở bước đầu.
- Nút Đăng ký disabled cho tới khi đủ điều kiện thì phải nhìn rõ là disabled (không chỉ mờ màu).
- 1 màn chỉ làm đăng ký, không nhồi thêm onboarding.
