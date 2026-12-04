# Color System — Phối màu có tương phản, có nổi bật

Luật này là một phần của luật Global trong SKILL.md. Agent vi phạm thì fail.

## 1. Quy chuẩn bắt buộc — WCAG 2.2 AA
- Text thường ≥ **4.5:1**, text lớn (≥24px, hoặc ≥19px bold) ≥ **3:1**, UI component / icon / border ≥ **3:1**. AAA là 7:1 / 4.5:1, không bắt buộc.
- Ngưỡng là giới hạn cứng, **không làm tròn**: 4.49:1 là FAIL.
- Đo foreground trên đúng background nó đang nằm trên, không đo trên nền trắng chung chung.
- Màu không bao giờ là tín hiệu duy nhất (lỗi phải có icon + chữ, không chỉ đỏ).

## 2. Quy tắc vàng — M3: mỗi màu phải đi với màu `on-` của nó
- `primary` → chữ/icon trên nó phải là `on-primary` (thường là trắng, đã tính contrast).
- `surface` → `on-surface` cho text chính, `on-surface-variant` cho text phụ.
- `primary-container` → `on-primary-container`, `error` → `on-error`, v.v.
- **CẤM:** chữ `primary` đặt trên `secondary-container`, chữ sáng đặt trên nền sáng, chữ tối đặt trên nền tối, chữ accent nhạt đặt trên nền pastel.
- Ví dụ lỗi kinh điển: text màu sáng trên nền sáng — luôn FAIL, không có ngoại lệ vì "nhìn đẹp".

## 3. Phối màu — 60-30-10 + harmony
- **60%** dominant: nền / bề mặt lớn, ít bão hòa nhất, thường là neutral (trắng / off-white / xám nhạt).
- **30%** secondary: card, header, section — hài hòa (analogous, ±30–60°) hoặc tương phản sạch (complementary).
- **10%** accent: chỉ cho CTA, link, badge quan trọng. Accent xuất hiện khắp nơi thì mất tác dụng chỉ hướng.
- Harmony:
  - Complementary 180°: tương phản cao, cho CTA trên nền.
  - Analogous 30–60°: êm, gắn kết, cho editorial / dashboard.
  - Split-complementary 180°±30°: linh hoạt nhất cho UI, tương phản mà không chói.
  - Triadic 120°: vui, khó cân bằng, chỉ dùng 1 màu dẫn.
  - Monochromatic: 1 hue, khác lightness — an toàn nhất cho interface.
- Giữ saturation trong khoảng 20% giữa các màu trong scheme, trừ 1 điểm nhấn bão hòa cố ý. Hai màu hợp hue nhưng lệch saturation mạnh sẽ vẫn chói.

## 3b. Accent xuất hiện ở đâu — luật placement (học Stripe / Linear)
Token chỉ nói accent là màu gì; luật này nói accent được xuất hiện ở đâu:
- Accent CHỈ ở: CTA chính, link, trạng thái active, focus ring. Tối đa 1 lần / viewport trên màn marketing.
- Accent KHÔNG ở: nền lớn, body text, card thường, icon trang trí lặp lại.
- 1 màn có 2 accent khác nhau = fail, phải gộp về 1 accent duy nhất.
- Nền và chữ không dùng accent; accent là dấu câu, không phải câu văn.

## 4. Quy trình agent phải làm khi chọn / đổi màu
1. Chọn 1 màu chủ (seed) → sinh tonal palette 0–100 → gán role theo M3 (light: primary tone 40, on-primary 100; dark: primary 80, on-primary 20).
2. Gán đủ cặp: bg/text, surface/on-surface, primary/on-primary, muted phải đạt 4.5:1 trên bg.
3. Tính contrast bằng công thức WCAG (không ước bằng mắt). Script kiểm tra có trong skill.
4. Nếu FAIL: tối màu chữ / tối màu primary, hoặc đổi nền — không giảm yêu cầu.
5. Kiểm tra ở cả nắng / màn hình rẻ / Reduce Motion: text vẫn đọc được, CTA vẫn nổi bật.

