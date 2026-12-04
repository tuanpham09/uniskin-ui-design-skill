# Template: Form / Input — `UniSkin form` / `UniSkin input`

Gọi: `UniSkin form`, `UniSkin input`, `UniSkin search`. Dùng cho mọi màn nhập liệu thường gặp trên điện thoại.

## Các input chuẩn sẵn
- **Text:** label trên, input 48 cao, viền rõ, focus có outline ≥ 3:1, lỗi có icon + chữ đỏ đậm.
- **Search:** icon Search Lucide bên trái, placeholder chỉ là gợi ý, có nút xoá (X) khi đã nhập.
- **Password:** có hiện/ẩn, không tự clear khi lỗi.
- **Number / Phone:** keyboard số, định dạng tự động, không bắt nhập ký tự đặc biệt.
- **Date / Picker:** mở sheet từ dưới, nút Done rõ, không bắt cuộn dài.
- **Dropdown / Select:** mở sheet, mỗi lựa chọn touch ≥ 48, đã chọn có tick + chữ.
- **Textarea:** tự cao lên khi nhập nhiều, có đếm ký tự nếu giới hạn.

## Dropdown / Multi-Select / Radio / Checkbox — nhiều dạng style
Chi tiết đầy đủ: `references/form-controls.md`. Tóm tắt:
- **Dropdown (chọn 1):** dạng sheet (mobile, list dài ≥ 6), dạng menu thả (tablet/web, list ngắn ≤ 5), dạng search trong list (list rất dài ≥ 20, VD chọn tỉnh). Field cao 48, icon ChevronDown Lucide bên phải.
- **Multi-select (chọn nhiều):** dạng chip (≤ 8 lựa chọn, chọn nhanh), dạng list có tick (≥ 9 lựa chọn, header hiện "Đã chọn n" + nút Xong). Luôn hiện số đã chọn; giới hạn tối đa phải ghi rõ trước.
- **Radio (chọn 1, thấy hết):** dạng tròn chuẩn (2–5 lựa chọn), dạng card chọn (có mô tả/giá/icon riêng), dạng segmented (2–4 lựa chọn ngang hàng, chuyển nhanh).
- **Checkbox (độc lập từng cái):** dạng vuông chuẩn (đồng ý điều khoản), dạng switch (bật/tắt 1 tính năng, track 52×32), dạng card tick (chọn nhiều có hình/mô tả).
- **Agent tự chọn dạng theo ngữ cảnh** (số lựa chọn, có mô tả riêng không, bật/tắt hay chọn nhiều) theo 6 quy tắc ở `references/form-controls.md` §5 — **KHÔNG thêm vào Setup Wizard**, wizard chỉ chốt style + palette + font.
- Mọi control đủ 4 trạng thái: mặc định / đã chọn / vô hiệu / lỗi. Vô hiệu mờ 50% + ghi lý do; lỗi có icon + chữ đỏ dưới control.

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin form variant <số>` (hoặc `UniSkin form <số>`). Không kèm số → dùng biến thể đã lock cho form; lock không ghi form → variant 1. Chỉ đổi variant cho form, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | Một cột (mặc định) | Mọi field xếp dọc 1 cột, label luôn hiện, lỗi báo ngay dưới field, nút Submit full-width ở dưới — bố cục an toàn nhất cho mọi form mobile |
| 2 | Hai cột (tablet/desktop) | Field chia 2 cột khi màn rộng (VD Họ + Tên cùng hàng); mobile tự gộp thành 1 cột — dùng cho form dài trên tablet/web, ngắn hơn, đỡ cuộn |
| 3 | Từng bước (wizard) | Form dài chia thành từng bước có stepper + nút "Tiếp tục"/"Quay lại", mỗi bước tối đa 3–4 field, bước cuối có nút Submit — dùng cho form đăng ký dịch vụ, khảo sát dài |

## Luật Global cho mọi input
- Label luôn hiện, không dùng placeholder thay label.
- Placeholder màu phải đạt contrast tối thiểu, không dùng xám quá nhạt.
- Error: báo ngay dưới field, giữ lại dữ liệu đã nhập.
- Nút Submit chính full-width ở dưới, trong tầm ngón cái.
- Bàn phím mở không che nút chính và field đang nhập.
