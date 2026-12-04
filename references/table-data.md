# Table · Progress Bar · Chart Mini · Image · Video Player — Quy chuẩn

Gọi: `UniSkin table`, `UniSkin progress`, `UniSkin chart`, `UniSkin image`, `UniSkin video`.

Nhóm này là **hiển thị dữ liệu**: bảng số liệu, tiến trình, biểu đồ nhỏ, ảnh, video.
Luật chung của nhóm: **dữ liệu là nội dung chính, khung hiển thị phải lùi xuống** —
không trang trí khung nhiều hơn dữ liệu bên trong.

**Chọn sẵn trong lock:** user chọn sẵn 1 kiểu cho mỗi thành phần, lock ghi vào block
`components` (`table: clean|zebra|card`, `progress: bar|ring|text`, `chart: bar|line|spark`,
`image: rounded|full-bleed|thumb`, `videoPlayer: minimal|full|vertical`). Mặc định:
table `clean`, progress `bar`, chart `bar`, image `rounded`, videoPlayer `minimal`.
Đổi 1 thành phần không đổi style, palette hay các thành phần khác.
Chưa lock thì agent dùng đúng kiểu mặc định dưới đây, không hỏi lại từng màn.

**Luật chung cho cả 5 thành phần:**
- Màu / spacing / radius **chỉ lấy từ token đã lock**, cấm hard-code hex/px lẻ.
- Text ≥ 4.5:1, text lớn ≥ 3:1; trạng thái không chỉ dựa vào màu — phải có thêm
  icon / chữ / độ đậm / vị trí khác nhau.
- Touch target ≥ 44×44pt iOS / 48×48dp Android cho mọi vùng bấm (nút play, hàng bảng bấm được...).
- Motion 150–300ms, easing theo style đã lock; tôn trọng Reduce Motion (tắt trượt /
  scale / spring / shimmer, chỉ fade ≤ 100ms tại chỗ).
- Icon chỉ **Lucide**, size 20/24, stroke 2. **Cấm emoji, cấm icon dạng text.**
- Mỗi màn chỉ **1 điểm nhấn duy nhất** — bảng/biểu đồ/ảnh là dữ liệu, không phải chỗ
  khoe màu; chỉ 1 con số / 1 ảnh / 1 video được nhấn, còn lại lùi xuống (muted).
- Chống AI hóa (S1–S10, xem `references/competitor-skills-research.md` §d): cấm gradient
  tím → xanh, cấm glassmorphism khắp nơi, cấm radius/shadow đồng nhất cho mọi thứ,
  cấm mọi thứ đều nổi bật, **cấm số liệu bịa** — không có số thật thì không ghi số,
  không ghi "10.000+ người dùng hài lòng". Mỗi thành phần chỉ 1 điểm nhấn,
  khoảng trắng lớn, đơn giản nhẹ nhàng.
- **Nội dung thật:** bảng / biểu đồ / ảnh / video demo phải dùng dữ liệu thật của sản phẩm
  (tên thật, giá thật, ngày thật). Không dùng lorem, không dùng ảnh placeholder xám
  làm nội dung chính (xem `references/skeleton.md` cho trạng thái đang tải).

---

## 1. Table — Bảng dữ liệu

Gọi: `UniSkin table`, `UniSkin table clean|zebra|card`.

### 1.1. CHUẨN THIẾT KẾ

**Kích thước:**
- Hàng tiêu đề (header): cao 44, chữ 13/600, màu muted, viết hoa câu đầu (không ALL-CAPS),
  căn trái cho chữ, căn phải cho số.
- Hàng dữ liệu: cao tối thiểu 52 (1 dòng) / 64 (2 dòng: tên + dòng phụ), chữ chính 15/400,
  dòng phụ 13/400 muted. Số liệu: 15/500, font tabular (số thẳng hàng, không nhảy khi đổi số).
- Cột: padding ngang 16 (cột đầu/cuối), 12 giữa các cột; cột quan trọng nhất rộng nhất,
  cột số hẹp vừa đủ. Tối thiểu 2 cột, tối đa 5 cột trên mobile (quá 5 → cuộn ngang hoặc
  chuyển card, xem §1.3).
- Viền: dòng phân cách `bottom` 1px border giữa các hàng (theo luật border theo loại
  thành phần — dòng list `bottom` 1px); header có viền dưới 1px border đậm hơn 1 chút
  (hoặc nền surface nhạt). Không viền dọc giữa các cột.

**Các trạng thái:**
- Mặc định: hàng nền surface/bg xen kẽ theo style (xem §1.2); chữ text, số text.
- Hover (web) / chạm: hàng đổi nền surface nhạt hơn 1 bậc (không đổi màu chữ),
  150ms; hàng bấm được có icon Lucide `ChevronRight` 20 muted ở cuối.
- Đã chọn (selected): hàng nền primary nhạt (10% opacity) + viền trái 3px primary;
  khác hẳn bằng cả màu nền + viền — không chỉ đổi màu chữ.
