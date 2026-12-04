# Navigation Bar — Chuẩn cho Bottom Tab / Top Bar / Rail

Gọi: `UniSkin nav`, `UniSkin nav pill`, `UniSkin nav rail`, `UniSkin nav top`.

## 1. Chuẩn chung (áp cho mọi loại nav, mọi style)
- Tối đa 5 tab. Quá 5 thì dùng Drawer / More, không nhồi thêm tab.
- Mỗi tab: 1 icon Lucide + 1 label chữ, label luôn hiện, không chỉ icon. Cấm emoji / icon text.
- Touch target: mỗi tab tối thiểu 48 cao, vùng chạm rộng bằng tab, không làm tab hẹp khó bấm.
- Màu: lấy từ token global. Tab active = primary, tab inactive = muted. Cấm tự chọn màu khác ngoài token.
- Highlight không chỉ dựa vào màu: tab active phải khác hẳn bằng ít nhất 2 dấu hiệu — VD màu primary + icon filled / đậm hơn + label đậm + có indicator (pill / gạch dưới / chấm). Người mù màu vẫn phân biệt được.
- Badge số: nền error, chữ trắng, contrast ≥ 4.5:1, tối đa hiện "99+", không hiện số 0.
- Spacing: icon và label cách nhau 4, các tab chia đều, padding ngang 8, cao bar 56 + safe area dưới.
- Motion: chuyển tab ≤ 200ms, indicator trượt theo, không hiệu ứng dài.
- Nav phải cố định, không cuộn theo nội dung. Nội dung cuộn thì nav ở lại.

## 2. Các loại Navigation Bar
| Loại | Khi nào dùng | Đặc điểm |
|---|---|---|
| Bottom Tab chuẩn | Mobile, app chính | Bar dính đáy, 3–5 tab, nền surface, viền trên mờ |
| Floating Pill | App trẻ / soft / bold | Bar dạng pill nổi, bo 999, cách đáy 16, bóng mềm, không chạm mép |
| Rail | Tablet 768px+ | Bar dọc bên trái, rộng 80, icon + label dọc, 5 tab tối đa |
| Top App Bar | Màn chi tiết / form | Header trên: back + tiêu đề + action phải, cao 56, không phải nav chính |
| FAB notch | Có FAB giữa | Tab giữa nhường chỗ cho FAB, FAB 56 nổi lên giữa bar, 2 tab mỗi bên |

## 2b. Kiểu mặc định + bảng chọn sẵn (lock `components.nav`, user chốt 01/12/2026 ~00:54)
- **Mặc định: `bottom-tab`** (bottom tab chuẩn, mobile). User chọn sẵn 1 trong 7 kiểu dưới đây, lock ghi `components.nav`, agent dùng đúng kiểu đó cho toàn app; đổi kiểu không đổi style/palette hay các thành phần khác. Cờ setup: `--nav <kiểu>`.

| Kiểu (giá trị lock) | Khi nào dùng | Số đo / đặc điểm |
|---|---|---|
| `bottom-tab` (mặc định) | Mobile, app chính, 3–5 tab | Bar dính đáy, cao 56 + safe area, nền surface, viền trên mờ |
| `pill` | App trẻ / soft / bold | Bar dạng pill nổi, bo 999, cách đáy 16, bóng mềm, không chạm mép |
| `rail` | Tablet 768px+ | Bar dọc bên trái, rộng 80, icon + label dọc, 5 tab tối đa |
| `top` | Màn chi tiết / form | Header trên: back + tiêu đề + action phải, cao 56, không phải nav chính |
| `fab-notch` | Có FAB giữa | Tab giữa nhường chỗ cho FAB, FAB 56 nổi lên giữa bar, 2 tab mỗi bên |
| `segmented` | Chuyển tab ở đầu màn chi tiết/list | 2–5 đoạn, cao 32, đoạn active nền surface + label 600, trượt ≤200ms; chỉ dùng khi các tab ngang hàng nhau |
| `side-nav` | Màn rộng ≥1024px (desktop/web) | Bar dọc trái rộng 220, icon 24 + label 17, chia section, item cao 48, active = pill + icon filled |

