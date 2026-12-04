# Nút & Phản hồi — Ghost Button / Danger Button / Button Loading

Gọi: `UniSkin ghost`, `UniSkin danger`, `UniSkin loading-button`.

Ba thành phần này là họ nút thứ cấp: nút chính (primary) đã lock theo style,
3 thành phần dưới đây là cách nút "lùi xuống" mà vẫn bấm được, và cách nút
báo "đang chạy" mà không để user bấm 2 lần. Mọi số đo dưới đây lấy từ token
đã lock, không hard-code.

## 0. Chuẩn chung cho cả 3 (áp cho mọi style)
- Chiều cao nút: lớn 52, vừa 48 (mặc định), nhỏ 40. Nút nhỏ 40 vẫn phải có
  vùng chạm ≥ 44×44pt iOS / 48×48dp Android — bù bằng padding vô hình
  (hit slop), không thu nhỏ vùng chạm theo mắt nhìn.
- Chữ nút: token `--uniskin-font-button` (16), weight 600, tối đa 1 dòng,
  không viết hoa toàn bộ, không dùng câu dài làm label nút.
- Icon (nếu có): 1 icon Lucide duy nhất, size 20, stroke 2, cách chữ 8.
  Cấm emoji / icon text. Icon không bao giờ đứng một mình thay label,
  trừ nút icon-only có label ẩn cho VoiceOver/TalkBack.
- Padding ngang: 16 (nhỏ), 20 (vừa), 24 (lớn). Khoảng cách giữa 2 nút
  kề nhau ≥ 12; nút dọc xếp chồng cách nhau ≥ 12.
- Radius: token `--uniskin-radius-button` theo style đã lock, giống nhau
  cho cả 3 loại nút trên cùng 1 màn — cấm mỗi nút 1 bo góc.
- Contrast: chữ trên nút ≥ 4.5:1 với nền nút; viền nút ≥ 3:1 với nền màn
  (UI component, WCAG 2.2 AA). Màu / radius / spacing chỉ lấy từ token.
- Motion: đổi trạng thái (hover/press) 150–200ms, easing hệ thống.
  Tôn trọng Reduce Motion: tắt scale/spring, chỉ đổi màu tức thì.
- Trạng thái tắt (disabled): opacity 40%, không nhận chạm, không đổi
  màu khi hover, VoiceOver/TalkBack đọc "không khả dụng". Cấm dùng nút
  tắt mà không nói vì sao tắt — có chữ giải thích hoặc tooltip bên cạnh.
- 1 màn chỉ 1 điểm nhấn duy nhất (S4): primary là điểm nhấn thì ghost /
  danger / loading đều phải lùi xuống, không tranh màu, tranh bóng,
  tranh kích thước với nút chính.

---

## 1. Ghost Button (nút ma / nút phụ)

Nút trong suốt, không nền đặc — dùng cho hành động phụ, hành động quay lại,
hành động "để sau". Nút phụ càng nhẹ thì nút chính càng nổi.

### 1a. Chuẩn thiết kế
| Trạng thái | Nền | Viền | Chữ / icon |
|---|---|---|---|
| Mặc định | Trong suốt | 1px `--uniskin-border` | `--uniskin-text`, 600 |
| Hover (web) | `--uniskin-surface` | `--uniskin-border`, đậm hơn 1 nấc | `--uniskin-text` |
| Chạm / pressed | `--uniskin-surface` + tối thêm 1 nấc | `--uniskin-border` | `--uniskin-text` |
| Focus (bàn phím) | Trong suốt | 2px `--uniskin-primary` (focus ring, thấy rõ) | `--uniskin-text` |
| Tắt | Trong suốt | 1px `--uniskin-border` ở 40% | `--uniskin-muted` ở 40% |
| Lỗi (khi cần, VD form sai) | Trong suốt | 1px `--uniskin-error` | `--uniskin-error` + icon Lucide `AlertCircle` |

- Không dùng màu primary làm nền ghost — ghost nổi bằng viền và chữ,
  không nổi bằng màu.