- Sắp xếp (sorting): tiêu đề cột đang sort có icon Lucide `ArrowUp` / `ArrowDown` 16
  primary + chữ 600; bấm tiêu đề đổi chiều sort, icon xoay 200ms.
- Trống (empty): không hiện bảng trống — hiện trạng thái empty: icon Lucide 48 muted +
  1 dòng "Chưa có dữ liệu" 15/500 + 1 nút hành động (nếu có). Xem `references/skeleton.md`.
- Lỗi tải: giữ header, vùng hàng hiện "Không tải được — Thử lại" + nút Thử lại 44 cao.
- Đang tải: skeleton 3–5 hàng xám đúng chiều cao hàng thật, shimmer 1.2s, tối đa 3 giây.

**Hành vi:**
- Bấm hàng → mở màn chi tiết của hàng đó (nếu hàng có chi tiết); hàng không bấm được
  thì không có ChevronRight, không có hover.
- Sort chỉ đổi thứ tự hàng, không tải lại toàn màn; giữ vị trí cuộn.
- Cuộn ngang (khi nhiều cột): cột đầu tiên **dính (sticky)** khi cuộn ngang trên web;
  có bóng mờ 1px ở mép phải báo còn cột ẩn. Mobile: ưu tiên chuyển card (style 3).
- Chọn nhiều hàng (checkbox): checkbox 24 ở cột đầu, hàng chọn đổi nền như trạng thái
  selected; thanh action hiện khi ≥ 1 hàng được chọn ("Đã chọn 3 — Xoá / Xuất").
- VoiceOver / TalkBack: đọc bảng theo hàng ("Hàng 2 trên 10: Tên, 120.000đ, Còn hàng");
  tiêu đề cột đang sort đọc thêm "đã sắp xếp tăng dần".

**Khi nào dùng / KHÔNG dùng:**
- Dùng: dữ liệu có cấu trúc, cần so sánh theo hàng/cột (đơn hàng, sản phẩm, giao dịch,
  danh sách user), ≥ 3 hàng, cần sort / chọn nhiều.
- KHÔNG dùng: chỉ 1–2 hàng (dùng list thường, không cần header bảng); dữ liệu không
  có cột chung (dùng card riêng); mobile mà bảng > 5 cột và không gộp được (chuyển card);
  nội dung chỉ để đọc 1 lần, không cần so sánh (dùng list / đoạn văn).

**Contrast / touch / motion:**
- Chữ text trên surface ≥ 7:1; chữ muted (header, dòng phụ) trên surface ≥ 4.5:1;
  số liệu primary (nếu nhấn) trên surface ≥ 4.5:1.
- Hàng bấm được: vùng chạm = cả hàng, cao ≥ 52 (vượt 44 tối thiểu); checkbox 24
  vẫn có vùng chạm 44.
- Motion: sort đổi hàng 200ms (fade + trượt ngắn); không hiệu ứng khi hiện bảng lần đầu
  (bảng là dữ liệu, không cần entrance animation).

### 1.2. STYLE SẴN (chọn 1, lock `components.table`)

| Style | Tên | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| 1 — `clean` (mặc định) | **"Dòng sạch"** | Chỉ viền `bottom` 1px giữa các hàng, không nền xen kẽ, không viền ngoài. Header chữ muted 600. Gọn, nhẹ, đọc nhanh. | Mọi app, danh sách đơn hàng / giao dịch, màn cần gọn. |
| 2 — `zebra` | **"Zebra nhẹ"** | Hàng chẵn nền surface nhạt hơn hàng lẻ 1 bậc (chênh lệch rất nhẹ, vẫn cùng token surface/bg). Không viền giữa hàng. Dễ dõi mắt theo hàng dài. | Bảng nhiều hàng (≥ 10), bảng số liệu dày, màn admin / báo cáo — mắt cần theo hàng ngang. |
| 3 — `card` | **"Card trên mobile"** | Mỗi hàng thành 1 card riêng: bo theo radius style, viền `full` 1px, padding 16, cách nhau 12. Label cột hiện dạng "Tên: …" ngay trong card (không cần header). | Mobile là chính — bảng 3–5 cột chuyển thành card dọc, không cuộn ngang. |

- Cả 3 style đều dùng token đã lock — chỉ khác **cách phân cách các hàng**,
  không khác màu hay font.
- Style theo 8 style lock: editorial = header serif 600, viền dưới header 2px đen;
  mono = viền hàng 2px, radius 0, không nền xen kẽ; pro = hàng 48 (dày hơn),
  chữ số 14/600; soft = card bo 24, nền xen kẽ pastel nhạt.

### 1.3. Mobile vs web
- **Mobile app:** mặc định `card` (style 3) khi ≥ 3 cột, hoặc `clean` khi chỉ 2 cột
  (VD tên + giá). **Không cuộn ngang bảng trên mobile** — chữ nhỏ lại để nhét cột
  là fail (chữ tối thiểu 13, không nhỏ hơn). Tối đa 5 cột, quá thì gộp cột phụ vào
  dòng phụ trong card.
