# Breadcrumb · Pagination · Stepper · Back Button — Quy chuẩn

Gọi: `UniSkin breadcrumb`, `UniSkin pagination`, `UniSkin stepper`, `UniSkin back`.

Nhóm này là **điều hướng thứ cấp**: giúp user biết mình đang ở đâu, đi tiếp / quay lại ra sao.
Khác với nav chính (bottom tab / rail — xem `references/navigation-bar.md`), 4 thành phần này
chỉ xuất hiện khi cần, không bao giờ chiếm vị trí cố định trên mọi màn.

**Chọn sẵn trong lock:** user chọn sẵn 1 kiểu cho mỗi thành phần, lock ghi vào block
`components` (`breadcrumb: compact|full|dropdown`, `pagination: numbers|prev-next|infinite`,
`stepper: dots|numbered|bar`, `backButton: icon|icon-label|text`). Mặc định: breadcrumb
`compact`, pagination `prev-next`, stepper `dots`, back button `icon-label`.
Đổi 1 thành phần không đổi style, palette hay các thành phần khác.
Chưa lock thì agent dùng đúng kiểu mặc định dưới đây, không hỏi lại từng màn.

**Luật chung cho cả 4 thành phần:**
- Màu / spacing / radius **chỉ lấy từ token đã lock**, cấm hard-code hex/px lẻ.
- Text ≥ 4.5:1, text lớn ≥ 3:1; trạng thái không chỉ dựa vào màu — phải có thêm
  icon / chữ / độ đậm / vị trí khác nhau.
- Touch target ≥ 44×44pt iOS / 48×48dp Android cho mọi vùng bấm.
- Motion 150–300ms, easing theo style đã lock; tôn trọng Reduce Motion (tắt trượt /
  scale / spring, chỉ fade ≤ 100ms tại chỗ).
- Icon chỉ **Lucide**, size 20/24, stroke 2. **Cấm emoji, cấm icon dạng text**
  (ký tự Unicode, chữ cái thay icon — VD không dùng "‹" "›" "…" làm nút).
- Mỗi màn chỉ **1 điểm nhấn duy nhất** — nhóm điều hướng là phần phụ, phải lùi xuống
  (muted), không tranh với CTA chính hay nội dung chính.
- Chống AI hóa (S1–S10, xem `references/competitor-skills-research.md` §d): cấm gradient
  tím → xanh, cấm glassmorphism khắp nơi, cấm radius/shadow đồng nhất cho mọi thứ,
  cấm mọi thứ đều nổi bật, cấm số liệu bịa. Mỗi thành phần chỉ 1 điểm nhấn,
  khoảng trắng lớn, đơn giản nhẹ nhàng.

---

## 1. Breadcrumb — Đường dẫn vị trí

Gọi: `UniSkin breadcrumb`, `UniSkin breadcrumb compact|full|dropdown`.

### 1.1. CHUẨN THIẾT KẾ

**Kích thước:**
- Chiều cao 1 hàng: 32 (mobile) / 36 (tablet, web). Chữ 13/400, mục hiện tại 13/600.
- Icon phân tách: Lucide `ChevronRight` 16, màu muted. Icon Home (nếu có): Lucide `Home` 16.
- Khoảng cách: mục → separator 8, separator → mục 8, padding ngang màn 16.
- Vùng chạm mỗi mục: tối thiểu 44 cao (padding dọc bù cho chữ 13), rộng theo chữ + 8 mỗi bên.

**Các trạng thái:**
- Mặc định: mục cha màu muted, mục hiện tại màu text, weight 600, **không phải link** (không bấm được).
- Hover (web) / chạm: mục cha đổi sang primary + gạch dưới 1px; mục hiện tại không đổi.
- Tắt (disabled): mục không có trang đích thì hiển thị muted, không bấm, không gạch dưới khi hover.
- Tràn: xem §1.3 — không bao giờ để breadcrumb tràn ngang, cắt chữ giữa chừng hay xuống 2 dòng.