- Ghost không bao giờ là nút duy nhất trên màn có hành động quan trọng
  (VD màn thanh toán chỉ có ghost "Thanh toán" là sai — hành động chính
  phải là primary).
- Khi nào DÙNG: Hủy / Quay lại / Xem thêm / Bỏ qua / hành động thứ 2
  sau nút chính.
- Khi nào KHÔNG DÙNG: hành động chính của màn; hành động nguy hiểm
  (dùng danger, §2); chỗ nền đã lộn xộn (ảnh, gradient) vì viền mỏng
  sẽ chìm — lúc đó dùng nút nền surface đặc.

### 1b. 3 style chọn sẵn (lock `components.ghostButton`, mặc định `bordered`)
| Style (giá trị lock) | Tên gọi | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| `bordered` (mặc định) | Viền mờ, chữ đậm | Viền 1px `--uniskin-border`, chữ `--uniskin-text` 600, nền trong suốt | Mọi app, mọi màn — an toàn nhất |
| `text-only` | Chỉ chữ + icon, không viền | Không viền, không nền; chữ `--uniskin-primary` 600; hover mới hiện nền surface nhạt | Hành động phụ rất nhẹ: "Bỏ qua", "Xem tất cả", link-dạng-nút trong form |
| `tinted` | Nền mờ nhạt | Nền surface pha primary ở 8% (token accent nhạt), không viền, chữ `--uniskin-primary` | App soft / trẻ, nút phụ cần thấy rõ hơn `text-only` nhưng vẫn dưới primary |

- User chọn sẵn 1 trong 3, lock ghi `components.ghostButton`, agent dùng
  đúng kiểu đó cho toàn app; đổi kiểu không đổi style/palette.
  Cờ setup: `--ghost-button bordered|text-only|tinted`.
- `text-only` cấm dùng cho hành động cần thấy rõ (Hủy trong dialog
  xác nhận phải là `bordered` trở lên, để user không bấm nhầm).

### 1c. Mobile vs web
- Mobile: không có hover — trạng thái pressed phải thấy rõ ngay
  (nền tối thêm + scale không quá 98%, 150ms). Ghost đặt trong tầm
  ngón cái khi là hành động phụ hay dùng.
- Web: có hover + focus-visible bằng bàn phím (Tab tới phải thấy ring
  2px primary). Ghost dạng `text-only` trên web cần underline khi hover
  để phân biệt với chữ thường.

### 1d. Chống AI hóa (S1–S10)
- S4: ghost là "lùi xuống" — cấm ghost viền đậm + bóng + chữ màu nổi
  cùng lúc, vì như vậy nó thành nút chính thứ 2.
- S5/S6: cấm gradient nền, cấm glassmorphism, cấm 3 ghost giống hệt
  nhau xếp đều như card mẫu. Ghost khác nhau bằng vị trí + label,
  không khác nhau bằng trang trí.
- S3: accent (primary) chỉ xuất hiện ở chữ của `text-only` / `tinted`,
  không xuất hiện ở viền + nền + chữ cùng lúc.

---

## 2. Danger Button (nút nguy hiểm)

Nút cho hành động không quay lại được: xóa, hủy vĩnh viễn, gỡ kết nối,
đăng xuất khỏi mọi thiết bị. Màu đỏ là tín hiệu, không phải trang trí.

### 2a. Chuẩn thiết kế
- Màu: token `--uniskin-error` (mẫu Ocean: `#DC2626`). Chữ trắng
  `--uniskin-on-primary` trên nền error đạt ≈ 4.8:1 (≥ 4.5:1).
  Kiểu viền: chữ `--uniskin-error` trên nền surface cũng ≥ 4.5:1
  (kiểm lại bằng `UniSkin check` sau khi đổi palette — palette khác
  có thể fail, fail thì không được dùng).
- Không truyền thông tin chỉ bằng màu (WCAG): danger luôn có icon
  Lucide đi kèm — `Trash2` (xóa), `AlertTriangle` (cảnh báo),
  `LogOut` (đăng xuất) — và label nói rõ hành động ("Xóa vĩnh viễn",
  không ghi chung chung "Đồng ý" / "OK").