- **Tablet:** `clean` hoặc `zebra`, 3–5 cột, padding ngang 24.
- **Web desktop:** `clean` hoặc `zebra` là chuẩn; được cuộn ngang khi > 6 cột nhưng
  cột đầu sticky; có sort ở header, có checkbox chọn nhiều, có phân trang dưới bảng
  (xem `references/pagination-breadcrumb.md` §2).

### 1.4. Chống AI hóa
- Bảng không phải chỗ trang trí: không gradient header, không pill màu cho từng ô,
  không badge màu cho mọi trạng thái (chỉ 1 trạng thái quan trọng nhất được nhấn —
  VD "Quá hạn" màu error, còn lại muted), không 3 cột đều nổi bật.
- Không ghi số liệu bịa trong bảng demo — số phải là số thật của sản phẩm.
- Không căn giữa số liệu dài: số căn phải, chữ căn trái — căn giữa toàn bảng là
  dấu hiệu AI (S1–S10 mục 2).

---

## 2. Progress Bar — Thanh tiến trình

Gọi: `UniSkin progress`, `UniSkin progress bar|ring|text`.

"Progress" ở đây là **tiến trình có % thật** (tải lên, hoàn thành hồ sơ, mục tiêu...),
không phải spinner quay vô hạn — spinner / skeleton xem `references/skeleton.md`.

### 2.1. CHUẨN THIẾT KẾ

**Kích thước:**
- Dạng thanh (bar): cao 8 (mặc định) / 6 (nhỏ, trong list) / 12 (lớn, màn riêng);
  bo 999, dài bằng chiều rộng vùng nội dung (hoặc cố định theo layout).
- Dạng vòng (ring): đường kính 48 (nhỏ) / 64 (vừa) / 96 (lớn, màn riêng), dày 6/8/10
  theo đường kính; số % 15/600 ở giữa vòng (vòng ≥ 64 mới có số, vòng 48 chỉ vòng).
- Dạng chữ (text): chỉ chữ "Đã xong 3/5" 13/500 + thanh mảnh 4 bên dưới (nếu có).
- Label: chữ 13/400 muted ở trái ("Đã tải lên"), % 13/600 text ở phải; khoảng cách
  label → thanh 8, thanh → nội dung dưới 16.

**Các trạng thái:**
- Mặc định: phần đã qua màu primary, phần còn lại màu border (nền track);
  track không dùng màu xám quá nhạt (contrast track/bg ≥ 3:1 để thấy được thanh).
- Hoàn thành 100%: phần đầy primary + icon Lucide `Check` 16 primary ở cuối label
  (không chỉ đổi màu thanh).
- Lỗi / dừng: phần đã qua màu error + icon Lucide `AlertCircle` 16 error + chữ
  "Tải lên lỗi — Thử lại" (không chỉ đổi màu thanh sang đỏ).
- Tạm dừng: phần đã qua màu muted + icon Lucide `Pause` 16 + chữ "Đã tạm dừng".
- Không xác định được % (đang chờ): không dùng thanh giả chạy qua lại — dùng skeleton
  hoặc spinner + chữ "Đang chuẩn bị…"; **cấm thanh progress chạy % bịa**.
- Giảm (mục tiêu thụt lùi): phần đã qua ngắn lại, motion 250ms, không nhảy số đột ngột.

**Hành vi:**
- % thay đổi → thanh dài ra 250ms ease-out, số % đổi cùng lúc (đếm từ số cũ lên số mới,
  không nhảy từ 0); Reduce Motion thì đổi ngay, không animation.
- Không tự chạy % giả để "cho đẹp" — % phải phản ánh tiến trình thật (byte đã tải,
  bước đã xong, số liệu thật).
- Bấm vào thanh (nếu có chi tiết): mở màn chi tiết tiến trình; thanh trong list thì
  không bấm được (chỉ hiển thị).
- VoiceOver / TalkBack: đọc "Tiến trình tải lên: 60 phần trăm"; khi xong đọc
  "Tải lên hoàn tất". Thanh phải có `accessibilityValue` = % thật.

**Khi nào dùng / KHÔNG dùng:**
- Dùng: tải lên/xuống file, hoàn thành hồ sơ (%), mục tiêu tiết kiệm / đọc sách,
  các bước đã xong trong 1 việc dài.
- KHÔNG dùng: thời gian chờ không biết bao lâu (dùng spinner/skeleton); flow có thứ tự
  bước rõ tên (dùng Stepper, `references/pagination-breadcrumb.md` §3); % không có
  ý nghĩa thật (VD "độ hoàn hảo 98%" bịa — vi phạm S7); chỉ để trang trí màn.

**Contrast / touch / motion:**
- Phần đã qua primary trên track border: contrast ≥ 3:1 (thành phần UI, không phải text);
  label + % text/muted trên bg ≥ 4.5:1.
- Thanh hiển thị không cần touch target; nút "Thử lại" / "Tạm dừng" đi kèm phải ≥ 44×44.
- Motion: đổi % 250ms ease-out; không animation lặp vô hạn; Reduce Motion thì đổi ngay.

