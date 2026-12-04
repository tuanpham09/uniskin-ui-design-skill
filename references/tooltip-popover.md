# Tooltip / Popover / Loading Spinner / Notification

Gọi: `UniSkin tooltip`, `UniSkin popover`, `UniSkin spinner`, `UniSkin notification`.

Bốn thành phần này là họ "lớp nổi + chờ + báo": tooltip giải thích 1 điểm
nhỏ, popover mở 1 bảng nhỏ để tương tác, spinner báo đang chờ, notification
là danh sách báo đã xảy ra. Phân biệt rõ với toast
(`references/toast.md`): toast là báo thoáng qua rồi tự mất (3 giây),
notification là danh sách còn lại trong app, user mở ra xem lại được.

## 0. Chuẩn chung cho cả 4 (áp cho mọi style)
- Màu / radius / spacing / chữ chỉ lấy từ token đã lock, cấm hard-code
  hex/px lẻ. Icon chỉ Lucide, cấm emoji / icon text.
- Contrast: chữ trên lớp nổi ≥ 4.5:1 với nền lớp nổi; viền lớp nổi
  ≥ 3:1 với nền màn.
- Motion: vào 150–250ms, ra 200ms, easing hệ thống. Tôn trọng Reduce
  Motion: tắt trượt / scale / xoay, chỉ fade 100ms tại chỗ (spinner:
  xem §3d — xoay thành đổi opacity hoặc hiện chữ).
- 1 màn chỉ 1 điểm nhấn duy nhất (S4): tooltip/popover/spinner/
  notification là phụ — cấm lớp nổi nào cũng bóng đậm + màu nổi +
  animation dài cùng lúc.
- 1 lúc tối đa 1 lớp nổi tương tác (1 popover hoặc 1 tooltip đang mở).
  Mở cái mới thì đóng cái cũ, không xếp chồng 2–3 lớp nổi.

---

## 1. Tooltip (gợi ý nhỏ)

Chú thích ngắn hiện khi user cần biết thêm về 1 icon / 1 nút / 1 từ —
không phải để chứa nội dung chính, không chứa nút bấm hay link.

### 1a. Chuẩn thiết kế
- Kích thước: tối đa rộng 240, padding 8 dọc × 12 ngang, chữ token
  `--uniskin-font-caption` (12) — tối thiểu 12, line-height 1.5,
  tối đa 2 dòng. Quá 2 dòng thì không phải tooltip nữa, dùng popover (§2).
- Màu: nền đảo ngược của token — nền `--uniskin-text`, chữ
  `--uniskin-bg` (cặp đảo ngược, contrast ≥ 4.5:1, kiểm lại bằng
  `UniSkin check` sau khi đổi palette). Mũi tên nhỏ 6 hướng về phần tử
  gốc, cùng màu nền tooltip.
- Hành vi:
  - Hiện sau độ trễ: hover web 500ms, chạm giữ mobile 500ms.
    Hiện ngay lập tức (0ms) gây nhấp nháy khi user lia chuột qua.
  - Ẩn khi: rời khỏi phần tử, cuộn màn, chạm ra ngoài, bấm vào phần tử.
  - Vị trí: ưu tiên trên phần tử; không đủ chỗ thì dưới, rồi trái/phải.
    Luôn nằm gọn trong màn, không tràn mép (cách mép ≥ 8).
  - Không chứa nội dung tương tác: cấm nút, link, ô nhập trong tooltip.
    User không bấm được gì trong tooltip — muốn bấm thì dùng popover.
- Khi nào DÙNG: giải thích icon không có label (VD icon `Settings`
  → "Cài đặt"); giải thích thuật ngữ; gợi ý phím tắt (web).
- Khi nào KHÔNG DÙNG: thông tin quan trọng user bắt buộc phải đọc
  (hiện thẳng bằng chữ trên màn, đừng giấu vào tooltip); nội dung dài
  hơn 2 dòng; nội dung có nút/link; trên mobile cho hành động chính
  (người dùng mobile khó phát hiện ra chạm-giữ).

