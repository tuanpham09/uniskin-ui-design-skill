# Chuyển trang + Slide ảnh + Vuốt item — Motion & Gesture

Gọi: `UniSkin transition`, `UniSkin carousel`, `UniSkin swipe`.

## 1. Chuyển trang (Page Transition)
- **Mặc định:** slide ngang. Đi tới thì màn mới trượt từ phải sang, quay lại thì trượt ngược về phải. Hướng phải thống nhất với cảm giác "đi sâu vào".
- **Container transform (M3):** bấm vào card thì card nở ra thành màn chi tiết trong 500ms, quay lại thì thu về. Dùng cho list → detail.
- **Shared element / hero:** ảnh hoặc tiêu đề chung giữa 2 màn thì bay theo, các phần khác fade. Dùng cho ảnh sản phẩm, avatar.
- **Fade:** dùng cho tab đổi nội dung, modal, hoặc khi 2 màn không có quan hệ cha-con.
- **Thời gian:** micro 150–300ms, chuyển trang 300–500ms. Vào dùng ease-out, ra dùng ease-in.
- **Predictive back (Android) / swipe-back (iOS):** vuốt từ mép trái để quay lại, màn hiện tại đi theo ngón tay, thả ra thì quyết định ở lại hay về. Không chặn gesture back của hệ thống.
- **Cấm:** hiệu ứng xoay, lật, tile wipe trang trí — chỉ dùng khi là hero moment, tối đa 1–2 lần / app.
- Tôn trọng Reduce Motion: tắt slide / transform, chỉ fade 100ms.

## 2. Slide ảnh / Carousel
- **Khi nào dùng:** duyệt bộ sưu tập (ảnh sản phẩm, portfolio), onboarding theo bước. **Không dùng** cho hero banner xoay — slide sau slide đầu gần như không ai bấm (< 1%).
- **Điều khiển bắt buộc:** nút prev/next + dots, cả hai đều là button thật, bấm được bằng bàn phím. Không dùng kiểu "chỉ vuốt, không có nút".
- **Peek:** slide hiện tại ở giữa, 2 slide bên ló ra một phần để báo còn nữa.
- **Autoplay:** mặc định TẮT. Nếu bật thì 5–6 giây / slide, phải có nút Pause nhìn thấy được, dừng khi hover / focus / tab ẩn / Reduce Motion. WCAG 2.2.2 bắt buộc có cách dừng chuyển động trên 5 giây.
- **Thông báo:** đọc "Slide 3 trên 4", chỉ thông báo khi user tự chuyển, không thông báo liên tục lúc autoplay.
- **Ảnh:** slide đầu load ưu tiên cao, slide sau lazy-load, giữ aspect-ratio để không nhảy layout.
- **Dots:** dot active to + đậm hơn, không chỉ đổi màu. Tối đa 7 dot, nhiều hơn thì dùng "3 / 12" dạng số.

## 3. Vuốt item — Swipe Actions (xoá / sửa / chi tiết)
Học từ iOS Mail, Gmail, SwiftUI swipeActions.
- **Vuốt trái:** hiện action chính bên phải. VD Mail: vuốt trái hiện Flag / Delete / More.
- **Vuốt phải:** 1 action duy nhất, VD Archive.
- **Full swipe:** vuốt hết màn thì chạy luôn action đầu tiên, không cần bấm. Chỉ cho action không phá hoại, hoặc destructive thì phải có Undo.
- **Tối đa 1–3 action / cạnh.** Nhiều hơn thì dùng menu More hoặc vào màn chi tiết.
- **Màu + icon + chữ:** Delete = đỏ + icon Trash + chữ "Xoá", Edit = primary + Pencil, Archive = muted + Archive, Detail = Chevron. Không chỉ dùng màu, phải có icon + chữ.
- **Ngưỡng:** phân biệt vuốt ngang với cuộn dọc trong 10px đầu, qua ~25–30% chiều rộng thì coi là mở, thả trước ngưỡng thì bật về bằng spring.
- **Một lúc chỉ 1 row mở.** Mở row khác thì row cũ đóng lại.
- **Xoá thì có Undo:** xoá xong hiện snackbar "Đã xoá — Hoàn tác" trong 3–5 giây, không xoá thật ngay.
- **Accessibility — bắt buộc:** người dùng VoiceOver không vuốt được, nên mọi action vuốt phải có đường khác: menu More, nút trong màn chi tiết, hoặc long-press.
- **Haptic:** rung nhẹ khi qua ngưỡng, rung mạnh hơn khi commit.
- **Reduce Motion:** tắt animation kéo, hiện nút action luôn hoặc qua menu.

## 4. Agent làm như thế nào
- `UniSkin transition slide` / `container` / `fade` → đúng kiểu chuyển trang đó.
- `UniSkin carousel` → slide ảnh có nút + dots, autoplay tắt mặc định.
- `UniSkin swipe delete` / `edit` / `archive` → vuốt item hiện đúng action đó, kèm Undo nếu là xoá.
