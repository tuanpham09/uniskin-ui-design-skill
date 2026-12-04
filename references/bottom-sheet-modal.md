# Bottom Sheet + Modal — Style và khi nào dùng cái nào

Gọi: `UniSkin sheet`, `UniSkin modal`, `UniSkin dialog`, `UniSkin alert`.

## 1. Nguyên tắc chọn — continuation hay interruption?
- **Continuation (user vẫn đang làm việc dở):** dùng bottom sheet. Nội dung chính vẫn nhìn thấy phía sau, user có thể quay lại ngay.
- **Interruption (bắt user dừng lại quyết định):** dùng modal / dialog / alert. Nền mờ hẳn, không bấm được phía sau, phải chọn xong mới tiếp tục.
- Quy tắc: chọn loại nhẹ nhất đủ dùng. Modal nặng nhất, đừng dùng modal cho việc nhẹ.

## 2. Bottom Sheet — các style
| Style | Chiều cao | Khi nào dùng |
|---|---|---|
| Peek / collapsed | Chỉ hiện handle + tiêu đề, cao ~160 | Gợi ý còn nội dung phía dưới, VD chi tiết địa điểm trên bản đồ |
| Half | ~50% màn | Menu, lọc, form ngắn — dùng nhiều nhất |
| Expanded | Gần full màn | Nội dung dài, cuộn được, form dài |
| Full | Full màn | Lúc này nên cân nhắc thành màn mới thay vì sheet |

- **Detents (điểm dừng):** hidden → partial → expanded. Kéo handle lên thì mở rộng, kéo xuống thì đóng.
- **Modal sheet:** có scrim mờ, chặn tương tác phía sau. Dùng cho chia sẻ, chọn action, form ngắn, xác nhận.
- **Standard sheet:** không có scrim, màn sau vẫn bấm được. Dùng cho sheet cố định hỗ trợ màn chính, VD player nhạc, chi tiết bản đồ.
- **Expanding sheet:** bắt đầu collapsed rồi lớn dần khi cần — kết hợp cả hai loại trên.
- Trên tablet / web: sheet rộng tối đa 640, căn giữa, không full chiều ngang.
- Không mở sheet trong sheet. Không dùng sheet cho việc bắt buộc phải xong — lúc đó dùng modal không cho đóng.

## 3. Modal / Dialog / Alert — các style
| Loại | Khi nào dùng | Đóng bằng gì |
|---|---|---|
| Centered dialog | Desktop, hoặc mobile khi quyết định nghiêm trọng | Nút rõ, Escape (chỉ khi không phá hoại), không bấm scrim để đóng nếu là destructive |
| Full-screen modal | Form dài, tạo mới phức tạp trên mobile | Nút X / Back, có nút Lưu rõ |
| Alert | Không thể tiếp tục nếu không quyết định: xoá vĩnh viễn, huỷ việc chưa lưu, xác nhận mua | 1–2 nút, nút phá hoại chỉ đỏ chữ, không đỏ nền |
| Action sheet | Chọn 1 trong nhiều lựa chọn | Bấm 1 lựa chọn, bấm ngoài, vuốt xuống |

- **Không dùng dialog giữa màn trên mobile cho việc thường** — dialog giữa màn đặt nút ở chỗ ngón cái khó với nhất, nên đổi thành bottom sheet.
- Alert dùng sparingly: alert nào cũng hiện thì user sẽ tắt mà không đọc.
- Alert tối đa 2 field nhập ngắn, dài hơn thì thành form trong sheet.
- 2 nút thì đặt cạnh nhau, 3 nút trở lên thì xếp dọc.

## 4. Chuẩn chung cho cả họ overlay
- **Một shell chung:** cùng surface, cùng radius theo style đã lock, bóng đậm dần theo độ modal. Tooltip, popover, drawer, sheet, dialog là một họ, không phải 5 component riêng.
- Handle: rộng 32, cao 4, màu muted, luôn có ở sheet.
- Scrim: bấm vào thì đóng (trừ bước bắt buộc phải xong — lúc đó tắt cả scrim, Escape và handle).
- Focus: mở overlay thì focus vào trong overlay, Tab không thoát ra ngoài, đóng thì focus về nút đã mở nó.
- Motion: sheet trượt lên 250ms, dialog scale 90% → 100% + fade 200ms, đóng thì ngược lại. Tôn trọng Reduce Motion.
- Bàn phím: sheet có input thì đẩy lên theo bàn phím, không che field đang nhập.

## 5. Agent làm như thế nào
- `UniSkin sheet` → modal sheet half, theo style đã lock.
- `UniSkin sheet peek` / `half` / `expanded` → đúng chiều cao đó.
- `UniSkin modal` → dialog, desktop thì giữa màn, mobile thì tự đổi thành bottom sheet.
- `UniSkin alert` → alert 1–2 nút, destructive phải xác nhận.
- `UniSkin action-sheet` → sheet chọn action, tối đa 5 lựa chọn.