### 1b. 3 style chọn sẵn (lock `components.tooltip`, mặc định `short-dark`)
| Style (giá trị lock) | Tên gọi | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| `short-dark` (mặc định) | Chữ ngắn trên nền tối | 1 dòng ngắn, nền `--uniskin-text`, chữ `--uniskin-bg`, không tiêu đề | Mọi app — giải thích icon, thuật ngữ |
| `titled` | Có tiêu đề + mô tả | Dòng 1: tiêu đề 13/600; dòng 2: mô tả 12/400; rộng tối đa 240, padding 12 | Thuật ngữ cần 2 ý: tên + giải thích 1 câu |
| `with-shortcut` | Kèm phím tắt / gợi ý thao tác | Như `short-dark` + cuối dòng có phím tắt dạng chip nhỏ (VD `⌘K` viết bằng chữ, không emoji) hoặc gợi ý "Chạm giữ để xem" | App web / app pro có phím tắt; gợi ý thao tác cho user mới |

- User chọn sẵn 1 trong 3, lock ghi `components.tooltip`, agent dùng
  đúng kiểu đó cho toàn app. Cờ setup:
  `--tooltip short-dark|titled|with-shortcut`.
- `with-shortcut` chỉ hiện phím tắt trên web; trên mobile tự rơi về
  `short-dark` (mobile không có phím tắt).

### 1c. Mobile vs web
- Mobile: không có hover — tooltip chỉ hiện khi chạm-giữ 500ms, ẩn
  khi nhấc tay. Icon quan trọng trên mobile phải có label chữ kèm,
  không giấu hoàn toàn sau tooltip.
- Web: hover 500ms + focus bàn phím (Tab tới thì hiện tooltip như hover).
  Tooltip là 1 trong những chỗ hiếm hoi được phép hiện phím tắt.

### 1d. Chống AI hóa (S1–S10)
- S4: tooltip là phụ — cấm tooltip nền gradient, bóng đậm, bo tròn quá
  đà làm nó nổi hơn cả nội dung chính.
- S6: cấm tooltip xuất hiện ở mọi icon trên màn (màn đầy tooltip là
  dấu hiệu AI — chỉ gắn tooltip cho icon thật sự khó hiểu).
- S7: nội dung tooltip phải là sự thật của app ("Lưu bản nháp"),
  cấm ghi chung chung kiểu mẫu ("Nhấn vào đây để khám phá thêm!").

---

## 2. Popover (bảng nổi nhỏ)

Bảng nổi gắn vào 1 nút / 1 phần tử, user tương tác được bên trong:
menu hành động, bộ lọc, chọn nhanh. Đóng khi bấm ra ngoài / Esc / chọn xong.

### 2a. Chuẩn thiết kế
- Kích thước: rộng 240–320 trên mobile (tối đa 90% chiều rộng màn),
  280–360 trên web; cao tối đa 60% chiều cao màn, nội dung dài thì
  cuộn trong popover, không làm popover cao vô hạn.
- Khung: nền `--uniskin-surface`, viền 1px `--uniskin-border`,
  radius token `--uniskin-radius-card`, bóng theo công tắc shadow đã
  lock (tắt shadow thì phẳng, phân tách bằng viền). Mũi tên nhỏ 8
  hướng về nút gốc, cùng màu nền popover.
- Vị trí: neo vào nút gốc, ưu tiên dưới nút; không đủ chỗ thì lật lên
  trên / sang bên — luôn nằm gọn trong màn, cách mép ≥ 8. Mở ra với
  scale 95% → 100% + fade, 200ms.
- Hành vi:
  - Mở: bấm nút gốc (mobile + web), không mở bằng hover.
  - Đóng: bấm ra ngoài, bấm Esc (web), vuốt xuống (mobile, khi popover
    đã thành bottom sheet), chọn xong 1 mục (menu), bấm nút Đóng X.
  - Focus: mở popover thì focus vào trong popover; đóng thì focus trả
    về nút gốc. Tab không thoát ra ngoài popover khi nó đang mở (web).
  - 1 lúc tối đa 1 popover. Mở popover mới thì đóng cái cũ.
- Nội dung bên trong: list hành động (mỗi dòng: icon Lucide 20 + label
  16 + mô tả phụ nếu cần), hoặc form mini (VD bộ lọc, chọn ngày).
  Mỗi dòng list cao ≥ 44 (touch), chữ ≥ 4.5:1. Mục nguy hiểm (VD "Xóa")
  đặt cuối list, chữ `--uniskin-error` + icon, cách các mục thường
  bằng divider.
- Khi nào DÙNG: menu "…" (sửa/xóa/chia sẻ), bộ lọc nhanh, chọn nhanh
  1 giá trị, xem nhanh chi tiết 1 mục.