## 5. 8 style đã kiểm chứng (trong `tokens/skins.json`, v0.1.0 + 3 style mới 01/12/2026)
Tất cả đã đo thật bằng công thức WCAG, text/bg và trắng/primary đều ≥ 4.5:1 sau khi sửa. C8 trong `scripts/check.py` kiểm lại toàn bộ 8 style mỗi lần chạy.

| Skin | bg / text | primary / on-primary (trắng) | muted / bg | Ghi chú |
|---|---|---|---|---|
| clean | #FFFFFF / #0F172A — 17.85:1 | #2563EB — 5.17:1 | #64748B — 4.76:1 | Xanh dương an toàn nhất |
| bold | #FFF7E6 / #111111 — 17.71:1 | #C2410C — 5.18:1 | #5B5B5B — 7.20:1 | Cam đậm, không dùng #FF6B00 làm chữ/nút vì chỉ 2.86:1 — chỉ để làm accent trang trí |
| soft | #EEF4FF / #1E293B — 13.25:1 | #4F46E5 — 6.29:1 | #475569 — 6.86:1 | Tím-indigo đậm thay cho #7C6CFF nhạt (trước chỉ 3.86:1); muted đã tối thành #475569 |
| editorial | #FFFFFF / #111111 — 18.88:1 | #111111 — 18.88:1 | #6B7280 — 4.83:1 | Đen/trắng, tương phản cao nhất |
| pro | #F8FAFC / #0F172A — 17.06:1 | #0F2A5C — 13.94:1 | #64748B — 4.76:1 | Navy đậm, hợp app công việc |
| warm | #FFF8F0 / #292524 — 14.40:1 | #9A3412 — 7.31:1 | #57534E — 7.24:1 | Cam đất ấm, title serif nhẹ; khác soft (pastel lạnh + glass) |
| mono | #FFFFFF / #111111 — 18.88:1 | #111111 — 18.88:1 | #525252 — 7.81:1 | Đen trắng, radius 0; accent xanh #2563EB duy nhất chỉ cho CTA |
| vivid | #FDF4FF / #3B0764 — 13.97:1 | #BE185D — 6.04:1 | #44403C — 9.57:1 | Hồng đậm rực nhưng chỉ CTA dùng primary; accent #C026D3 (4.71:1) chỉ trang trí, không làm chữ nhỏ |

Lịch sử sửa: bold và soft ban đầu FAIL (primary nhạt, muted nhạt) — đã sửa primary/muted tối lại, giữ màu sáng chỉ làm accent trang trí, không làm chữ.

## 6. 10 palette mẫu cho user tự phối (đều theo 60-30-10)
4 palette gốc + 6 palette mới (01/12/2026). Mỗi palette mới đều đã đo thật bằng công thức WCAG: primary trên nền trắng và muted trên nền trắng đều ≥ 4.5:1.

