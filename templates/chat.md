# Template: Chat — `UniSkin chat`

Gọi: `UniSkin chat` hoặc `UniSkin chat <style>`. Mặc định `clean`.

## Bố cục chung
1. Header: avatar + tên + trạng thái online (có chữ, không chỉ chấm xanh) + nút gọi / thêm.
2. List tin nhắn: bong bóng của mình (primary) vs của đối phương (surface), text trong bong bóng phải đạt contrast với nền bong bóng — trắng trên primary đậm, đen trên surface nhạt.
3. Thời gian + trạng thái đã xem, chữ nhỏ nhưng vẫn ≥ 4.5:1 với nền.
4. Input ở dưới: text field + nút gửi (icon Send Lucide), nút gửi luôn trong tầm ngón cái, bàn phím mở không che input.
5. Hỗ trợ: gửi ảnh, voice, sticker — mỗi cái 1 nút rõ, không giấu sau 2 lớp menu.

## Biến thể — chọn 1 để áp dụng (user chốt 01/12/2026 ~00:52, OPT-IN từng màn)
Gọi `UniSkin chat variant <số>` (hoặc `UniSkin chat <số>`). Không kèm số → dùng biến thể đã lock cho chat; lock không ghi chat → variant 1. Chỉ đổi variant cho chat, không chạm màn khác. Chi tiết: `references/variants.md`.

| Số | Tên biến thể | Bố cục |
|---|---|---|
| 1 | Bong bóng (mặc định) | Header avatar + tên + trạng thái online, list tin nhắn dạng bong bóng (mình: primary, đối phương: surface), input + nút gửi ở dưới |
| 2 | Danh sách cuộc trò chuyện | List các cuộc trò chuyện (avatar + tên + tin nhắn cuối + giờ + badge chưa đọc), bấm 1 dòng mới vào màn bong bóng |
| 3 | Chia đôi (tablet/desktop) | Danh sách cuộc trò chuyện ở cột trái + bong bóng chat ở cột phải cùng 1 màn; mobile tự gộp thành biến thể 1 + 2 — dùng khi màn rộng, xem list và chat cùng lúc |

## Luật Global
- Bong bóng không quá dài, tối đa 70% chiều rộng màn.
- Tin nhắn lỗi / chưa gửi phải báo rõ bằng icon + chữ, có nút gửi lại.
- Không dùng màu làm tín hiệu duy nhất cho đã đọc / chưa đọc.
- Motion khi gửi ≤ 200ms, không hiệu ứng nảy dài.