- Trạng thái:

| Trạng thái | Nền | Viền | Chữ / icon |
|---|---|---|---|
| Mặc định | Theo style §2b | Theo style §2b | Theo style §2b |
| Hover (web) | Đậm hơn 1 nấc (error tối thêm) | Đậm theo | Trắng / `--uniskin-error` theo style |
| Chạm / pressed | Đậm hơn 1 nấc | Đậm theo | Như hover |
| Focus | Như mặc định + ring 2px `--uniskin-error` | — | Như mặc định |
| Tắt | Surface, không nhận chạm | `--uniskin-border` | `--uniskin-muted` 40% |
| Loading (đang xóa) | Như mặc định, spinner trắng/đỏ | — | Xem §3, cấm bấm 2 lần |

- **Luật bắt buộc — xác nhận trước khi chạy:** bấm danger KHÔNG bao giờ
  chạy ngay. Luôn mở 1 bước xác nhận (dialog / bottom sheet): ghi rõ
  sẽ mất cái gì, không khôi phục được ra sao; nút xác nhận ghi đúng
  hành động ("Xóa vĩnh viễn"); nút an toàn ("Giữ lại" / "Hủy") là
  mặc định focus, bấm Esc / vuốt xuống thì hủy. Style `text-only-2step`
  (§2b) là dạng xác nhận 2 bước ngay trên nút, các style còn lại xác
  nhận bằng dialog.