### 2.2. STYLE SẴN (chọn 1, lock `components.progress`)

| Style | Tên | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| 1 — `bar` (mặc định) | **"Thanh ngang"** | Thanh ngang cao 8, bo 999, label trái + % phải. Đơn giản nhất, đọc nhanh nhất. | Mọi nơi: tải lên, hồ sơ, list có tiến trình. |
| 2 — `ring` | **"Vòng tròn"** | Vòng tròn 64, số % ở giữa, label dưới vòng. Nhấn mạnh 1 con số duy nhất. | Màn riêng (mục tiêu, sức khỏe, học tập), dashboard — 1 vòng là điểm nhấn của màn. |
| 3 — `text` | **"Chữ + thanh mảnh"** | Chỉ chữ "Đã xong 3/5" + thanh mảnh 4. Nhẹ nhất, không chiếm chỗ. | Trong list dày, dòng phụ của 1 item, màn pro mật độ cao. |

- Cả 3 style đều dùng token đã lock — chỉ khác **hình dạng thể hiện %**,
  không khác màu hay font.
- Style theo 8 style lock: mono = thanh vuông radius 0, dày 12; soft = thanh bo 999,
  track pastel nhạt; editorial = chỉ dạng `text` với số serif lớn; bold = vòng 96
  + % 20/700.

### 2.3. Mobile vs web
- **Mobile app:** mặc định `bar` cao 8; `ring` chỉ dùng tối đa 1 vòng/màn (2 vòng
  trở lên là 2 điểm nhấn — vi phạm luật 1 điểm nhấn). `text` trong list dày.
- **Tablet:** như mobile; `ring` 96 được dùng ở màn dashboard.
- **Web desktop:** `bar` là chuẩn; `ring` cho dashboard; thanh trong bảng dùng cao 6.

### 2.4. Chống AI hóa
- Progress không phải chỗ khoe hiệu ứng: không gradient trên thanh (đặc biệt cấm
  gradient tím → xanh), không shimmer chạy mãi trên thanh, không 3 thanh cùng nổi bật.
  Chỉ 1 điểm nhấn: **con số % hoặc thanh chính**.
- Không % bịa, không thanh chạy giả khi không biết tiến trình thật.
- Không thêm badge "Sắp xong!" hay banner chúc mừng trên thanh — xong thì hiện
  icon Check + 1 dòng chữ, đủ rồi.

---

## 3. Chart Mini — Biểu đồ nhỏ

Gọi: `UniSkin chart`, `UniSkin chart bar|line|spark`.

"Chart mini" là **biểu đồ tóm tắt trong 1 card/list** (VD chi tiêu 7 ngày, lượt xem 30 ngày),
không phải màn biểu đồ phân tích đầy đủ (màn đó dùng thư viện chart riêng, vẫn theo
token màu + luật contrast này).

### 3.1. CHUẨN THIẾT KẾ

**Kích thước:**
- Dạng cột (bar): cao 96–120, mỗi cột rộng 16–24, cách nhau 8; tối đa 7 cột (7 ngày)
  / 12 cột (12 tháng) trong 1 card mobile.
- Dạng đường (line): cao 96–120, đường dày 2px, điểm (dot) 6 ở các mốc, vùng dưới đường
  tô primary 8% opacity (không gradient).
- Dạng sparkline: cao 32–40, không trục, không label, chỉ đường/cột mini trong 1 dòng list.
- Card chứa chart: padding 16, tiêu đề 15/600 + dòng phụ 13 muted ("7 ngày qua"),
  khoảng cách tiêu đề → chart 12, chart → chú thích 8.
- Trục: chỉ hiện 2–3 mốc giá trị (tối thiểu, tối đa, giữa), chữ 11/400 muted;
  không hiện lưới dày, không hiện mọi mốc.

**Các trạng thái:**
- Mặc định: cột/đường màu primary; cột cao nhất (hoặc mốc hiện tại) đậm hơn 1 bậc
  + có giá trị 13/600 hiện trên đầu; các cột khác muted hơn.
- So sánh 2 chuỗi: chuỗi chính primary, chuỗi phụ muted (không dùng 2 màu rực đối nhau);
  chú thích 12 muted ở dưới chart ("— Tháng này  — Tháng trước").
- Âm / giảm: giá trị giảm hiện icon Lucide `TrendingDown` 16 error + số % error;
  tăng hiện `TrendingUp` 16 success. Không chỉ đổi màu cột.
- Trống: không vẽ chart trống — hiện empty state ("Chưa có dữ liệu 7 ngày qua").
- Đang tải: skeleton khối xám đúng tỉ lệ chart (96 cao), tối đa 3 giây.
- Lỗi: giữ tiêu đề, vùng chart hiện "Không tải được biểu đồ — Thử lại".

**Hành vi:**
- Bấm 1 cột / 1 điểm → tooltip nhỏ hiện giá trị đúng mốc đó (VD "T2: 120.000đ"),
  tooltip nền surface đậm, chữ trắng, contrast ≥ 4.5:1; bấm chỗ khác thì tooltip mất.
