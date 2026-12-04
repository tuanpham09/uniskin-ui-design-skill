# Drawer — Ngăn kéo điều hướng

Gọi: `UniSkin drawer`, `UniSkin drawer left`, `UniSkin drawer right`.

## 1. Chuẩn chung
- Drawer là menu trượt từ cạnh màn hình, dùng cho điều hướng phụ (mục ít dùng, cài đặt, tài khoản), không phải nav chính. Nav chính đã có bottom tab, tối đa 5 tab.
- 1 app tối đa 1 drawer. Không làm drawer trái + drawer phải cùng lúc.
- Chiều rộng: tối đa 360dp và 80% chiều rộng màn. Không làm drawer full màn trên mobile.
- Mở bằng: nút hamburger ở top bar, hoặc vuốt từ mép màn. Đóng bằng: vuốt ngược, bấm ra ngoài (backdrop), bấm nút X, bấm 1 mục trong drawer.
- Khi drawer mở: có backdrop mờ sau lưng, nội dung chính không bấm được, không cuộn được.
- Motion: trượt ngang 250ms, vào từ trái thì ra về trái. Tôn trọng Reduce Motion (chỉ fade 100ms).

## 2. Bố cục trong drawer
1. Header: avatar + tên + email, cao tối thiểu 120, nền primary nhạt / surface, bấm vào thì sang profile.
2. Nhóm mục chính: tối đa 7 mục / nhóm, mỗi mục cao 56, icon Lucide 24 + label, touch ≥ 48. Mục hay dùng nhất lên trên cùng.
3. Nhóm phụ: Cài đặt, Trợ giúp, Đăng xuất — tách bằng divider.
4. Mục active: giống nav — primary + label đậm + nền pill nhạt, không chỉ đổi màu.
5. Badge: giống nav, tối đa "99+", không hiện số 0.
6. Footer: phiên bản app / link điều khoản, chữ nhỏ nhưng vẫn ≥ 4.5:1.

## 3. Các loại drawer
| Loại | Khi nào dùng |
|---|---|
| Left (mặc định) | Menu chính phụ, app có nhiều mục, ngôn ngữ trái → phải |
| Right | Chỉ dùng khi app RTL, hoặc drawer là bộ lọc / giỏ hàng — lúc đó gọi là end drawer, không phải nav drawer |
| Modal | Mobile: drawer nổi trên nội dung, có backdrop, đóng khi bấm ngoài |
| Standard | Tablet / màn lớn: drawer cố định bên trái, không backdrop, nội dung chính thu hẹp lại |

- Trên tablet ≥ 768px: ưu tiên rail hoặc standard drawer, không dùng modal drawer che nội dung.
- Không dùng drawer để chứa form dài, checkout, hay nội dung chính của app.

## 4. Agent làm như thế nào khi user gọi
- `UniSkin drawer` → drawer trái, modal, theo style đã lock.
- `UniSkin drawer right` → end drawer, phải nói rõ dùng cho gì (lọc / giỏ), không dùng làm nav chính.
- User chỉ cần nói các mục, agent tự nhóm, tự highlight mục đầu tiên.

## 5. Học từ drawer thật — đã chắt lọc (30/11/2026)
Nguồn: Material 3 Expressive, Gmail / Spotify, SAP M3, Apple HIG.

**Cái hay nhất, đã đưa vào luật:**
- **Chỉ dùng drawer khi có 7+ mục hoặc có hệ phân cấp** (nhãn Gmail, thư mục, workspace). M3 Expressive đã bỏ drawer cố định, chỉ giữ modal drawer cho trường hợp này; màn rộng thì dùng expanded rail ~220dp thay drawer.【9132793715585474213†L18-L21】
- **Mục chính dùng hàng ngày KHÔNG được giấu trong drawer.** Spotify bỏ hamburger chuyển sang tab bar năm 2016 và người dùng tương tác nhiều hơn.【9132793715585474213†L63-L65】 Quy tắc: mục nào user cần mỗi ngày thì để ở bottom tab, drawer chỉ chứa mục phụ.
- **Số đo chuẩn M3:** rộng tối đa 360dp, mỗi mục cao 56dp, mục active là pill full-width.【9132793715585474213†L19-L21】
- **Bar ↔ rail phải giống nhau:** cùng mục, cùng thứ tự, cùng icon.【9132793715585474213†L22-L23】
- **Mục hay dùng nhất lên trên, nhóm mục liên quan lại, label ngắn tối đa 2 dòng, không cắt chữ.** Icon đã chọn dùng bản filled, chưa chọn dùng bản outline.【9132793715585474213†L167-L180】
- **Vuốt phải có nút bấm đi kèm:** vuốt mép trái để mở là tốt, nhưng không được là cách duy nhất — hamburger ở top bar vẫn phải có, vì vuốt không ai nhìn thấy.【7146033440122298021†L47-L48】 Vuốt chéo 45° để không đụng gesture back của hệ thống, có peek preview khi giữ mép, ngưỡng mở 20% chiều rộng màn.【7146033440122298021†L70-L72】
- **Không lồng menu trong menu:** tối đa 1 cấp mở rộng, drawer có section trong section là cây thư mục, user lạc.【7146033440122298021†L32-L33】
- **Hamburger ở góc trên là chỗ khó với nhất khi cầm 1 tay** — nên drawer không phải là đường đi chính, chỉ là đường phụ.【7146033440122298021†L30-L32】

**Cái không lấy:**
- Không lấy drawer full màn, không lấy AI đoán ý định mở drawer, không lấy drawer chứa form dài hay checkout.
- Không lấy số liệu "21% nhanh hơn / 17% giữ chân" từ bài swipe — đó là claim marketing, không có nguồn gốc rõ ràng.