- Khi nào KHÔNG DÙNG: nội dung dài như 1 màn (dùng màn riêng / bottom
  sheet full); form phức tạp nhiều bước (dùng màn form); thông tin
  chỉ để đọc, không tương tác (dùng tooltip, §1).

### 2b. 3 style chọn sẵn (lock `components.popover`, mặc định `action-menu`)
| Style (giá trị lock) | Tên gọi | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| `action-menu` (mặc định) | Menu hành động | List dọc các hành động, icon 20 + label 16, không tiêu đề, mục nguy hiểm cuối list | Menu "…" trên card / list item |
| `titled-card` | Bảng mini có tiêu đề + nút đóng | Có header: tiêu đề 16/600 + nút X (Lucide `X`, 44 vùng chạm); nội dung tự do bên dưới | Xem nhanh chi tiết, bảng chọn có giải thích |
| `filter-panel` | Popover lọc / tùy chọn | Có tiêu đề + nhóm tùy chọn (checkbox/radio/chip theo `references/form-controls.md`) + 2 nút dưới cùng: "Đặt lại" (ghost) + "Áp dụng" (primary) | Lọc list, sắp xếp, tùy chọn hiển thị |

- User chọn sẵn 1 trong 3, lock ghi `components.popover`, agent dùng
  đúng kiểu đó cho toàn app. Cờ setup:
  `--popover action-menu|titled-card|filter-panel`.
- `filter-panel`: nút "Áp dụng" là primary duy nhất trong popover —
  cấm 2 nút primary trong 1 popover.

### 2c. Mobile vs web
- Mobile: popover neo khó bấm vì màn hẹp — mặc định chuyển thành
  bottom sheet (xem `references/bottom-sheet-modal.md`): trượt từ dưới
  lên, cao tối đa 60% màn, vuốt xuống để đóng, nút đóng trong tầm
  ngón cái. Chỉ giữ dạng popover neo khi màn ≥ 768px.
- Web: popover neo đúng nút gốc, đóng bằng Esc, hỗ trợ Tab / mũi tên
  lên-xuống để chọn mục trong menu.

### 2d. Chống AI hóa (S1–S10)
- S4: popover là phụ — cấm popover nào cũng có header màu primary +
  bóng đậm + 3 nút nổi bật. 1 popover chỉ 1 primary (nếu có).
- S5/S6: cấm glassmorphism (nền mờ xuyên thấu) cho popover, cấm
  gradient viền. Popover nổi bằng viền + bóng nhẹ, không nổi bằng
  hiệu ứng.
- S8: chụp màn 375px với popover đang mở — kiểm tra popover không tràn
  mép, không che nút gốc, nội dung không bị cắt.

---

## 3. Loading Spinner (vòng chờ)

Dấu hiệu "đang chờ" không gắn vào nút (nút loading xem
`references/buttons-feedback.md` §3) — spinner dùng khi chờ tải nội
dung: tải màn, tải list, tải ảnh.

### 3a. Chuẩn thiết kế
- Kích thước: inline 16 (trong dòng chữ / trong nút — xem §3b file nút),
  vừa 24 (mặc định, trong card/list), lớn 32–48 (giữa màn).
  Vòng dày 2.5–3, màu `--uniskin-primary`, phần track (vòng nền)
  là primary ở 20% opacity. 1 vòng xoay 800ms, linear, lặp vô hạn.
- Vị trí: giữa vùng đang tải (giữa card, giữa màn), không đặt lệch góc.
  Spinner toàn màn thì đặt giữa màn + chữ trạng thái bên dưới.
- Chữ trạng thái: spinner đứng một mình quá 2 giây thì phải có chữ
  ("Đang tải…", "Đang tải ảnh 2/5…") — user không đoán được đang chờ
  cái gì nếu chỉ thấy vòng xoay. Chữ 14, `--uniskin-muted`, contrast
  ≥ 4.5:1 với nền.
- Khi nào DÙNG: chờ không biết trước bao lâu (tải mạng, xử lý server).
- Khi nào KHÔNG DÙNG: chờ biết trước tiến độ % (dùng progress bar);
  chờ trong nút (dùng button loading); tải nội dung có khung cố định
  (dùng skeleton, xem `references/skeleton.md`); chờ quá 10 giây
  (chuyển sang màn lỗi + nút "Thử lại", xem §3a file nút).