**Hành vi:**
- Bấm 1 mục → về đúng cấp đó, giữ nguyên bộ lọc / tab của cấp đó nếu có.
- Mục hiện tại không bấm được, không có hiệu ứng hover.
- Không dùng breadcrumb để thay nút Back — breadcrumb là "nhảy tới cấp cha",
  Back là "quay lại màn vừa xem" (xem §4).
- VoiceOver / TalkBack: đọc "Bạn đang ở: Trang chủ, Danh mục, Sản phẩm" + vị trí
  "mục 2 trên 3"; mục hiện tại đọc thêm "trang hiện tại".

**Khi nào dùng / KHÔNG dùng:**
- Dùng: web / tablet, màn sâu ≥ 3 cấp (VD Shop → Danh mục → Sản phẩm), màn chi tiết
  cần cho user biết mình đang ở đâu trong cây danh mục.
- KHÔNG dùng: mobile app (màn hẹp, breadcrumb chiếm chỗ — dùng Back button + tiêu đề màn),
  màn chỉ 1–2 cấp (breadcrumb 1 mục là thừa), flow tuyến tính có thứ tự (dùng Stepper, §3),
  màn chính / dashboard (không có "cấp cha" để về).

**Contrast / touch / motion:**
- Chữ mục cha muted trên nền bg ≥ 4.5:1; mục hiện tại text trên bg ≥ 7:1.
- Separator `ChevronRight` muted, contrast ≥ 3:1 (icon trang trí, không mang thông tin duy nhất).
- Không có motion khi hiện — breadcrumb là phần tĩnh; chỉ chuyển màu 150ms khi hover.

### 1.2. STYLE SẴN (chọn 1, lock `components.breadcrumb`)

| Style | Tên | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| 1 — `compact` (mặc định) | **"Gọn — chỉ cấp cha"** | Chỉ hiện **cấp cha gần nhất + mục hiện tại** (VD "‹ Danh mục / Sản phẩm"), các cấp trên gộp vào 1 nút "…" mở menu. 1 hàng, 13/400, separator ChevronRight 16. | Mobile web, tablet, màn sâu mà không muốn tốn 1 hàng dài. |
| 2 — `full` | **"Đầy đủ — cả cây"** | Hiện **toàn bộ cấp** từ gốc tới hiện tại (VD "Trang chủ / Shop / Danh mục / Sản phẩm"), cấp gốc là icon Home 16 thay chữ. Chữ mục cha muted, mục hiện tại 600. | Desktop / web màn rộng, admin, web thương mại điện tử — user cần thấy cả cây. |
| 3 — `dropdown` | **"Menu thả — cấp cha mở rộng"** | Chỉ hiện mục hiện tại + 1 nút ChevronDown: bấm mở menu liệt kê toàn bộ cấp cha (mỗi dòng 48 cao, icon + tên). Không hiện hàng dài. | Mobile web màn hẹp nhưng cây sâu, hoặc màn cần giữ hàng breadcrumb chỉ 1 mục. |

- Cả 3 style đều dùng token đã lock (màu, radius, font) — chỉ khác **cách hiện cấp**,
  không khác màu sắc hay font.
- Style theo 8 style lock: clean = separator mảnh, chữ 400; editorial = mục hiện tại
  serif 600; mono = separator là "/" text, không icon; bold = mục hiện tại primary đậm.

### 1.3. Mobile vs web
- **Mobile app:** KHÔNG dùng breadcrumb — dùng Back button (§4) + tiêu đề màn.
  Mobile web (trình duyệt): dùng `compact` (style 1), tối đa 2 mục hiện, còn lại gộp "…".
- **Tablet:** `compact` hoặc `dropdown`; hàng breadcrumb cao 36, padding ngang 24.
- **Web desktop:** `full` (style 2) là chuẩn; nếu cây > 5 cấp thì tự gộp cấp giữa
  thành "…" (VD "Trang chủ / … / Danh mục / Sản phẩm"), bấm "…" mở menu đủ cấp.

### 1.4. Chống AI hóa
- Breadcrumb không phải chỗ khoe design: không gradient nền, không pill màu cho từng mục,
  không badge, không icon trang trí mỗi cấp. Chỉ 1 điểm nhấn duy nhất: **mục hiện tại đậm hơn**.