- Bấm card chart → mở màn biểu đồ đầy đủ (nếu có); sparkline trong list thì không bấm.
- Không tự đổi dữ liệu khi cuộn; không animation vẽ lại chart mỗi lần hiện màn
  (chỉ animation lần đầu 300ms, hoặc không animation).
- VoiceOver / TalkBack: chart phải có mô tả text ("Chi tiêu 7 ngày qua: cao nhất
  thứ 7, 320.000đ; thấp nhất thứ 2, 80.000đ") — không để chart chỉ là hình không đọc được.

**Khi nào dùng / KHÔNG dùng:**
- Dùng: tóm tắt xu hướng ngắn (7 ngày, 30 ngày, 12 tháng), dashboard, màn chi tiết
  có 1 con số chính cần thấy xu hướng.
- KHÔNG dùng: cần đọc giá trị chính xác từng mốc (dùng bảng, §1); > 2 chuỗi dữ liệu
  (chart mini rối — dùng màn biểu đồ đầy đủ); chỉ 1–2 điểm dữ liệu (dùng số + chữ,
  không cần vẽ chart); dữ liệu không có thật (cấm vẽ chart từ số bịa).

**Contrast / touch / motion:**
- Cột/đường primary trên bg: contrast ≥ 3:1 (thành phần UI); chữ trục/label muted
  trên bg ≥ 4.5:1; tooltip trắng trên surface đậm ≥ 4.5:1.
- Vùng bấm mỗi cột: rộng ≥ 24, cao = cả chart (vượt 44 chiều cao); tooltip đóng
  bằng vùng chạm 44.
- Motion: vẽ lần đầu 300ms ease-out (cột mọc từ dưới, đường vẽ từ trái); đổi dữ liệu
  250ms; Reduce Motion thì hiện ngay, không vẽ dần.

### 3.2. STYLE SẴN (chọn 1, lock `components.chart`)

| Style | Tên | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| 1 — `bar` (mặc định) | **"Cột đứng"** | Cột đứng, cột cao nhất đậm + hiện giá trị. Đọc nhanh "ngày nào cao nhất". | Chi tiêu, lượt xem, doanh thu theo ngày/tuần — so sánh từng mốc. |
| 2 — `line` | **"Đường xu hướng"** | Đường nối các mốc, dot ở mốc, vùng dưới tô nhạt 8%. Đọc nhanh "đang lên hay xuống". | Cân nặng, giá, lượt xem dài hạn — xu hướng quan trọng hơn từng mốc. |
| 3 — `spark` | **"Sparkline mini"** | Chỉ đường/cột mini cao 32–40, không trục, không label, nằm trong 1 dòng list cạnh con số chính. Nhẹ nhất. | Trong list (VD mỗi danh mục 1 sparkline), màn pro mật độ cao. |

- Cả 3 style đều dùng token đã lock — chỉ khác **hình dạng đường/cột**,
  không khác màu hay font.
- Style theo 8 style lock: editorial = đường mảnh 1px, không tô vùng, số serif;
  mono = cột vuông radius 0, không bo; soft = cột bo 999, đường mềm; pro = sparkline
  trong bảng, cao 32.

### 3.3. Mobile vs web
- **Mobile app:** mặc định `bar` 7 cột hoặc `line`; 1 màn tối đa 2 chart mini
  (2 chart = 2 điểm nhấn — chỉ dùng khi màn dashboard, còn lại 1 chart/màn).
  Sparkline trong list là chuẩn mobile.
- **Tablet:** `bar` 12 cột hoặc `line`; card chart rộng hơn, padding 24.
- **Web desktop:** `bar` / `line` là chuẩn; được hiện tooltip khi hover chuột;
  sparkline trong bảng (§1).

### 3.4. Chống AI hóa
- Chart mini không phải chỗ khoe màu: không gradient dưới đường (chỉ tô flat 8%),
  không 3 màu rực cho 3 chuỗi, không hiệu ứng 3D, không lưới dày.
  Chỉ 1 điểm nhấn: **cột cao nhất / xu hướng chính**.
- Không vẽ chart từ số bịa — không có dữ liệu thật thì hiện empty state.
- Không thêm badge "Tăng 200%!" to đùng trên chart — số tăng/giảm là dòng phụ muted,
  không phải tiêu đề.

---

## 4. Image — Ảnh hiển thị

Gọi: `UniSkin image`, `UniSkin image rounded|full-bleed|thumb`.

"Image" ở đây là **luật hiển thị ảnh** (tỉ lệ, bo góc, placeholder, lỗi), không phải
nội dung ảnh — nội dung ảnh phải là ảnh thật của sản phẩm, không dùng ảnh stock
chung chung thay cho ảnh thật.

### 4.1. CHUẨN THIẾT KẾ

**Kích thước / tỉ lệ:**
- Ảnh chính (hero/detail): tỉ lệ 16:9 (ngang) hoặc 4:3, rộng full màn trừ padding 16
  mỗi bên; cao theo tỉ lệ, không kéo dãn.
- Ảnh vuông: tỉ lệ 1:1 (avatar, sản phẩm lưới) — avatar 40/56/96 theo chỗ dùng,
  ảnh sản phẩm lưới 1:1.
- Ảnh dọc: tỉ lệ 3:4 hoặc 9:16 (story, poster) — chỉ dùng khi nội dung thật là dọc.
- Thumbnail: 64×64 (list) / 96×96 (card ngang), bo theo radius style.
- Bo góc: theo radius của style đã lock (clean 12, editorial 4, mono 0, soft 24);
  ảnh full-bleed không bo (xem §4.2). Không bo mỗi ảnh 1 kiểu khác nhau trong cùng màn.
- Không kéo dãn / bóp méo ảnh để vừa khung — luôn `cover` (cắt) hoặc `contain`
  (để viền), ưu tiên `cover` với điểm focus ở giữa.

**Các trạng thái:**
- Đang tải: placeholder màu surface (xám từ token, không gradient), đúng tỉ lệ ảnh thật;
  shimmer 1.2s hoặc pulse; tối đa 3 giây rồi phải có ảnh thật hoặc báo lỗi.
  Xem `references/skeleton.md`.
- Lỗi tải: khối surface đúng tỉ lệ + icon Lucide `ImageOff` 32 muted ở giữa +
  chữ "Không tải được ảnh" 13 muted + nút "Thử lại" (nếu ảnh quan trọng).
- Ảnh chưa có (empty): không để khung trống — hiện icon Lucide `Image` 32 muted +
  chữ "Chưa có ảnh" 13 muted trên nền surface.
- Ảnh bấm được: có dấu hiệu rõ (icon Lucide `Maximize2` 20 ở góc, hoặc viền khi hover);
  không để user đoán ảnh nào bấm được, ảnh nào không.
- Caption (nếu có): chữ 12/400 muted dưới ảnh, cách ảnh 8, tối đa 2 dòng.

**Hành vi:**
- Bấm ảnh → mở xem full (lightbox / màn xem ảnh), có nút đóng X 44×44, vuốt để đóng,
  pinch để zoom; xem full thì nền đen, ảnh ở giữa.
- Nhiều ảnh: dùng carousel (xem `references/transitions-swipe-carousel.md`) — dots
  + vuốt, không tự chạy autoplay (autoplay tắt mặc định).
- Ảnh không làm nền cho chữ chính — chữ trên ảnh phải có lớp nền mờ đủ contrast
  (≥ 4.5:1) hoặc không đặt chữ lên ảnh; ảnh nền trang trí mờ thì xem
  `references/background-mascot.md`.
- VoiceOver / TalkBack: mọi ảnh có `alt` mô tả thật (VD "Áo thun trắng, mặt trước");
  ảnh trang trí thuần thì `alt=""` (đọc bỏ qua).

**Khi nào dùng / KHÔNG dùng:**
- Dùng: ảnh sản phẩm, ảnh đại diện, ảnh minh họa nội dung, ảnh trong bài viết.
- KHÔNG dùng: ảnh stock chung chung thay cho ảnh thật của sản phẩm; ảnh mờ / chữ mờ
  làm nội dung chính; ảnh chỉ để "cho đẹp" mà không liên quan nội dung (bỏ đi cho nhẹ);
  ảnh chứa chữ quan trọng (chữ trong ảnh không đọc được bằng VoiceOver, không dịch được —
  viết chữ ra ngoài ảnh).

**Contrast / touch / motion:**
- Caption muted trên bg ≥ 4.5:1; icon lỗi `ImageOff` muted trên surface ≥ 3:1;
  nút đóng X trên nền đen: trắng trên đen ≥ 7:1.
- Nút đóng / nút thử lại / thumbnail bấm được: vùng chạm ≥ 44×44.
- Motion: mở ảnh full fade + scale 95% → 100% trong 200ms; chuyển ảnh trong carousel
  250ms; Reduce Motion thì fade 100ms, không scale.

### 4.2. STYLE SẴN (chọn 1, lock `components.image`)

| Style | Tên | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| 1 — `rounded` (mặc định) | **"Bo góc theo style"** | Ảnh bo theo radius style đã lock, padding 16 mỗi bên, có bóng nhẹ (nếu shadow bật). Chuẩn chung, dùng được mọi nơi. | Mọi app: ảnh sản phẩm, ảnh bài viết, ảnh trong card. |
| 2 — `full-bleed` | **"Tràn viền"** | Ảnh tràn full chiều rộng màn, không padding, không bo, không bóng. Ảnh là điểm nhấn lớn nhất màn. | Hero, ảnh bìa, màn chi tiết — 1 ảnh duy nhất làm điểm nhấn. |
| 3 — `thumb` | **"Thumbnail nhỏ"** | Ảnh nhỏ 64×64 / 96×96, bo theo radius, nằm trong list/card ngang. Ảnh là phụ, chữ mới là chính. | List sản phẩm, chat, danh sách — ảnh chỉ để nhận diện nhanh. |

- Cả 3 style đều dùng token đã lock (radius, shadow) — chỉ khác **cách ảnh chiếm chỗ**,
  không khác màu hay font.
- Style theo 8 style lock: editorial = ảnh 4:3, bo 4, không bóng; mono = bo 0,
  viền 2px đen; soft = bo 24, bóng mềm; bold = ảnh tràn viền + bo 20 ở góc dưới.

### 4.3. Mobile vs web
- **Mobile app:** mặc định `rounded` (16:9 hoặc 1:1); `full-bleed` cho hero/detail;
  `thumb` 64×64 trong list. Ảnh tải lazy (chỉ tải khi cuộn tới), nén đúng kích thước hiển thị.
- **Tablet:** ảnh lớn hơn (padding 24), tỉ lệ giữ nguyên; `full-bleed` chỉ ở màn detail.
- **Web desktop:** `rounded` là chuẩn; `full-bleed` cho hero; thumbnail hover hiện
  nút xem nhanh; ảnh có `srcset` theo kích thước màn.

### 4.4. Chống AI hóa
- Ảnh không phải chỗ trang trí thừa: không khung gradient quanh ảnh, không glassmorphism
  đè lên ảnh, không 3 ảnh đều to đều nổi bật. Chỉ 1 điểm nhấn: **1 ảnh chính**.
- Không dùng ảnh stock chung chung ("người cười bắt tay") thay cho ảnh thật của sản phẩm.
- Không đặt chữ lên ảnh nếu contrast không đủ — chữ mờ trên ảnh là fail.
- Không dùng ảnh placeholder xám làm nội dung chính trong màn demo — demo phải có ảnh thật.

---

## 5. Video Player — Trình phát video

Gọi: `UniSkin video`, `UniSkin video minimal|full|vertical`.

### 5.1. CHUẨN THIẾT KẾ

**Kích thước:**
- Video ngang: tỉ lệ 16:9, rộng full màn trừ padding 16 (hoặc full-bleed ở màn xem riêng).
- Video dọc: tỉ lệ 9:16, full màn (màn xem riêng, VD Shorts/Reels).
- Điều khiển (controls): thanh tiến trình cao 4 (vùng chạm 24), nút play/pause 44×44,
  icon Lucide `Play` / `Pause` / `Volume2` / `VolumeX` / `Maximize` / `Minimize` 24.
- Nút play giữa màn (khi chưa phát): vòng tròn 64, nền đen 60% opacity, icon Play 28 trắng;
  vùng chạm 64 (vượt 44 tối thiểu).
- Thời gian: chữ 12/500 trắng trên nền đen 60% (pill nhỏ), ở góc dưới thanh tiến trình;
  format "1:23 / 4:56".

**Các trạng thái:**
- Chưa phát: hiện thumbnail (ảnh thật của video) + nút play 64 ở giữa + thời lượng
  "4:56" ở góc phải dưới. Không tự phát (autoplay tắt mặc định).
- Đang phát: controls hiện khi chạm, tự ẩn sau 3 giây không chạm; bấm vào video thì
  tạm dừng / phát tiếp.
- Tạm dừng: hiện nút play 64 ở giữa + thanh tiến trình đứng yên ở vị trí dừng.
- Đang tải (buffering): spinner trắng 32 ở giữa, không che hết video; quá 5 giây
  thì hiện "Đang tải chậm — kiểm tra mạng" + nút Thử lại.
- Lỗi: thumbnail tối + icon Lucide `AlertCircle` 32 trắng + chữ "Không phát được video"
  14 trắng + nút "Thử lại" 44 cao.
- Hết video: hiện nút replay (Lucide `RotateCcw` 24) + gợi ý video tiếp theo (nếu có,
  tối đa 1 gợi ý, không tự phát video tiếp theo khi chưa được user bật).
- Tắt tiếng: icon `VolumeX` thay `Volume2`; video trong list/feed mặc định tắt tiếng,
  có tiếng chỉ khi user bấm.

**Hành vi:**
- Bấm play → phát có tiếng (trừ video trong feed/list — mặc định tắt tiếng, user bấm
  loa mới có tiếng). Không tự phát có tiếng khi user chưa bấm — gây giật mình, vi phạm
  chính sách autoplay của hệ thống.
- Kéo thanh tiến trình (seek): kéo tới đâu phát tới đó, hiện thời gian ở đầu ngón tay;
  seek xong mới tải lại, không tải liên tục khi đang kéo.
- Fullscreen: bấm `Maximize` → xoay ngang (mobile) / full màn (web); bấm `Minimize`
  hoặc back hệ thống → về lại cỡ cũ, **giữ nguyên vị trí đang phát**.
- Thoát màn khi đang phát → dừng video (không phát nền trừ khi là app nghe nhạc/podcast
  và user đã bật).
- VoiceOver / TalkBack: nút play đọc "Phát video, dài 4 phút 56 giây"; thanh tiến trình
  đọc % đã phát; nút fullscreen đọc "Xem toàn màn hình".

**Khi nào dùng / KHÔNG dùng:**
- Dùng: video sản phẩm, video hướng dẫn, video bài viết, video ngắn dọc (Shorts).
- KHÔNG dùng: video làm nền trang trí tự phát có tiếng (cấm); video autoplay trong list
  mà không có nút tắt tiếng rõ; video dài > 10 phút trong list (đưa sang màn xem riêng);
  ảnh động (GIF) giả làm video — GIF dùng luật ảnh (§4).

**Contrast / touch / motion:**
- Chữ thời gian trắng trên nền đen 60% ≥ 4.5:1; icon controls trắng trên nền video
  phải có lớp nền mờ đen 40% sau icon (không đặt icon trắng trực tiếp lên video sáng).
- Mọi nút controls ≥ 44×44; thanh tiến trình vùng chạm cao 24 (thanh 4 + padding).
- Motion: controls hiện/ẩn fade 200ms; chuyển fullscreen 300ms; Reduce Motion thì
  fade 100ms, không xoay animation thừa.

### 5.2. STYLE SẴN (chọn 1, lock `components.videoPlayer`)

| Style | Tên | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| 1 — `minimal` (mặc định) | **"Tối giản"** | Chỉ nút play giữa + thanh tiến trình mảnh + thời lượng. Không nút âm lượng, không fullscreen (bấm video mở màn xem riêng). Gọn nhất. | Video trong list / bài viết / card — user chỉ cần bấm xem. |
| 2 — `full` | **"Đầy đủ điều khiển"** | Đủ bộ: play/pause, seek, âm lượng, tốc độ phát (1x/1.5x/2x), fullscreen, phụ đề (nếu có). Thanh tiến trình dày hơn (6), có chapter (nếu có). | Màn xem video riêng, video hướng dẫn / học tập — user cần điều khiển đầy đủ. |
| 3 — `vertical` | **"Dọc 9:16"** | Video dọc full màn, controls tối giản: chạm để play/pause, vuốt lên/xuống đổi video, nút âm lượng + thích + chia sẻ ở cạnh phải (mỗi nút 44×44, icon 24 + số 12 dưới). Thanh tiến trình mảnh ở đáy. | Shorts / Reels / video dọc — xem 1 video/màn, vuốt đổi. |

- Cả 3 style đều dùng token đã lock — chỉ khác **bộ điều khiển + tỉ lệ khung**,
  không khác màu hay font.
- Style theo 8 style lock: editorial = controls chữ serif nhỏ, không icon to;
  mono = nút vuông radius 0, thanh tiến trình dày 8; soft = nút play bo 999,
  controls pill nổi; bold = nút play 72, icon to 28.

### 5.3. Mobile vs web
- **Mobile app:** mặc định `minimal` trong list, `full` ở màn xem riêng, `vertical`
  cho video dọc. Video ngang 16:9, không tự phát có tiếng; fullscreen xoay ngang.
- **Tablet:** như mobile; màn xem riêng dùng `full`, video 16:9 rộng hơn.
- **Web desktop:** `full` là chuẩn ở màn xem riêng; `minimal` trong list/bài viết;
  hover chuột hiện controls (không cần chạm); phím tắt: Space = play/pause,
  ←/→ = lùi/tới 10s, F = fullscreen, M = tắt tiếng.

### 5.4. Chống AI hóa
- Video player không phải chỗ khoe hiệu ứng: không gradient phủ lên video, không
  glassmorphism cho controls, không 3 nút đều màu rực. Controls trắng/trong suốt
  trên nền đen mờ — chỉ 1 điểm nhấn: **nút play**.
- Không tự phát video + không tự phát video tiếp theo khi user chưa bật.
- Không thumbnail giả (ảnh stock) cho video — thumbnail phải là frame thật của video.
- Không ghi thời lượng bịa — thời lượng phải là số thật của file video.

---

## 6. Agent làm như thế nào khi user gọi

- `UniSkin table` → table `clean` (mặc định); `UniSkin table card` → card trên mobile.
- `UniSkin progress` → progress `bar` (mặc định); `UniSkin progress ring` → vòng tròn 64.
- `UniSkin chart` → chart `bar` (mặc định); `UniSkin chart spark` → sparkline trong list.
- `UniSkin image` → image `rounded` (mặc định); `UniSkin image full-bleed` → ảnh tràn viền.
- `UniSkin video` → video `minimal` (mặc định); `UniSkin video full` → đủ điều khiển;
  `UniSkin video vertical` → dọc 9:16.
- Chọn sẵn cả 5 một lần (Setup bước 5): ghi vào lock
  `components: {table, progress, chart, image, videoPlayer}` rồi chạy
  `generate_tokens.py` + `UniSkin check`.
- Không tự vẽ chart/bảng từ số bịa, không tự chạy % progress giả, không dùng ảnh
  stock thay ảnh thật, không tự phát video có tiếng.
- Checklist trước khi giao: 375px không tràn (bảng không cuộn ngang trên mobile,
  chart ≤ 7 cột), touch ≥ 44/48, contrast ≥ 4.5:1, icon Lucide, motion ≤ 300ms +
  Reduce Motion, 1 điểm nhấn duy nhất trên màn, dữ liệu là số thật.