- Breakpoint gợi ý khi chưa lock: <768 bottom tab, 768–1023 rail 80, ≥1024 side nav 220.
- Các dạng bổ sung theo ngữ cảnh (không nằm trong lock, agent tự chọn khi cần): top bar có search, scrollable tabs + tab "More", ẩn khi cuộn — xem §5.

## 3. Highlight theo style đã lock
| Style | Tab active | Indicator |
|---|---|---|
| clean | Primary của clean (token), label 600 | Pill nhạt accent sau icon |
| bold | Primary của bold (token), icon đậm | Gạch dưới dày 3px |
| soft | Primary của soft (token), nền pill tím nhạt | Pill bo 999 ôm icon + label |
| editorial | Đen text của editorial (token), label serif | Gạch dưới mảnh 2px, không bóng |
| pro | Navy primary của pro (token), label 600 | Chấm nhỏ trên icon + label đậm |

- Tab inactive: muted, icon stroke 2, label 400. Không dùng xám quá nhạt (phải ≥ 4.5:1 với nền bar).
- Không dùng màu primary cho cả icon lẫn label lẫn nền cùng lúc — chỉ highlight 1–2 chỗ, còn lại giữ muted.

## 4. Spacing và icon
- Icon nav: 24, stroke 2. Icon active có thể dùng bản filled của cùng icon Lucide, không đổi sang icon khác.
- Khoảng cách: icon → label 4, tab → mép bar 8, bar → nội dung 16.
- Tablet rail: icon 24, label 12, mỗi item cao 64, cách nhau 8.
- Top bar: back 24, tiêu đề 20/600, action phải 24, padding ngang 16.

## 5. Các loại bổ sung (v0.2)
| Loại | Khi nào dùng | Đặc điểm |
|---|---|---|
| Segmented control | Chuyển tab ở đầu màn chi tiết/list | 2–5 đoạn, cao 32, đoạn active nền surface + label 600, trượt ≤200ms; chỉ dùng khi các tab ngang hàng nhau |
| Side nav desktop/web | Màn rộng ≥1024px | Bar dọc trái rộng 220, icon 24 + label 17, chia section, item cao 48, active = pill + icon filled; breakpoint: <768 bottom tab, 768–1023 rail 80, ≥1024 side nav 220 |
| Top bar có search | Shop / tin tức | Search field ngay trong app bar, cao 40, bo 12, icon Search + placeholder, bấm vào mở màn search đầy đủ |
| Scrollable tabs | Hơn 5 tab | Tab cuộn ngang, tab đầu luôn thấy, không cắt label; quá 7 tab thì dùng tab "More" mở drawer |
| Ẩn khi cuộn | Nội dung dài | Bottom tab ẩn khi cuộn xuống, hiện lại khi cuộn lên; KHÔNG ẩn khi có FAB/CTA quan trọng trên màn |

- Loại nav là lựa chọn của user, **chọn sẵn trong lock `components.nav`** (mặc định `bottom-tab`, xem §2b); token nav chỉ lock maxTabs/barHeight/iconSize/badgeMax. Dark mode: nav dùng surface/bg theo token, contrast tab ≥4.5:1. VoiceOver/TalkBack: tab active phải đọc "đã chọn".

## 6. Agent làm như thế nào khi user gọi
- `UniSkin nav` → bottom tab chuẩn theo style đã lock.
- `UniSkin nav pill` → floating pill.
- `UniSkin nav rail` → rail cho tablet.
- `UniSkin nav fab` → bottom tab có notch cho FAB giữa.
- User chỉ cần nói số tab + tên tab, agent tự chia đều, tự highlight tab đầu tiên là Home.
- Không tự thêm tab thứ 6, không tự đổi màu highlight ngoài token.