- Không căn giữa breadcrumb — luôn căn trái, theo luồng đọc.
- Không viết breadcrumb bằng chữ ALL-CAPS hay eyebrow trên mọi màn.

---

## 2. Pagination — Phân trang

Gọi: `UniSkin pagination`, `UniSkin pagination numbers|prev-next|infinite`.

### 2.1. CHUẨN THIẾT KẾ

**Kích thước:**
- Nút số trang: 40×40 (mobile) / 36×36 (web desktop), chữ 15/500, bo theo radius
  của style đã lock (clean 12, editorial 4, mono 0).
- Nút Trước / Sau: cao 40, padding ngang 16, icon Lucide `ChevronLeft` / `ChevronRight` 20
  + chữ "Trước" / "Sau" 15/500. Trên mobile hẹp chỉ giữ icon (vẫn 44×44 vùng chạm).
- Khoảng cách: giữa các nút 8, cụm pagination cách nội dung trên 24, cách đáy màn 16 + safe area.
- Dấu "…": 1 ô 40×40, chữ "…" 15 muted, **không bấm được**, chỉ báo có trang bị ẩn.

**Các trạng thái:**
- Mặc định: số trang muted trên nền surface, viền 1px border.
- Trang hiện tại: nền primary, chữ trắng (contrast trắng/primary ≥ 4.5:1), weight 600,
  **không bấm được**; khác hẳn bằng cả màu + độ đậm + nền — người mù màu vẫn phân biệt được.
- Hover (web) / chạm: nền surface chuyển sang màu primary nhạt (10% opacity) + viền primary.
- Tắt (disabled): nút Trước ở trang 1, nút Sau ở trang cuối — opacity 40%, không bấm,
  không hover; icon + chữ đều mờ (không chỉ mờ icon).
- Đang tải trang mới: giữ số trang cũ hiện, thêm skeleton cho vùng nội dung (không skeleton
  cho cụm pagination), không khóa nút quá 3 giây; lỗi tải → toast error + giữ nguyên trang cũ.

**Hành vi:**
- Bấm số trang / Trước / Sau → tải trang đó, **cuộn lên đầu danh sách** (mobile: về đầu list,
  web: về đầu vùng nội dung), focus về tiêu đề danh sách cho VoiceOver.
- Không tải lại toàn màn — chỉ đổi vùng danh sách.
- Hiển thị tối đa 5 số trang + 2 dấu "…" (VD "1 … 4 5 6 … 20"); trang hiện tại luôn ở giữa
  cụm số khi có thể. Tổng ≤ 20 trang thì hiện hết số, không cần "…".
- URL web: đổi query `?page=N` để user chia sẻ / quay lại đúng trang; nút Back của trình duyệt
  phải về trang trước, không về đầu danh sách.
- VoiceOver / TalkBack: nút trang hiện tại đọc "Trang 5, trang hiện tại"; nút tắt đọc "không khả dụng".

**Khi nào dùng / KHÔNG dùng:**
- Dùng: danh sách dài có thứ tự ổn định (kết quả tìm kiếm, đơn hàng, bài viết),
  user cần quay lại 1 trang cụ thể, cần chia sẻ link tới đúng trang.
- KHÔNG dùng: feed vô hạn / nội dung khám phá (dùng cuộn vô hạn, style 3),
  danh sách < 2 trang (không có gì để phân trang), mobile app danh sách ngắn
  (dùng nút "Xem thêm", xem §2.2).

**Contrast / touch / motion:**
- Chữ số trang muted trên surface ≥ 4.5:1; trang hiện tại trắng trên primary ≥ 4.5:1.
- Mọi nút ≥ 44×44pt iOS / 48×48dp Android (nút 36 web vẫn giữ vùng chạm 44 bằng padding).
- Motion: đổi trang fade nội dung 200ms; nút bấm scale nhẹ 95% → 100% trong 150ms
  (style bold/vivid) hoặc chỉ đổi màu 150ms (clean/pro/mono). Tôn trọng Reduce Motion.

### 2.2. STYLE SẴN (chọn 1, lock `components.pagination`)