### 3b. 3 style chọn sẵn (lock `components.spinner`, mặc định `ring`)
| Style (giá trị lock) | Tên gọi | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| `ring` (mặc định) | Vòng xoay mảnh | 1 vòng tròn, dày 2.5, primary, track 20% | Mọi chỗ chờ — an toàn nhất |
| `ring-label` | Vòng + chữ trạng thái | Vòng 24 + chữ trạng thái bên dưới ("Đang tải…"), chữ đổi theo bước nếu biết | Tải màn / tải list, user cần biết đang chờ cái gì |
| `dots` | Chấm chờ 3 chấm | 3 chấm tròn 8, primary, nhấp nhô lần lượt, chu kỳ 900ms | Chỉ trong chat / "đang nhập…" / chờ phản hồi ngắn — không dùng cho tải màn |

- User chọn sẵn 1 trong 3, lock ghi `components.spinner`, agent dùng
  đúng kiểu đó cho toàn app. Cờ setup:
  `--spinner ring|ring-label|dots`.
- `dots` cấm dùng ngoài ngữ cảnh chat/đang nhập — 3 chấm nhảy trên màn
  tải dữ liệu trông như lỗi, không giống đang tải.

### 3c. Mobile vs web
- Mobile: spinner giữa màn phải nằm trên vùng nhìn thấy (trừ phần bị
  bottom nav che); khi mất mạng, spinner tự dừng sau 10 giây kèm báo
  lỗi — cấm xoay vô hạn khi đã mất kết nối.
- Web: spinner trong table/list thì đặt đúng ô đang tải, không đặt
  spinner toàn trang cho 1 ô nhỏ; con trỏ chuột không đổi thành
  chờ trên toàn màn.

### 3d. Chống AI hóa + Reduce Motion (S1–S10)
- S5/S6: cấm spinner gradient 7 màu, cấm 3 spinner cùng xoay trên 1 màn
  (mỗi vùng chờ 1 spinner; 1 màn có 3 vòng xoay là dấu hiệu AI).
- Reduce Motion: tắt xoay — spinner thành vòng tĩnh + chữ trạng thái
  đổi theo bước ("Đang tải…", "Sắp xong…"), hoặc opacity nhấp nhẹ
  100ms. `dots` khi Reduce Motion thì đứng yên, chỉ đổi chữ.
- S8: chụp màn 375px ở trạng thái đang tải — kiểm tra spinner không
  che nội dung, không lệch, chữ trạng thái không tràn.

---

## 4. Notification (thông báo trong app)

Danh sách thông báo còn lại trong app: user mở ra xem lại được, đánh
dấu đã đọc được, khác toast (báo thoáng qua rồi tự mất, xem
`references/toast.md`).

### 4a. Chuẩn thiết kế
- Cấu trúc 1 mục: icon Lucide 20 theo loại (VD `Heart`, `MessageCircle`,
  `ShoppingBag`, `AlertTriangle`) + tiêu đề 16/600 (tối đa 1 dòng) +
  mô tả 14/400 (tối đa 2 dòng) + thời gian tương đối 12
  (`--uniskin-muted`, VD "5 phút trước"). Mỗi mục cao ≥ 56, touch
  ≥ 44/48, bấm vào thì đi tới nội dung liên quan.
- Chưa đọc vs đã đọc — không chỉ dựa vào màu (WCAG): chưa đọc =
  tiêu đề 600 + chấm primary 8 ở trái + nền surface nhạt hơn 1 nấc;
  đã đọc = tiêu đề 400, không chấm, nền bg. VoiceOver/TalkBack đọc
  "Chưa đọc" / "Đã đọc".
- Badge số: trên icon chuông / tab thông báo, nền `--uniskin-error`,
  chữ trắng, contrast ≥ 4.5:1, tối đa hiện "99+", không hiện số 0,
  không hiện badge khi đã đọc hết.
- Hành vi:
  - Vuốt 1 mục sang trái (mobile): hiện "Đánh dấu đã đọc" / "Xóa".
    Bấm giữ 1 mục: chọn nhiều mục để đánh dấu / xóa hàng loạt.
  - Có nút "Đánh dấu tất cả đã đọc" ở đầu danh sách.
  - Không tự làm mới danh sách khi user đang đọc — có thông báo mới
    thì hiện dòng "Có 3 thông báo mới — bấm để xem", user bấm mới tải.
  - Empty state: icon Lucide `BellOff` + 1 dòng "Chưa có thông báo",
    không dùng ảnh minh họa rườm rà.
- Khi nào DÙNG: báo việc đã xảy ra liên quan tới user (ai bình luận,
  đơn hàng đổi trạng thái, nhắc hẹn).
