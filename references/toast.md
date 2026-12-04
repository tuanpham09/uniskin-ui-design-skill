# Toast / Thông báo — Quy chuẩn

Gọi: `UniSkin toast`, `UniSkin toast success`, `UniSkin toast error`.

"Toast" ở đây là thông báo nhỏ hiện rồi tự mất, không phải màn hình. Đừng nhầm với Toast UI khác.

## 1. Chuẩn chung
- 1 lúc tối đa 1 toast. Toast mới tới thì thay toast cũ, không xếp chồng 3–4 cái.
- Vị trí: trên mobile dính đáy, trên bottom nav 16, cách 2 mép 16. Trên tablet / web có thể đặt góc phải dưới.
- Hiện 3 giây rồi tự mất, có thanh thời gian mỏng nếu quá 3 giây. User vuốt sang ngang thì đóng ngay.
- Nội dung: 1 dòng ngắn, tối đa 2 dòng. Ghi rõ đã xảy ra gì, không ghi chung chung "Thành công".
- Có nút hành động (nếu cần): 1 nút duy nhất, VD "Hoàn tác", chữ đậm, màu primary.
- Icon: 1 icon Lucide duy nhất bên trái, size 20. Success = Check, Error = Alert, Info = Info, Warning = AlertTriangle. Cấm emoji.
- Màu: nền surface đậm / đen, chữ trắng, contrast ≥ 4.5:1. Không chỉ dựa vào màu để phân biệt loại — phải có icon + chữ khác nhau.
- Motion: trượt lên từ dưới 250ms, mất thì fade 200ms. Tôn trọng Reduce Motion.

## 2. Các loại toast
| Loại | Icon | Khi nào dùng |
|---|---|---|
| Success | Check | Lưu xong, gửi xong, đăng nhập xong |
| Error | AlertCircle | Lưu lỗi, mạng lỗi, sai mật khẩu — phải nói rõ cách sửa |
| Info | Info | Đã copy link, đã cập nhật, nhắc nhẹ |
| Warning | AlertTriangle | Sắp hết hạn, chưa lưu, cần chú ý |

- Error không tự mất sau 3 giây nếu user chưa đọc — để nút đóng X, hoặc giữ tới khi user bấm.
- Không dùng toast cho lỗi nghiêm trọng cần user quyết định — dùng Dialog / Alert thay.
- Không dùng toast để quảng cáo, không dùng toast để xin quyền.

## 3. Snackbar khác toast như thế nào
- Snackbar: giống toast nhưng có nút hành động rõ, VD "Đã xoá — Hoàn tác". Dùng khi action có thể undo.
- Toast thuần: chỉ báo, không có nút, tự mất.
- Agent chọn đúng loại: có undo thì snackbar, không thì toast.

## 4. Agent làm như thế nào khi user gọi
- `UniSkin toast success "Đã lưu"` → toast success 3 giây.
- `UniSkin toast error "Mất mạng, thử lại"` → toast error, có nút Thử lại.
- `UniSkin toast top` / `toast bottom` / `toast left` / `toast right` → đổi hướng xuất hiện cho toàn app, ghi vào lock `components.toast` (mặc định `bottom`), rồi chạy `generate_tokens.py` + `UniSkin check` (C15).
- Không tự thêm toast vào màn đã có dialog lỗi — 1 lỗi chỉ báo 1 lần, 1 chỗ.

## 5. Hướng xuất hiện + hiệu ứng (chốt 30/11/2026)
**Chọn sẵn trong lock `components.toast` (user chốt 01/12/2026 ~00:54) — mặc định `bottom`.** Cờ setup: `--toast bottom|top|left|right`; lệnh: `UniSkin toast top|bottom|left|right`. `fade` / `scale` là hiệu ứng (không phải hướng), agent tự chọn theo style đã lock, không nằm trong lock. Kiểm tra: C15.

Mỗi thông báo chỉ có 1 hướng vào, và hướng ra phải giống hướng vào (vào từ dưới thì ra về dưới, vào từ trên thì ra về trên). Không vào 1 hướng, ra 1 hướng khác.

| Style gọi | Hướng vào | Khi nào dùng | Hiệu ứng |
|---|---|---|---|
| `toast bottom` (mặc định mobile) | Từ dưới lên | Toast / snackbar thường, đã lưu, đã copy | Trượt lên 250ms, spring nhẹ, dừng đúng vị trí |
| `toast top` | Từ trên xuống | Cảnh báo hệ thống, mất mạng, cập nhật quan trọng | Trượt xuống 250ms, có nền mờ nhẹ sau lưng nếu quan trọng |
| `toast left` | Từ trái sang phải | Tablet / web, thông báo ở góc trái | Trượt ngang 250ms |
| `toast right` | Từ phải sang trái | Tablet / web, thông báo ở góc phải dưới | Trượt ngang 250ms |
| `toast fade` | Mờ dần tại chỗ | Thông báo nhẹ, không muốn che nội dung | Fade 200ms, không trượt |
| `toast scale` | Nhỏ → to tại chỗ | Thông báo giữa màn, xác nhận quan trọng | Scale 90% → 100% trong 200ms |

- Khoảng trượt: 16–24, không trượt quá xa (không bay từ nửa màn).
- Thời gian: vào 200–250ms, ra 200ms. Tổng 1 thông báo không quá 300ms hiệu ứng.
- Hiệu ứng theo style đã lock: clean = fade/slide mượt, bold = spring nảy nhẹ, soft = slide-up mềm, editorial = fade 300ms, pro = fade/slide 150ms nhanh gọn.
- Khi có 2 toast liên tiếp: toast cũ ra hết rồi toast mới mới vào, không chồng lên nhau, không đổi hướng giữa chừng.
- Tôn trọng Reduce Motion: tắt hết trượt / scale / spring, chỉ fade 100ms tại chỗ.
- Trên mobile chỉ dùng `bottom` và `top`. `left` / `right` chỉ dùng cho tablet / web, vì màn mobile hẹp, trượt ngang dễ che nội dung.
- Bấm vào toast thì đi tới màn liên quan (nếu có), vuốt theo hướng ngược lại thì đóng ngay.