| Style | Tên | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| 1 — `numbers` | **"Số trang gọn"** | Hiện đủ số trang (tối đa 5 số + "…"), trang hiện tại nền primary. Không có chữ Trước/Sau, chỉ icon Chevron 2 đầu. Gọn, đủ thông tin. | Web desktop, tablet, danh sách cần nhảy tới trang cụ thể. |
| 2 — `prev-next` (mặc định) | **"Trước–Sau + số"** | Nút "‹ Trước" + số trang hiện tại dạng "Trang 5 / 20" + "Sau ›". Không liệt kê từng số. Rộng rãi, dễ bấm, ít chữ. | Mobile app, danh sách xem lần lượt, user ít khi nhảy xa. |
| 3 — `infinite` | **"Cuộn vô hạn"** | Không có số trang. Cuộn tới cuối tự tải thêm; có nút "Xem thêm" 48 cao khi chưa muốn tự tải, và dòng "Đã hết — 128 mục" khi hết. Có nút "Về đầu" (Lucide `ArrowUp`) hiện khi cuộn sâu. | Feed, khám phá, mobile — nội dung không cần quay lại trang cụ thể. |

- Cả 3 style đều dùng token đã lock — chỉ khác **cách di chuyển giữa các trang**,
  không khác màu hay font.
- Style theo 8 style lock: editorial = số trang serif, không nền primary mà gạch dưới 2px
  cho trang hiện tại; mono = nút vuông radius 0, viền đậm 2px; soft = nút bo 999 (pill).

### 2.3. Mobile vs web
- **Mobile app:** mặc định `prev-next` hoặc `infinite`; KHÔNG dùng `numbers` (5 số + 2 nút
  không đủ chỗ 375px, chữ bị cắt). Nút Trước/Sau tối thiểu 44×44, đặt dính đáy danh sách,
  cách đáy 16 + safe area.
- **Tablet:** `numbers` với tối đa 5 số, hoặc `prev-next`; cụm pagination căn giữa.
- **Web desktop:** `numbers` là chuẩn; `infinite` chỉ cho feed/khám phá. Pagination
  luôn có `?page=N` trong URL; mobile web dùng `prev-next` (1 tay bấm được).

### 2.4. Chống AI hóa
- Pagination không phải chỗ trang trí: không gradient cho nút trang hiện tại,
  không pill màu cho từng số, không badge "Trang hot", không 3 nút đều nổi bật.
  Chỉ 1 điểm nhấn: **trang hiện tại**.
- Không hiện tổng số trang bằng số bịa ("1.000+ trang") — không có số thật thì
  chỉ hiện "Trang 5 / 20" khi biết tổng, không thì chỉ "Trang 5" + nút Sau.
- Không căn giữa mọi thứ: cụm pagination căn giữa là được, nhưng nội dung danh sách
  vẫn căn trái như thường.

---

## 3. Stepper — Các bước theo trình tự

Gọi: `UniSkin stepper`, `UniSkin stepper dots|numbered|bar`.

"Stepper" ở đây là **chỉ báo tiến trình theo bước** (VD Đăng ký 3 bước, Đặt hàng 4 bước),
không phải bộ tăng/giảm số lượng (+/−) — bộ tăng/giảm số lượng là 1 form control, xem
`references/form-controls.md`.

### 3.1. CHUẨN THIẾT KẾ

**Kích thước:**
- Dạng chấm (dots): chấm 8, chấm active 24×8 (pill dài), khoảng cách 8.
- Dạng số (numbered): vòng tròn 32, số 14/600 bên trong; đường nối giữa các vòng dài 24–40,
  dày 2px. Label dưới mỗi vòng: chữ 12/400, tối đa 2 dòng, rộng tối đa 72/vòng.
- Dạng thanh (bar): thanh cao 4, bo 999, dài bằng chiều rộng vùng nội dung.
- Toàn cụm: cao 56–72 (tùy có label hay không), padding ngang 16, cách tiêu đề màn 16,
  cách nội dung dưới 24.

**Các trạng thái:**
- Bước đã xong: vòng nền primary, icon Lucide `Check` 16 trắng (không hiện số nữa);
  đường nối tới bước đó màu primary. Label bước đã xong màu muted.