- Khi nào DÙNG: chỉ hành động phá hủy / không khôi phục được.
- Khi nào KHÔNG DÙNG: hành động thường (dùng primary/ghost); hành động
  có thể hoàn tác (dùng primary + toast "Đã xóa — Hoàn tác"); 2 nút
  danger trên cùng 1 màn; danger làm nút chính của màn (trừ màn "Xóa
  tài khoản" thì nó là nội dung của màn, vẫn cần xác nhận).

### 2b. 3 style chọn sẵn (lock `components.dangerButton`, mặc định `solid`)
| Style (giá trị lock) | Tên gọi | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| `solid` (mặc định) | Đỏ đặc | Nền `--uniskin-error`, chữ trắng, icon trắng, không viền | Hành động nguy hiểm chính trong dialog xác nhận / màn cài đặt |
| `outlined` | Viền đỏ + chữ đỏ | Nền trong suốt, viền 1px `--uniskin-error`, chữ + icon `--uniskin-error` | Nút xóa đặt cạnh nút chính (VD trong list / card), cần thấy nhưng không lấn primary |
| `text-only-2step` | Chỉ chữ đỏ, xác nhận 2 bước | Không nền, không viền, chữ `--uniskin-error` 600 + icon; bấm lần 1 nút đổi thành "Bấm lại để xóa" + đếm ngược 3 giây rồi tự về trạng thái cũ | Nút xóa trong list dài / màn hẹp, không đủ chỗ mở dialog; lần 1 chỉ là "hỏi lại", lần 2 mới chạy |

- User chọn sẵn 1 trong 3, lock ghi `components.dangerButton`, agent dùng
  đúng kiểu đó cho toàn app. Cờ setup:
  `--danger-button solid|outlined|text-only-2step`.
- `text-only-2step`: lần bấm 1 phải đổi label + đổi màu nền nhạt error
  (không chỉ đổi màu chữ) để user mù màu vẫn thấy đã sang bước 2;
  quá 3 giây không bấm lần 2 thì tự hủy trạng thái chờ.

### 2c. Mobile vs web
- Mobile: danger luôn xác nhận bằng bottom sheet (ngón cái với tới nút
  "Giữ lại" dễ hơn nút xóa); cấm đặt nút xóa ngay sát nút chính
  (cách nhau ≥ 12, khác hẳn về màu + vị trí).
- Web: xác nhận bằng dialog giữa màn, focus mặc định ở nút an toàn
  ("Giữ lại"), Enter không kích hoạt xóa, phải Tab sang nút xóa mới
  bấm được. `text-only-2step` trên web thêm gợi ý "Bấm lại để xác nhận".

### 2d. Chống AI hóa (S1–S10)
- S4: 1 màn tối đa 1 danger. 2 nút đỏ trên 1 màn là dấu hiệu AI —
  màn nào cũng đỏ chót, không biết đâu là nguy hiểm thật.
- S5/S6: cấm gradient đỏ, cấm bóng đỏ rực, cấm icon cảnh báo trang trí
  khắp màn. Đỏ chỉ xuất hiện ở đúng nút + đúng dòng cảnh báo.
- S7: chữ xác nhận phải ghi đúng thứ sẽ mất ("Xóa 12 ảnh", "Xóa tài
  khoản vĩnh viễn") — cấm ghi chung chung "Hành động này rất nguy hiểm!".

---

## 3. Button Loading (nút đang chạy)

Nút trong trạng thái đang thực thi: đang lưu, đang gửi, đang tải lên.
Mục đích duy nhất: cho user biết "đã nhận, đang làm, đừng bấm nữa".

### 3a. Chuẩn thiết kế
- Spinner: 1 vòng xoay Lucide `LoaderCircle` (hoặc vòng tự vẽ theo
  token), size 16 (nút nhỏ) / 20 (nút vừa, lớn), stroke 2.5, màu
  giống màu chữ của nút (trắng trên primary/error, primary trên ghost).
  Tốc độ xoay 800ms/vòng, linear, lặp vô hạn.
- Nút loading LUÔN ở trạng thái tắt: không nhận chạm, không nhận bấm
  phím, không nhận submit lại. **Cấm bấm 2 lần** — submit 2 lần gây
  trùng đơn / trùng bài / trùng thanh toán. Agent chặn ở cả UI
  (disable nút) lẫn logic (ignore lần submit thứ 2 khi đang chạy).
- Không nhảy layout: nút giữ nguyên chiều cao + chiều rộng khi chuyển
  sang loading (spinner chiếm đúng chỗ icon cũ, hoặc chiếm slot 20 đã
  chừa sẵn). Cấm nút đang loading tự dài ra / ngắn lại làm nội dung
  xung quanh nhảy.
- Label: giữ nguyên label cũ + spinner ở trước (style mặc định), hoặc
  đổi sang động từ tiếp diễn đúng việc đang làm ("Đang lưu…",
  "Đang gửi…") — cấm đổi sang label khác hẳn việc đang làm.
- Timeout: quá 10 giây chưa xong → tự chuyển sang trạng thái lỗi:
  nút về mặc định + toast/dialog "Mất mạng, thử lại" + nút "Thử lại".
  Cấm để spinner xoay vô hạn không lối thoát.
- Trạng thái:

| Trạng thái | Biểu hiện |
|---|---|
| Mặc định | Nút thường (primary/ghost/danger) |
| Loading | Spinner + label, nút tắt, không nhận chạm |
| Loading > 3 giây | Thêm chữ trạng thái nhỏ dưới nút hoặc đổi label ("Đang tải ảnh 2/5…") |
| Lỗi / timeout | Nút về mặc định + báo lỗi rõ cách sửa (toast hoặc chữ đỏ + icon) |
| Xong | Nút về mặc định, hoặc chuyển màn / toast success — không giữ spinner sau khi xong |

- Khi nào DÙNG: mọi hành động cần chờ server / xử lý (lưu, gửi, đăng nhập,
  tải lên, thanh toán). Nút nào gọi API thì nút đó phải có loading.
- Khi nào KHÔNG DÙNG: hành động tức thì (chuyển màn, mở menu, chọn tab);
  tác vụ nền không do user bấm (dùng spinner riêng, xem
  `references/tooltip-popover.md` §3); chờ quá 10 giây thì dùng màn
  loading / progress có % thay vì nút loading.

### 3b. 3 style chọn sẵn (lock `components.buttonLoading`, mặc định `spinner-label`)
| Style (giá trị lock) | Tên gọi | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| `spinner-label` (mặc định) | Spinner trái + chữ giữ nguyên | Spinner 20 ở vị trí icon, label không đổi, nút giữ nguyên kích thước | Mọi nút — an toàn nhất, user không hoang mang vì chữ không đổi |
| `spinner-verb` | Spinner thay icon, chữ đổi thành đang làm | Label đổi sang "Đang lưu…" / "Đang gửi…", spinner thay icon cũ | Nút cần user biết rõ đang ở bước nào (đăng bài, thanh toán) |
| `collapse-circle` | Nút thu lại thành vòng tròn spinner | Nút thu ngang về đúng chiều cao (VD 48×48), chỉ còn spinner ở giữa, label ẩn | Nút đứng một mình giữa màn / cuối form, không có nội dung kề bên bị nhảy layout |

- User chọn sẵn 1 trong 3, lock ghi `components.buttonLoading`, agent dùng
  đúng kiểu đó cho toàn app. Cờ setup:
  `--button-loading spinner-label|spinner-verb|collapse-circle`.
- `collapse-circle` cấm dùng khi nút nằm trong hàng có nút khác (thu lại
  làm nút bên cạnh nhảy chỗ) và cấm dùng khi label mang thông tin quan
  trọng (VD "Thanh toán 250.000đ" — thu lại thì user không thấy số tiền).

### 3c. Mobile vs web
- Mobile: ngón tay dễ bấm đúp — chặn bấm 2 lần là bắt buộc, không phải
  tùy chọn. Spinner 20, label tối thiểu 16 để đọc được khi tay che.
  Mất mạng giữa chừng: nút loading phải tự hồi về kèm báo lỗi, cấm
  kẹt ở spinner khi app đã mất kết nối.
- Web: thêm chặn Enter / Space gửi lại form khi đang loading; con trỏ
  chuột thành `not-allowed` trên nút loading; tooltip "Đang xử lý…"
  khi hover nút đang loading (xem `references/tooltip-popover.md` §1).

### 3d. Chống AI hóa (S1–S10)
- S4: loading không phải điểm nhấn mới — spinner cùng màu chữ nút,
  cấm spinner gradient 7 màu, cấm nút loading phát sáng / nhấp nháy.
- S6: cấm skeleton + spinner + shimmer xếp chồng cùng lúc trên 1 màn
  (3 kiểu chờ cùng xuất hiện là dấu hiệu AI). 1 chờ = 1 kiểu báo.
- S8: chụp màn 375px ở trạng thái loading để kiểm tra nút không nhảy
  layout, chữ không tràn khi đổi sang "Đang…".

---

## 4. Agent làm như thế nào khi user gọi
- `UniSkin ghost` → ghost button theo style đã lock (`bordered` mặc định).
- `UniSkin ghost text-only` / `ghost tinted` → đổi kiểu ghost cho toàn app,
  ghi vào lock `components.ghostButton`, chạy `generate_tokens.py` +
  `UniSkin check`.
- `UniSkin danger` → danger button theo style đã lock (`solid` mặc định),
  luôn kèm bước xác nhận (§2a).
- `UniSkin danger outlined` / `danger text-only-2step` → đổi kiểu danger
  cho toàn app, ghi vào lock `components.dangerButton`.
- `UniSkin loading-button` → nút loading theo style đã lock
  (`spinner-label` mặc định), chặn bấm 2 lần.
- `UniSkin loading-button spinner-verb` / `loading-button collapse-circle`
  → đổi kiểu loading cho toàn app, ghi vào lock `components.buttonLoading`.
- Không tự thêm danger vào màn chưa có xác nhận; không tự biến primary
  thành ghost để "cho nhẹ" — đổi loại nút là đổi ý nghĩa, phải hỏi user
  hoặc theo đúng luật §1–§3.
- Kiểm tra: contrast chữ/nút ≥ 4.5:1, touch ≥ 44/48, motion 150–300ms,
  Reduce Motion, icon Lucide, không hex lẻ ngoài token.
