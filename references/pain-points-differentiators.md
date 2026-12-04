# Pain Points khi thiết kế UI mobile (Flutter / SwiftUI / Kotlin) + Đề xuất nổi bật cho UniSkin

Nghiên cứu 30/11/2026 — nguồn: Medium, devshakib, hooman.digital, ambacia, withdgtl, 2140s.

## 1. Pain points thật (đã có nguồn)

### P1. Drift — màn này một kiểu, màn kia một kiểu
App bắt đầu sạch, 6 tháng sau một màn padding 16, màn khác 18, màn khác 20; radius 8 / 12 / 24 lẫn lộn; nút Submit / Save / Continue mỗi cái một kiểu. Nguyên nhân không phải kỷ luật kém — mà vì cách đúng thì "vô hình hoặc tốn 3 lớp nghi lễ", còn hard-code thì nhanh nhất để ship.

### P2. Hard-code hex — đổi màu là đi sửa từng màn
Một hex một mã màu xanh dán vào widget 18 tháng trước, lúc bật dark mode thì nửa nút biến mất (chữ trắng trên nền không đổi). Đặt tên màu theo vẻ ngoài (`blue`, `lightGray2`) thay vì theo ý nghĩa (`primary`, `onSurface`) thì rebrand là vỡ hết reference.

### P3. Figma đẹp, code trôi — 2 nguồn sự thật
Design system trông hoàn hảo trong Figma, 6 tháng sau nút trong app khác nút trong file mà không ai giải thích được. Token bị "dịch" qua 2 lần (Figma → ticket → biến Sass) thay vì truyền thẳng. Bài test thật: dev đang bị deadline dí có với tay lấy system vì nó là đường nhanh nhất tới xong việc hay không.

### P4. Accessibility bị bỏ sót — không phải cố tình
Nút icon không có label, card đọc thành 5 mảnh rời, layout vỡ khi chữ to lên, touch target nhỏ, trạng thái chỉ báo bằng màu, motion không tôn trọng Reduce Motion. Một card 5 phần tử không gộp thì VoiceOver phải vuốt 5 lần mới đọc xong 1 card — 20 card là 100 lần vuốt.

### P5. Không biết chọn component nào — docs chỉ liệt kê, không chỉ khi nào dùng
Docs nói "đây là button, đây là card, đây là modal" mà không nói màn nào thì dùng cái nào, nên dev tự chế cái mới thay vì đào docs.

### P6. Platform khác nhau, luật khác nhau
iOS 44pt / Android 48dp, SwiftUI `@State` sai là state reset, Compose recompose cả cây nếu đọc state ở trên cao, navigation phải sống sót sau process death. Dev phải nhớ luật của từng nền tảng.

## 2. UniSkin đã giải quyết được gì (hiện tại)
- P1 + P2: global tokens 1 nguồn JSON → sinh 4 nền tảng, cấm hard-code, check C2 bắt hex lẻ.
- P3: lock trước làm sau, `UniSkin check` 24/24 tự động.
- P4: contrast đo thật ≥4.5:1, label cho icon-button, Reduce Motion, touch ≥44/48.
- P5: mỗi màn có 1 bộ quy tắc riêng + bảng "khi nào dùng cái nào" (sheet vs modal, drawer vs tab bar).
- P6: cùng 1 token, 4 cú pháp (Flutter / Kotlin / SwiftUI / Web).

## 3. Đề xuất nổi bật — cái chưa ai làm tốt (ưu tiên)
1. **UniSkin Doctor — chẩn đoán màn hình bằng 1 câu lệnh.** User dán 1 màn hình (ảnh / code / link Figma) → agent trả về bảng lỗi cụ thể: "padding 18 không có trong token, contrast 3.2:1 FAIL, nút này ở góc trên khó với bằng 1 tay" + nút sửa 1 chạm. Đây là thứ khiến dev dùng UniSkin vì nó *cứu* họ, không phải vì nó đẹp.
2. **UniSkin Fix — sửa drift tự động.** Quét repo Flutter / Swift / Kotlin, tìm hex lẻ, padding lẻ, radius lẻ → đề xuất thay bằng token tương ứng, tạo PR. Đối thủ chỉ có docs, UniSkin có tool sửa.
3. **5 style trên cùng 1 màn, đổi style = đổi toàn app trong 1 lệnh.** Đối thủ bán từng component rời; UniSkin bán "đổi cả app trong 5 giây" — demo này là thứ viral nhất trên GitHub README.
4. **Agent-native, không phải Figma-native.** Skill viết cho agent gọi, không phải cho designer đọc. Dev dùng AI agent ngày càng nhiều — UniSkin là skill đầu tiên nói "agent phải làm thế này" thay vì "designer nên làm thế kia".
5. **Check tự động trong CI.** `UniSkin check` chạy được trong GitHub Actions, fail là không merge — biến luật thiết kế thành luật code.