- Bước hiện tại: vòng viền 2px primary, nền surface, số primary 600; label bước hiện tại
  màu text, weight 600. **Đây là điểm nhấn duy nhất của cụm.**
- Bước chưa tới: vòng nền surface, viền 1px border, số muted; đường nối màu border;
  label muted.
- Lỗi ở 1 bước: vòng nền error, icon Lucide `AlertCircle` 16 trắng; label bước đó màu
  error + chữ "Kiểm tra lại" — không chỉ đổi màu vòng.
- Bước tắt (không được nhảy tới): số muted, opacity 60%, không bấm.

**Hành vi:**
- Bấm bước **đã xong** → quay lại bước đó, giữ dữ liệu đã nhập; bấm bước **chưa tới** →
  không làm gì (hoặc toast nhẹ "Hoàn thành bước 2 trước").
- Nút "Tiếp tục" / "Quay lại" nằm ở cuối màn (không nằm trong stepper) — stepper chỉ
  để xem vị trí + nhảy lại bước cũ, không thay nút điều hướng chính.
- Đổi bước: nội dung màn đổi theo, stepper cập nhật ngay; motion trượt nội dung 200ms
  theo hướng đi (tới = sang trái, lui = sang phải); Reduce Motion thì fade 100ms.
- VoiceOver / TalkBack: đọc "Bước 2 trên 4: Thông tin giao hàng, bước hiện tại";
  bước đã xong đọc "đã hoàn thành".

**Khi nào dùng / KHÔNG dùng:**
- Dùng: flow tuyến tính 2–6 bước, mỗi bước 1 việc (đăng ký, đặt hàng, tạo hồ sơ,
  onboarding có form). User cần biết còn mấy bước nữa.
- KHÔNG dùng: flow 1 bước (không có gì để đếm), > 6 bước (chia lại flow, hoặc gộp bước —
  stepper 7+ vòng không đọc được trên mobile), flow không tuyến tính (user đi lung tung —
  dùng tab / nav thay), bước không có thứ tự thật (không đánh số 01/02/03 cho nội dung
  không phải trình tự — vi phạm S1–S10 mục 6).

**Contrast / touch / motion:**
- Số trong vòng muted trên surface ≥ 4.5:1; số bước hiện tại primary trên surface ≥ 4.5:1;
  icon Check trắng trên primary ≥ 4.5:1.
- Vòng bấm được (bước đã xong) có vùng chạm 44×44 (vòng 32 + padding 6 mỗi bên).
- Motion đổi bước 200ms, không quá 300ms; thanh bar đổi chiều dài 250ms ease-out.

### 3.2. STYLE SẴN (chọn 1, lock `components.stepper`)

| Style | Tên | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| 1 — `dots` (mặc định) | **"Chấm tiến trình"** | Chỉ chấm tròn: chấm đã qua primary, chấm hiện tại pill dài 24×8, chấm chưa tới border. Không số, không label. Gọn nhất, chiếm ít chỗ nhất. | Mobile, onboarding, flow ngắn 2–4 bước, màn cần gọn. |
| 2 — `numbered` | **"Số + tên bước"** | Vòng số 32 + label tên bước dưới mỗi vòng + đường nối. User thấy rõ tên từng bước và mình đang ở bước nào. | Form dài, đặt hàng, đăng ký — user cần biết tên bước để quay lại đúng chỗ. |
| 3 — `bar` | **"Thanh tiến trình"** | 1 thanh ngang cao 4, phần đã qua primary, phần còn lại border; kèm chữ "Bước 2/4" 13/500 ở phải thanh. Không vòng, không chấm. | Flow rất dài nhưng không muốn tốn chiều cao, màn web, màn cần tối giản tuyệt đối. |

- Cả 3 style đều dùng token đã lock — chỉ khác **cách thể hiện vị trí**, không khác màu hay font.
- Style theo 8 style lock: editorial = số serif, đường nối mảnh 1px; mono = vòng vuông radius 0,
  đường nối dày 3px; soft = chấm bo 999, thanh bo 999; bold = vòng số to 36, bước hiện tại
  nền primary + số trắng.