- Khi nào KHÔNG DÙNG: quảng cáo / xin đánh giá 5 sao (cấm dùng
  notification để quảng cáo); lỗi nghiêm trọng cần quyết định ngay
  (dùng dialog); tin thoáng qua không cần xem lại (dùng toast).

### 4b. 3 style chọn sẵn (lock `components.notification`, mặc định `list`)
| Style (giá trị lock) | Tên gọi | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| `list` (mặc định) | Danh sách trong app | List dọc 1 cột, mới nhất lên đầu, không nhóm, có filter "Tất cả / Chưa đọc" ở đầu | Mọi app — đơn giản nhất |
| `grouped-day` | Nhóm theo ngày | Nhóm "Hôm nay / Hôm qua / Tuần này / Cũ hơn", mỗi nhóm có tiêu đề nhóm 13/600 + divider | App nhiều thông báo/ngày (mạng xã hội, bán hàng) |
| `unread-only` | Chỉ chưa đọc | Mặc định chỉ hiện chưa đọc; đã đọc chuyển sang tab "Đã đọc" riêng; badge đếm = số chưa đọc | App ít thông báo nhưng quan trọng (ngân hàng, công việc) — user không bị chìm trong tin cũ |

- User chọn sẵn 1 trong 3, lock ghi `components.notification`, agent dùng
  đúng kiểu đó cho toàn app. Cờ setup:
  `--notification list|grouped-day|unread-only`.
- `grouped-day`: tối đa 4 nhóm, nhóm "Cũ hơn" gộp tất cả quá 7 ngày —
  cấm nhóm theo từng ngày trong 1 tháng (list dài vô tận).

### 4c. Mobile vs web
- Mobile: danh sách là 1 màn riêng (mở từ icon chuông), vuốt để đánh
  dấu/xóa, kéo xuống để tải thêm (không tải vô hạn 1 lần — mỗi lần
  20 mục). Push notification ngoài app chỉ là đường dẫn vào danh
  sách này, không thay thế nó.
- Web: danh sách mở dạng popover neo vào icon chuông (rộng 360, cao
  tối đa 480, cuộn trong), bấm ra ngoài thì đóng; có link "Xem tất cả"
  mở màn danh sách đầy đủ.

### 4d. Chống AI hóa (S1–S10)
- S4: 1 mục thông báo chỉ 1 điểm nhấn — hoặc tiêu đề đậm (chưa đọc),
  hoặc icon loại; cấm mọi mục đều có icon màu + tiêu đề đỏ + badge.
- S7: nội dung thông báo phải là sự thật ("An đã bình luận: …"),
  cấm tiêu đề clickbait bịa ("Bạn sẽ không tin điều này!").
- S6: cấm list thông báo toàn icon giống nhau xếp đều như mẫu —
  icon phải theo đúng loại việc, không dùng 1 icon chung cho mọi mục.

---

## 5. Agent làm như thế nào khi user gọi
- `UniSkin tooltip` → tooltip theo style đã lock (`short-dark` mặc định).
- `UniSkin tooltip titled` / `tooltip with-shortcut` → đổi kiểu tooltip
  cho toàn app, ghi vào lock `components.tooltip`, chạy
  `generate_tokens.py` + `UniSkin check`.
- `UniSkin popover` → popover theo style đã lock (`action-menu` mặc định);
  trên mobile tự thành bottom sheet (§2c).
- `UniSkin popover titled-card` / `popover filter-panel` → đổi kiểu
  popover cho toàn app, ghi vào lock `components.popover`.
- `UniSkin spinner` → spinner theo style đã lock (`ring` mặc định).
- `UniSkin spinner ring-label` / `spinner dots` → đổi kiểu spinner cho
  toàn app, ghi vào lock `components.spinner`. `dots` chỉ dùng trong
  chat/đang nhập.
- `UniSkin notification` → danh sách thông báo theo style đã lock
  (`list` mặc định).
- `UniSkin notification grouped-day` / `notification unread-only` → đổi
  kiểu notification cho toàn app, ghi vào lock `components.notification`.
- Không tự biến tooltip thành popover (tooltip không chứa nút);
  không tự dùng notification để quảng cáo; không để spinner xoay quá
  10 giây không lối thoát.
- Kiểm tra: contrast ≥ 4.5:1, touch ≥ 44/48, motion 150–300ms,
  Reduce Motion, icon Lucide, không hex lẻ ngoài token.