- **Ocean:** bg #F0F9FF, text #0C4A6E, primary #0369A1 (trắng trên primary ~5.9:1), accent #0EA5E9 chỉ cho icon lớn.
- **Forest:** bg #F0FDF4, text #14532D, primary #15803D, accent #22C55E chỉ trang trí.
- **Sunset:** bg #FFF7ED, text #431407, primary #C2410C, accent #F59E0B chỉ trang trí.
- **Mono:** bg #FFFFFF, text #111111, primary #111111, accent 1 màu duy nhất (ví dụ #2563EB) cho CTA.
- **Rose:** bg #FFF1F2, text #4C0519, primary #BE123C (trắng/primary 6.29:1), muted #57534E (7.63:1), accent #FDA4AF chỉ trang trí. Hợp app làm đẹp / hẹn hò.
- **Teal:** bg #F0FDFA, text #134E4A, primary #0F766E (5.47:1), muted #44403C (10.27:1), accent #2DD4BF chỉ trang trí. Hợp app sức khỏe / năng suất.
- **Lavender:** bg #F5F3FF, text #2E1065, primary #6D28D9 (7.10:1), muted #44403C (10.27:1), accent #A78BFA chỉ trang trí. Hợp app học hành / trẻ em.
- **Honey:** bg #FFFBEB, text #451A03, primary #92400E (7.09:1), muted #57534E (7.63:1), accent #FBBF24 chỉ trang trí. Hợp app ăn uống / cà phê.
- **Mint:** bg #F0FDF4, text #052E16, primary #166534 (7.13:1), muted #44403C (10.27:1), accent #4ADE80 chỉ trang trí. Hợp app tài chính / môi trường.
- **Graphite:** bg #F8FAFC, text #0F172A, primary #334155 (10.35:1), muted #475569 (7.58:1), accent #94A3B8 chỉ trang trí. Hợp app công việc / dữ liệu.
- Quy tắc cho palette mới: 1 neutral làm nền, 1 màu đậm làm text, 1 màu đậm làm primary, accent sáng chỉ dùng cho đồ họa lớn, không dùng làm chữ nhỏ.