### 3.3. Mobile vs web
- **Mobile app:** mặc định `dots`; `numbered` chỉ khi ≤ 4 bước và label ngắn (≤ 2 từ/bước),
  nếu không label tràn/vỡ. `bar` khi màn đã chật (VD form + bàn phím).
- **Tablet:** `numbered` là chuẩn (đủ chỗ cho label), `dots` cho onboarding.
- **Web desktop:** `numbered` là chuẩn; label đầy đủ, đường nối dài 40; `bar` cho flow
  thanh toán 1 cột hẹp.

### 3.4. Chống AI hóa
- Stepper không phải infographic: không gradient trên thanh, không icon generic trong vòng
  tròn màu (rocket/zap/shield) thay cho số bước, không 3 vòng đều nổi bật.
  Chỉ 1 điểm nhấn: **bước hiện tại**.
- Không đánh số bước bằng "01 / 02 / 03" kiểu trang trí khi nội dung không phải trình tự.
- Không thêm badge, banner "Gần xong rồi!" hay progress giả tạo — số bước phải là số thật.

---

## 4. Back Button — Nút quay lại

Gọi: `UniSkin back`, `UniSkin back icon|icon-label|text`.

### 4.1. CHUẨN THIẾT KẾ

**Kích thước:**
- Nút icon: 44×44 vùng chạm, icon Lucide `ChevronLeft` (iOS) / `ArrowLeft` (Android, web)
  size 24, stroke 2. iOS dùng ChevronLeft theo HIG; Android/web dùng ArrowLeft theo M3.
- Nút icon + label: cao 44, padding ngang 12, icon 20 + chữ "Quay lại" 17/400,
  khoảng cách icon → chữ 4.
- Nút text: cao 44, padding ngang 12, chữ "‹ Quay lại" 17/400 màu primary (chỉ dùng
  khi màn rất hẹp và đã có tiêu đề rõ).
- Vị trí: góc trái trên của header, cách mép trái 8–16, cùng hàng với tiêu đề màn;
  không đặt back ở đáy màn (đáy là chỗ của CTA chính).

**Các trạng thái:**
- Mặc định: icon màu text (không phải primary — back là hành động phụ, không phải CTA).
- Hover (web) / chạm: nền surface pill nhạt (bo 999) sau icon, 200ms; không đổi màu icon
  thành primary đậm.
- Tắt (disabled): không có màn trước để về (màn gốc) → **ẩn nút luôn**, không hiện nút mờ.
  Không bao giờ hiện nút back mờ không bấm được.
- Đang có thay đổi chưa lưu: bấm back → hiện dialog xác nhận "Bỏ thay đổi?" (2 nút:
  "Ở lại" + "Bỏ"), không tự bỏ dữ liệu im lặng, không tự lưu im lặng.

**Hành vi:**
- Bấm → về màn vừa xem (theo stack điều hướng thật), không về "màn chủ" cố định.
- Vuốt từ mép trái (iOS) / nút back hệ thống (Android) = cùng hành vi với nút back trên màn.
- Web: bấm back = `history.back()` — phải khớp nút Back của trình duyệt; không tự
  chế stack riêng làm lệch nút trình duyệt.
- Không dùng back để đóng dialog/sheet — dialog/sheet có nút đóng X riêng
  (xem `references/bottom-sheet-modal.md`).
