# Custom Colors — User tự chọn 6 màu (user chốt 01/12/2026 ~00:08)

Gọi: `UniSkin custom`, ví dụ: `UniSkin custom text=... background=... border=... button=... primary=... secondary=...`
(không cần nhớ thứ tự; thiếu màu nào thì lấy theo palette/style đang lock).

## 1. Custom là gì — lớp đè lên palette, không thay palette gốc
- Palette + style đã lock vẫn là gốc. Custom chỉ là **lớp đè**: user thích màu nào thì
  đổi màu đó, các màu còn lại giữ nguyên theo palette/style.
- Custom ghi vào lock ở trường `custom` (xem §5), đồng thời agent **ghi đè luôn vào
  `tokens.colors`** để `scripts/generate_tokens.py` sinh token 4 platform đúng màu custom.
- Đổi palette/style sau khi đã custom thì custom **vẫn giữ** (vì custom là ý riêng của
  user, cao hơn palette). Muốn về lại palette gốc: `UniSkin custom reset`.
- Wizard có sẵn 6 ô chọn màu (tùy chọn, ở cuối wizard sau phần font); user rành vẫn gõ
  lệnh tay được.

## 2. 6 màu là gì — mỗi màu dùng ở đâu
| Màu | Dùng ở đâu | Ghi chú |
|---|---|---|
| `text` | Chữ chính toàn app (tiêu đề, nội dung, label) | Ghi đè `colors.text` |
| `background` | Nền màn hình | Ghi đè `colors.bg` + trường `background.color`; tôn trọng công tắc nền màu: nếu user chưa bật `bg=color` thì custom background chỉ có hiệu lực khi đi kèm `bg=color` |
| `border` | Viền card, viền ô nhập, đường chia | Ghi đè màu viền trong token (mặc định lấy theo palette) |
| `button` | Nền nút chính (CTA) | Ghi đè nền nút; chữ trên nút luôn là trắng |
| `primary` | Màu nhấn chính: link, tab active, trạng thái chọn | Ghi đè `colors.primary`; theo luật accent placement, primary chỉ xuất hiện ở CTA/link/active/focus, không tô nền lớn |
| `secondary` | Điểm nhấn phụ: nút phụ, badge phụ, tag | Chỉ dùng cho điểm nhấn phụ, không làm chữ nhỏ, không tranh với primary |

## 3. Luật contrast — màu nào bắt buộc đạt chuẩn
Tất cả đo bằng công thức WCAG (cùng cách đo với bảng màu trong `references/color-system.md`).
Agent phải chạy `UniSkin check` (C9 trong `scripts/check.py`) sau khi ghi custom.

| Cặp đo | Ngưỡng | Vì sao |
|---|---|---|
| `text` / `background` | ≥ 4.5:1 | Chữ chính phải đọc được — **bắt buộc** |
| trắng / `primary` | ≥ 4.5:1 | Chữ trắng trên link/tab active/CTA màu primary — **bắt buộc** |
| trắng / `button` | ≥ 4.5:1 | Chữ trắng trên nút chính — **bắt buộc** |
| `muted` / `background` | ≥ 4.5:1 | Chữ phụ vẫn phải đọc được trên nền custom (muted lấy theo palette/style đang lock, nếu user không custom muted) |
| `border` / `background` | ≥ 1.3:1 | Border không cần đạt chuẩn chữ, nhưng phải **thấy rõ** trên nền — viền mờ tịt vào nền là fail |
| trắng / `secondary` | ≥ 4.5:1 | Chỉ kiểm khi user có custom secondary; nút phụ/badge phụ chữ trắng trên nền secondary phải đọc được |

## 4. Custom FAIL contrast thì làm gì — cấm im lặng dùng màu fail
1. **Báo rõ:** nói thẳng màu nào fail, cặp nào, tỉ lệ đo được bao nhiêu (VD: "màu button bạn chọn
   chỉ đạt 3.2:1 với chữ trắng, chuẩn cần 4.5:1").
2. **Gợi ý màu gần nhất đạt chuẩn:** giữ nguyên tông màu (hue) user đã chọn, tối dần màu đó
   từng nấc cho tới khi đạt 4.5:1 rồi đưa cho user chọn — không tự ý đổi sang tông khác.
   Cách tối dần: giảm độ sáng từng bước nhỏ, đo lại sau mỗi bước, dừng ở nấc đầu tiên đạt chuẩn.
3. **Không im lặng dùng màu fail:** tuyệt đối không giữ màu fail rồi giao màn — hoặc user đồng ý
   màu gợi ý, hoặc user đổi màu khác, hoặc bỏ custom màu đó (về lại màu palette).
4. Nếu user khăng khăng giữ màu fail sau khi đã báo rõ: agent ghi chú rõ trong file giao
   ("màu này fail WCAG, user đã biết và vẫn giữ") và không dùng màu đó cho chữ nhỏ —
   chỉ dùng làm mảng trang trí lớn, không có chữ đè lên.

## 5. Lock ghi như thế nào
Trường `custom` trong `uniskin.config.json` (project root). Màu nào user không đưa thì
**không ghi** — agent tự lấy theo palette/style đang lock khi resolve.

```json
"custom": {
  "text": "<màu chữ chính>",
  "background": "<màu nền>",
  "border": "<màu viền>",
  "button": "<màu nền nút chính>",
  "primary": "<màu nhấn chính>",
  "secondary": "<màu nhấn phụ>"
}
```

- Lock mẫu trong skill (`tokens/uniskin.config.json`) có sẵn block `custom` bằng đúng màu
  của palette/style mặc định (clean) — để minh họa schema, không phải user đã custom.
- `UniSkin custom reset`: xóa trường `custom` khỏi lock, mọi màu về lại palette/style gốc,
  chạy lại `UniSkin check` để xác nhận.
- `UniSkin custom` không kèm màu nào: agent liệt kê 6 màu hiện tại đang có hiệu lực
  (custom nếu có, không thì màu palette) để user biết mình đang dùng màu gì.