## 7. Nền màu có công tắc bật/tắt (user chốt 01/12/2026 ~00:05)
- Mặc định **TẮT**: nền trắng #FFFFFF. Không phải lúc nào cũng cần nền màu — nền trắng cũng rất đẹp, sạch, dễ đọc.
- Chỉ bật nền màu của palette khi user yêu cầu rõ (VD "cho nền màu hồng nhạt" / `bg=color`).
- Khi bật: `colors.bg` = màu bg của palette đã chọn (VD Rose #FFF1F2, Honey #FFFBEB), và phải đo lại contrast: text/bg và muted/bg vẫn ≥ 4.5:1 trên đúng nền màu đó (không đo trên nền trắng chung chung). Nếu FAIL thì tối text/muted lại hoặc đổi nền nhạt hơn.
- Khi tắt: `colors.bg` = #FFFFFF, các màu text/muted/primary đo trên nền trắng như bảng §5.
- Lock ghi rõ: `background: {mode: "white"|"color", color: "#FFFFFF"|<màu bg palette>}`. C1 trong `scripts/check.py` kiểm tra mode hợp lệ và mode=white thì color phải là #FFFFFF.

## 8. Custom colors — lớp đè lên palette (user chốt 01/12/2026 ~00:08)
- User được tự chọn 6 màu: text, background, border, button, primary, secondary.
  Thiếu màu nào thì lấy theo palette/style đang lock — custom không thay palette gốc,
  chỉ đè lên những màu user chỉ định.
- Ngưỡng đo (C9 trong `scripts/check.py`): text/bg, trắng/primary, trắng/button,
  muted/bg ≥ 4.5:1; border phải thấy rõ trên nền (border/bg ≥ 1.3:1); trắng/secondary
  ≥ 4.5:1 khi có custom secondary. Secondary chỉ dùng cho điểm nhấn phụ, không làm
  chữ nhỏ, không tranh với primary.
- Fail contrast thì agent phải báo rõ + gợi ý màu gần nhất đạt chuẩn (giữ nguyên tông,
  tối dần tới khi đạt 4.5:1) — cấm im lặng dùng màu fail. Chi tiết đầy đủ:
  `references/custom-colors.md`.

## 9. Style + palette merge — ai thắng cái gì (luật chốt 01/12/2026)
Style và palette là 2 trục độc lập, gộp lại mới thành lock:
- **Palette thắng về MÀU:** `bg`, `surface`, `text`, `muted`, `primary`, `accent` lấy từ palette đã chọn. Đổi palette = đổi toàn bộ màu app, bố cục giữ nguyên. 10 palette có sẵn dưới dạng dữ liệu trong `tokens/skins.json` (khóa `palettes`) để `scripts/setup.py` đọc — không ghi palette chỉ bằng chữ trong doc.
- **Style thắng về BỐ CỤC / RADIUS / MOTION / FONT:** vị trí nút, bố cục màn, bo góc, bóng, duration/easing, font chữ, kích thước chữ lấy từ style đã chọn. Đổi style = đổi toàn bộ hình dáng app, màu giữ nguyên.
- **Công tắc nền màu thắng `bg`:** `bg=white` (mặc định) thì `colors.bg` = #FFFFFF bất kể palette; `bg=color` thì `colors.bg` = màu bg của palette. Đo contrast lại trên đúng nền đang dùng.
- **Công tắc shadow thắng bóng của style:** `shadow=on` (mặc định) thì dùng bóng của style; `shadow=off` thì toàn app phẳng, token shadow = none — xem §10.
- **Kiểu border là lựa chọn của user, không nằm trong style hay palette:** đổi kiểu border (full/top/bottom/left/right/none) hay độ dày (1/2/3px) không đổi style, palette hay màu — xem §11.
- **Custom colors thắng cả hai** (chỉ 6 màu user chỉ định) — xem §8.
- Ví dụ: style `clean` + palette `Ocean` = bố cục clean (CTA full-width đáy, radius 12, fade 200ms) với màu Ocean (primary #0369A1, text #0C4A6E). Đổi sang palette `Honey` thì vẫn bố cục clean, chỉ màu đổi sang cam đất.

## 10. Công tắc shadow + 4 kiểu bóng đổ (user chốt 01/12/2026 ~00:27, 00:31)
- **Bóng mặc định NHẸ (Tuấn chốt 01/12/2026 ~00:31):** không style nào được bóng nặng — blur nhỏ, offset nhỏ, opacity thấp (tối đa 0.10 ở medium). Giá trị gốc (kiểu soft) từng style, lưu trong `tokens/skins.json` (mỗi style có `shadow.light` / `shadow.medium` riêng) và copy vào lock khi `setup.py` chạy:
  | Style | light (cũ → mới) | medium (cũ → mới) |
  |---|---|---|
  | clean | `0 1px 2px rgba(15,23,42,0.08)` → `0 1px 2px rgba(15,23,42,0.06)` | `0 4px 16px rgba(15,23,42,0.12)` → `0 2px 8px rgba(15,23,42,0.08)` |
  | bold | như clean (cũ) → `0 1px 3px rgba(15,23,42,0.08)` | như clean (cũ) → `0 4px 12px rgba(15,23,42,0.10)` |
  | soft | như clean (cũ) → `0 1px 2px rgba(15,23,42,0.05)` | như clean (cũ) → `0 2px 10px rgba(15,23,42,0.07)` |
  | editorial | như clean (cũ) → `0 1px 2px rgba(15,23,42,0.04)` | như clean (cũ) → `0 1px 4px rgba(15,23,42,0.06)` |
  | pro | như clean (cũ) → `0 1px 2px rgba(15,23,42,0.05)` | như clean (cũ) → `0 2px 6px rgba(15,23,42,0.07)` |
  | warm | như clean (cũ) → `0 1px 2px rgba(15,23,42,0.05)` | như clean (cũ) → `0 2px 10px rgba(15,23,42,0.08)` |
  | mono | như clean (cũ) → `none` (không bóng) | như clean (cũ) → `none` (không bóng) |
  | vivid | như clean (cũ) → `0 1px 3px rgba(15,23,42,0.06)` | như clean (cũ) → `0 3px 10px rgba(15,23,42,0.09)` |
  Trước đây mọi style dùng chung 1 cặp bóng (light `0 1px 2px rgba(15,23,42,0.08)`, medium `0 4px 16px rgba(15,23,42,0.12)`); giờ mỗi style có bóng riêng, nhẹ hơn, và light luôn < medium.
- Mặc định **BẬT** (`shadow=on`): dùng bóng của style đã lock — clean bóng nhẹ, bold bóng nhẹ vừa (mạnh nhất trong 8 style nhưng vẫn nhẹ), soft bóng mềm, editorial gần như không bóng, pro bóng rất nhẹ, warm bóng mềm ấm, mono không bóng, vivid bóng nhẹ vừa.
- Tắt (`shadow=off`): toàn app **phẳng hoàn toàn** — không bóng ở thẻ, nút, ô nhập, bottom sheet, FAB; phân tách các lớp bằng viền (token border) và khoảng trắng thay vì bóng. Tắt bóng không đổi màu, radius hay bố cục.
- **4 kiểu bóng đổ** (Tuấn chốt 01/12/2026 ~00:31) — chọn 1 kiểu cho toàn app, ghi vào lock `shadow: {mode: "on"|"off", style: "soft"|"lifted"|"tinted"|"hard"}` (mặc định `soft`):
  | Kiểu | Hiệu ứng | Cách sinh (từ bóng gốc soft của style) |
  |---|---|---|
  | `soft` (Nhẹ, mặc định) | mờ nhẹ, blur nhỏ, opacity thấp | dùng nguyên bóng gốc của style |
  | `lifted` (Nổi) | bóng rõ hơn, card nổi lên | light: y+2, blur×2, alpha+0.04; medium: y+4, blur+8, alpha+0.04 |
  | `tinted` (Màu) | bóng nhuốm màu primary của palette | cùng hình học với soft, màu rgba = primary của palette (alpha+0.02) |
  | `hard` (Cứng) | bóng lệch góc, không blur, kiểu brutalist — cho Mono | light `2px 2px 0 <màu text>`, medium `4px 4px 0 <màu text>`; style mono (gốc none) thì dùng `#111111` |
  Đổi kiểu bằng `UniSkin shadow soft` / `lifted` / `tinted` / `hard`, hoặc lúc setup: `python3 scripts/setup.py --style <id> --palette <tên> --shadow-style <kiểu> --root <project>`.
- Lock ghi rõ: `shadow: {mode: "on"|"off", style: "soft"|"lifted"|"tinted"|"hard"}`. Tạo lock bằng `python3 scripts/setup.py --style <id> --palette <tên> --shadow off --root <project>`; đổi sau khi lock bằng `UniSkin shadow off` / `UniSkin shadow on` / `UniSkin shadow <kiểu>`.
- `scripts/generate_tokens.py` khi mode=off sẽ sinh token shadow = none trên cả 4 platform (Flutter `UniSkinShadow`, Kotlin, Swift, web `--uniskin-shadow-*`); khi mode=on sẽ áp kiểu đã chọn lên bóng gốc của style rồi mới sinh token; agent và code app chỉ được dùng token shadow đó, cấm viết tay bóng khác.
- C10 trong `scripts/check.py` kiểm tra mode hợp lệ (on/off), style hợp lệ (soft/lifted/tinted/hard) và token sinh ra khớp với kiểu đã chọn (off thì mọi shadow đều là none; soft thì alpha ≤ 0.12; lifted thì blur/alpha lớn hơn; tinted thì màu rgba = primary; hard thì lệch góc không blur). Ngoại lệ: style mono + soft vốn không có bóng nên all-none vẫn PASS.

## 11. Kiểu border — viền 1 cạnh (user chốt 01/12/2026 ~00:41)
Border không chỉ có bo tròn / bo vuông / đậm màu: nhiều app đẹp dùng viền chỉ ở 1 cạnh để phân tách, nhấn mạnh mà không nặng nề. Kiểu border là lựa chọn của user, không nằm trong style hay palette — đổi kiểu border không đổi style, palette hay màu.
- **6 kiểu** (ghi vào lock `border: {style, width}`, mặc định `full` + width 1):

  | Kiểu | Viền hiện ở đâu | Dùng khi nào |
  |---|---|---|
  | `full` (Đủ 4 cạnh, mặc định) | cả 4 cạnh | thẻ, ô nhập, nút outline — mặc định an toàn |
  | `top` (Chỉ viền trên) | cạnh trên | ngăn cách 2 khối dọc, đầu danh sách, tab đang chọn |
  | `bottom` (Chỉ viền dưới) | cạnh dưới | dòng trong list, cuối header, tab đang chọn |
  | `left` (Chỉ viền trái) | cạnh trái | accent bar — nhấn 1 dòng/cảnh báo, kiểu timeline |
  | `right` (Chỉ viền phải) | cạnh phải | ngăn cách 2 cột, mép phải của sidebar |
  | `none` (Không viền) | không cạnh nào | phân tách bằng khoảng trắng / bóng thay vì viền |

- **3 độ dày** (`border.width`): `1` thin (mặc định) | `2` medium | `3` thick. Accent bar (`left`) thường dùng thick (3px) để nhìn ra ngay; viền phân tách trong list dùng thin (1px); viền thẻ dùng thin–medium.
- **Màu viền luôn lấy từ token border** (`tokens.colors.border`) — không tự chọn màu viền khác; muốn viền đậm hơn thì tăng width, không đổi màu. Border phải thấy rõ trên nền (border/bg ≥ 1.3:1, đã kiểm ở C9 khi có custom colors).
- **Dùng token theo platform** (cấm viết tay giá trị border khác):
  - Web: `--uniskin-border-style` + `--uniskin-border-width` và 4 biến `--uniskin-border-top/bottom/left/right` (mỗi biến là giá trị viền của cạnh đó hoặc `none`) — VD kiểu `bottom` thì chỉ `--uniskin-border-bottom` có giá trị, 3 cạnh còn lại là `none`.
  - Flutter: `UniSkinBorder.style` + `UniSkinBorder.width` — viền 1 cạnh dùng `Border(top: BorderSide(...))` / `Border(left: ...)` với đúng màu + width của token.
  - Kotlin (Compose): `UniSkinBorder.style` + `width` — viền đủ dùng `BorderStroke`; viền 1 cạnh vẽ bằng `drawLine` theo đúng cạnh + màu + width của token.
  - SwiftUI: `UniSkinBorder.style` + `width` — viền 1 cạnh dùng `overlay` với `Rectangle` đúng cạnh + màu + width của token.
- Đổi kiểu bằng `UniSkin border top` / `bottom` / `left` / `right` / `full` / `none` (kèm `width=1|2|3`), hoặc lúc setup: `python3 scripts/setup.py --style <id> --palette <tên> --border-style <kiểu> --border-width <1|2|3> --root <project>`.
- C11 trong `scripts/check.py` kiểm tra style hợp lệ (full/top/bottom/left/right/none), width hợp lệ (1/2/3) và token sinh ra khớp với kiểu đã chọn (mỗi cạnh có giá trị đúng khi kiểu bao nó, `none` khi không).

## 11b. Border theo loại thành phần (user chốt 01/12/2026 ~00:47)
Border **KHÔNG dùng một kiểu chung cho mọi thứ** — border của item (thẻ/list row) khác border của input, khác border của button, khác border của các thành phần khác. Mỗi loại thành phần có kiểu + độ dày mặc định riêng (bảng dưới); kiểu `border.style`/`border.width` ở §11 chỉ là **mặc định chung** cho thành phần nào không có quy định riêng.
- **Bảng mặc định theo loại thành phần** (ghi vào lock `border.components`, khóa nào thiếu thì dùng bảng này):

  | Thành phần (khóa lock) | Kiểu mặc định | Dày mặc định | Vì sao |
  |---|---|---|---|
  | `card` (thẻ, item) | `full` | 1px | thẻ cần khung đủ 4 cạnh để tách khỏi nền |
  | `input` (ô nhập) | `full` | 1px | ô nhập cần khung đủ để thấy rõ vùng gõ; khi **focus** thì dày lên 2px và dùng màu `primary` (quy tắc trạng thái, không phải token riêng) |
  | `buttonPrimary` (nút chính) | `none` | — | nút chính nổi bằng màu nền primary + bóng, không cần viền; viền chỉ làm nặng |
  | `buttonSecondary` (nút phụ / outline) | `full` | 1px | nút phụ không có nền màu nên cần viền đủ để thấy ranh giới |
  | `listRow` (dòng trong list) | `bottom` | 1px | chỉ viền dưới để phân tách các dòng, nhẹ hơn viền đủ |
  | `divider` (đường phân cách) | `bottom` | 1px | divider bản chất là 1 đường ngang — viền dưới là đủ |
  | `chip` (tag, chip chọn) | `full` | 1px | chip nhỏ cần khung đủ + radius pill của style để nhận ra là vật thể bấm được |

- **Màu viền mọi thành phần đều lấy từ token border** (`tokens.colors.border`) — trừ trạng thái focus của input dùng màu `primary`. Muốn viền đậm hơn thì tăng width, không đổi màu.
- **Ghi đè từng thành phần:** `UniSkin border card left` / `border input bottom` / `border buttonPrimary none` ... (kèm `width=1|2|3`); hoặc lúc setup: `python3 scripts/setup.py --border-component card=left:3 --border-component input=full:1 --root <project>` (lặp lại cờ cho mỗi thành phần). Lock ghi `border: {style, width, components: {card: {style, width}, input: {...}, ...}}`. Lock cũ thiếu `components` vẫn dùng được — mọi thành phần rơi về bảng mặc định trên.
- **Luật mặc định đầy đủ (user chốt 01/12/2026 ~17:22):** mặc định đã chọn ĐẦY ĐỦ cả 7 loại ngay khi setup — `scripts/setup.py` luôn ghi đủ `border.components` cho cả 7 loại vào lock kể cả khi user bỏ qua bước Viền (không để trống loại nào, không bắt user chọn lại từ đầu); chỉ loại user đổi riêng bằng `--border-component` / `UniSkin border <loại>` mới ghi đè, các loại khác giữ nguyên mặc định. `scripts/generate_tokens.py` sinh đủ token border cho cả 7 loại trên cả 4 nền tảng theo bảng mặc định này. C13 trong `scripts/check.py` kiểm tra bảng mặc định đủ 7 loại (kể cả khi lock thiếu `components` — lúc đó token sinh ra phải khớp bảng mặc định).
- **Token theo thành phần** (cấm viết tay giá trị border khác):
  - Web: `--uniskin-border-<thành-phần>-style` / `-width` và 4 biến `--uniskin-border-<thành-phần>-top/bottom/left/right` — VD `--uniskin-border-card-style`, `--uniskin-border-list-row-bottom`. Tên thành phần dạng kebab: `button-primary`, `button-secondary`, `list-row`.
  - Flutter: `UniSkinBorderCard` / `UniSkinBorderInput` / `UniSkinBorderButtonPrimary` / `UniSkinBorderButtonSecondary` / `UniSkinBorderListRow` / `UniSkinBorderDivider` / `UniSkinBorderChip` — mỗi class có `style` + `width`.
  - Kotlin / Swift: cùng tên nhóm như Flutter (`UniSkinBorderCard`...), viền 1 cạnh vẽ theo đúng cạnh + màu + width của token.
- C13 trong `scripts/check.py` kiểm tra: khóa thành phần phải thuộc 7 loại trên, style/width hợp lệ, và token sinh ra khớp với từng thành phần (kể cả khi lock thiếu `components` — lúc đó token phải khớp bảng mặc định).