- VoiceOver / TalkBack: label "Quay lại" + tên màn trước nếu biết (VD "Quay lại trang
  Danh sách sản phẩm"); không đọc chỉ "nút".

**Khi nào dùng / KHÔNG dùng:**
- Dùng: mọi màn con (màn chi tiết, form, cài đặt con) — màn nào không phải màn gốc
  thì có back.
- KHÔNG dùng: màn gốc / tab chính (Home, Dashboard) — không có gì để quay lại;
  flow modal 1 bước (dùng nút đóng X); màn mà "quay lại" gây mất dữ liệu mà không
  có dialog xác nhận (phải thêm dialog trước, không bỏ back).

**Contrast / touch / motion:**
- Icon text trên nền bg/surface ≥ 4.5:1; back dạng text primary trên bg ≥ 4.5:1.
- Vùng chạm ≥ 44×44pt iOS / 48×48dp Android — icon 24 vẫn phải có padding đủ 44.
- Motion: màn trượt về 200–300ms theo hướng back (nội dung cũ trượt vào từ trái);
  Reduce Motion thì fade 100ms.

### 4.2. STYLE SẴN (chọn 1, lock `components.backButton`)

| Style | Tên | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| 1 — `icon` | **"Chỉ icon"** | Chỉ icon ChevronLeft/ArrowLeft 24, không chữ. Gọn nhất, chuẩn iOS/Android gốc. | Mọi app mobile, màn có tiêu đề rõ — chuẩn mặc định của hệ thống. |
| 2 — `icon-label` (mặc định) | **"Icon + Quay lại"** | Icon 20 + chữ "Quay lại" 17/400. Rõ nghĩa nhất, user không phải đoán icon. | App cho người lớn tuổi / ít rành công nghệ, web, màn mà icon đơn độc dễ nhầm. |
| 3 — `text` | **"Chữ + tên màn trước"** | Chữ "‹ Danh sách" — hiện tên màn trước thay cho "Quay lại". User biết chính xác bấm sẽ về đâu. | Web, app tin tức / thương mại điện tử nhiều cấp — giảm lạc đường. |

- Cả 3 style đều dùng token đã lock — chỉ khác **mức độ chữ đi kèm icon**,
  không khác màu hay font.
- Style theo 8 style lock: editorial = chữ serif cho label "Quay lại"; mono = icon
  ArrowLeft dày, không bo nền hover; soft = nền hover pill bo 999 rõ hơn.

### 4.3. Mobile vs web
- **Mobile app:** mặc định `icon` (iOS ChevronLeft, Android ArrowLeft); `icon-label`
  khi app hướng tới user lớn tuổi. Luôn 44×44, góc trái header.
- **Tablet:** như mobile; có thể dùng `text` khi màn chi tiết sâu.
- **Web desktop:** `icon-label` hoặc `text` là chuẩn (chuột hover cần chữ rõ);
  back nằm trong header, không nằm trong breadcrumb (breadcrumb là nhảy cấp, back là
  quay lại màn vừa xem — 2 việc khác nhau, không gộp).

### 4.4. Chống AI hóa
- Back button là phần phụ, không phải điểm nhấn: không nền gradient, không pill màu
  primary, không badge, không icon trong vòng tròn màu. Chỉ icon/chữ muted-text,
  nền hover nhạt nhất.
- Không viết "‹ Quay lại trang trước đó" dài dòng — 1–2 từ là đủ.
- Không đặt 2 nút back trên 1 màn (1 ở header + 1 ở đáy) — 1 màn 1 nút back.

---

## 5. Agent làm như thế nào khi user gọi

- `UniSkin breadcrumb` → breadcrumb `compact` (mặc định) theo style đã lock;
  `UniSkin breadcrumb full` → đổi sang style 2 cho màn đó, hỏi có lock luôn không.
- `UniSkin pagination` → pagination `prev-next` (mặc định mobile) / `numbers` (web);
  `UniSkin pagination infinite` → cuộn vô hạn + nút "Xem thêm".
- `UniSkin stepper` → stepper `dots` (mặc định); `UniSkin stepper numbered` → vòng số + label.
- `UniSkin back` → back button `icon-label` (mặc định); `UniSkin back icon` → chỉ icon.
- Chọn sẵn cả 4 một lần (Setup bước 5): ghi vào lock
  `components: {breadcrumb, pagination, stepper, backButton}` rồi chạy
  `generate_tokens.py` + `UniSkin check`.
- Không tự thêm breadcrumb vào mobile app, không tự thêm pagination số trang vào
  mobile hẹp, không tự đánh số bước cho nội dung không phải trình tự.
- Checklist trước khi giao: 375px không tràn (breadcrumb/pagination không cắt chữ),
  touch ≥ 44/48, contrast ≥ 4.5:1, icon Lucide, motion ≤ 300ms + Reduce Motion,
  1 điểm nhấn duy nhất trên màn.
