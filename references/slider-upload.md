# Slider / File Upload / Autocomplete / Map — Kéo chọn, tải file, gợi ý, bản đồ

Gọi: `UniSkin slider` / `UniSkin file-upload` / `UniSkin autocomplete` / `UniSkin map`.
Luật chung form: `references/form-controls.md` §0 (4 trạng thái bắt buộc, label luôn hiện,
lỗi = icon + chữ, không chỉ đổi màu). Luật sheet: `references/bottom-sheet-modal.md`.

QUAN TRỌNG (user chốt 01/12/2026 ~00:58): 4 thành phần này **được chọn sẵn trong lock
`components`** — user chọn 1 trong 3 dạng ở mỗi §, agent dùng đúng dạng đó khi dựng màn.
Khi chưa lock, các style dưới đây do **AGENT TỰ CHỌN khi thiết kế màn, theo ngữ cảnh**
(xem quy tắc quyết định ở § cuối mỗi thành phần). Đổi 1 thành phần không đổi style,
palette hay các thành phần khác — giống cơ chế `components.dropdown` đã có.

Khóa lock đề xuất (parent tổng hợp vào Setup Wizard + `check.py` sau):

```json
"components": {
  "slider": "single",     // single | range | withInput
  "fileUpload": "button", // dragdrop | button | camera
  "autocomplete": "below",// below | rich | fullscreen
  "map": "static"         // static | interactive | withList
}
```

Mặc định khi lock thiếu key: slider `single`, file upload `button`, autocomplete `below`,
map `static`.

## 0. Luật chung cho cả 4 thành phần

- **Touch target ≥ 48** (mobile) / **44** (iOS tối thiểu). Tay cầm slider, nút chọn file,
  dòng gợi ý, ghim bản đồ đều phải đạt ngưỡng — control nhỏ hơn thì mở rộng vùng chạm
  vô hình, không thu nhỏ control.
- **Trạng thái bắt buộc đủ:** mặc định / đang tương tác (kéo/chọn) / vô hiệu (disabled) /
  lỗi. Thiếu 1 trạng thái là chưa xong.
- **Vô hiệu:** mờ 50%, không bấm/kéo được, phải có lý do (chữ nhỏ/tooltip) — không để
  user đoán vì sao không dùng được.
- **Lỗi:** icon AlertCircle Lucide + chữ `error` dưới thành phần, không chỉ đổi màu viền.
  Lỗi thì giữ giá trị/file/lựa chọn cũ, không tự reset.
- **Màu — chỉ token đã lock:** phần active/đã chọn = `primary`; phần chưa chọn = `border`
  hoặc `muted` nhạt; chữ dùng `text` / `muted`; viền dùng `border`. Không dùng màu lạ
  ngoài token. Accent chỉ ở điểm nhấn duy nhất của thành phần (tay cầm slider, nút
  chính upload, ghim đã chọn trên bản đồ).
- **Contrast ≥ 4.5:1** cho mọi chữ (giá trị slider, tên file, dòng gợi ý, nhãn bản đồ)
  trên đúng nền nó đang nằm trên; icon/trạng thái ≥ 3:1. Không truyền thông tin chỉ
  bằng màu (VD file lỗi phải có icon + chữ, không chỉ đỏ).
- **Motion 150–300ms**, tôn trọng Reduce Motion (tắt trượt/nảy, chỉ đổi trạng thái ngay
  hoặc fade ≤ 150ms). Icon chỉ **Lucide** — cấm emoji/icon text.
- **Bàn phím / trợ năng:** slider điều được bằng mũi tên trái/phải (± bước) + PageUp/
  PageDown (± 10 bước); upload chọn file bằng Tab + Enter; autocomplete điều bằng
  mũi tên lên/xuống + Enter; bản đồ có phương án text thay thế (nhập địa chỉ) cho
  người không dùng được bản đồ. Focus visible (viền `primary` 2px).
- **Label luôn hiện** trên/dưới thành phần, không dùng placeholder thay label.

---

## 1. Slider — kéo chọn giá trị trong khoảng

### 1.0. Khi nào dùng / khi nào KHÔNG dùng
- **Dùng khi:** giá trị liên tục hoặc bậc thang trong 1 khoảng (giá tiền, khoảng cách,
  độ tuổi, âm lượng, độ sáng); user cần *cảm giác* khoảng hơn là con số chính xác.
- **KHÔNG dùng khi:** chỉ có 2–5 giá trị rời rạc cố định (dùng chip/segmented/radio —
  kéo slider để chọn 1 trong 3 mức là thừa); cần số chính xác tuyệt đối (VD nhập
  số tiền chuyển khoản — dùng ô nhập số, slider chỉ làm phụ); khoảng quá rộng mà
  bước quá nhỏ (VD 0–1.000.000 bước 1.000 — kéo 1px đã nhảy 10.000, không điều
  chính xác được → dùng nhập số + slider bước lớn).
- **Bước (step):** luôn có bước rõ ràng (VD giá bước 100k, tuổi bước 1, khoảng cách
  bước 1km); kéo thì dính vào bước gần nhất (snap), không để giá trị lẻ giữa 2 bước.
  Hiển thị giá trị hiện tại ngay trên/dưới slider, cập nhật theo thời gian thực khi kéo.

### 1.1. CHUẨN THIẾT KẾ (áp cho cả 3 style)
| Mục | Số đo / hành vi |
|---|---|
| Track (rãnh) | Cao 4–6, bo tròn theo radius của style (mono radius 0 thì vuông); phần đã chọn (từ đầu tới tay cầm) = `primary`, phần chưa chọn = `border` hoặc `muted` nhạt |
| Tay cầm (thumb) | Tròn 24–28 đường kính, nền `surface` (trắng), viền `primary` 2px + bóng `shadow-light` của style; vùng chạm vô hình mở rộng tới 48×48; đang kéo thì to lên 32 + bóng `shadow-medium` (motion ≤ 200ms) |
| Giá trị hiện tại | Chữ `text` 14–16 đậm, đặt trên tay cầm (bubble) hoặc cố định ở 1 đầu; bubble cao 28, bo `pill`, nền `text` + chữ trắng — chỉ hiện khi đang kéo (mặc định) hoặc luôn hiện (khi giá trị là thông tin chính) |
| Nhãn 2 đầu | Giá trị min/max chữ `muted` 12 ở 2 đầu track; đơn vị ghi rõ (VD "0đ", "10tr", "0km") — không để user đoán đơn vị |
| Trạng thái vô hiệu | Track + thumb mờ 50%, không kéo được, kèm lý do (VD "Đăng nhập để lọc theo giá") |
| Trạng thái lỗi | Viền track `error` + icon + chữ đỏ dưới slider (VD "Giá tối thiểu phải nhỏ hơn giá tối đa") |
| Bàn phím | Focus vào thumb → mũi tên ± 1 bước, Shift + mũi tên ± 10 bước; VoiceOver đọc "Giá tối đa, 5 triệu, kéo để thay đổi" |
| Haptic (mobile) | Rung nhẹ khi dính vào bước (nếu nền tảng hỗ trợ); Reduce Motion thì vẫn rung được (rung không phải motion hình ảnh) nhưng không bắt buộc |

### 1.2. STYLE SẴN — chọn 1 trong 3 (lock `components.slider`)

| # | Tên style | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| 1 | **"Một tay cầm"** (mặc định) | 1 thumb, chọn 1 giá trị (VD giá tối đa, khoảng cách tối đa); track từ đầu tới thumb tô `primary` | Mặc định: lọc "dưới X", âm lượng, độ sáng, 1 ngưỡng duy nhất |
| 2 | **"Khoảng 2 đầu"** | 2 thumb (min + max), chọn 1 khoảng; đoạn giữa 2 thumb tô `primary`, 2 đoạn ngoài `border`; 2 thumb không được vượt qua nhau (chạm nhau thì dừng) | Lọc giá từ–đến, độ tuổi từ–đến, khoảng thời gian — khi cả 2 đầu đều quan trọng |
| 3 | **"Có nhập số"** | Slider 1 hoặc 2 thumb + ô nhập số ở 2 đầu (hoặc 1 đầu); gõ số thì thumb nhảy theo, kéo thumb thì số đổi theo; 2 chiều đồng bộ | Web + lọc giá chính xác; user vừa muốn kéo nhanh vừa muốn gõ số chính xác |

- **Quy tắc quyết định khi chưa lock:** 1 ngưỡng → Một tay cầm; khoảng từ–đến → Khoảng
  2 đầu; web/cần số chính xác → Có nhập số (gộp với 1 trong 2 dạng trên).
- **Khác biệt cốt lõi:** Một tay cầm đơn giản nhất, 1 quyết định; Khoảng 2 đầu cho
  *cả 2 biên*; Có nhập số cho *độ chính xác*. Không dùng Khoảng 2 đầu khi chỉ cần
  1 đầu — thumb thừa là điểm nhấn thừa, vi phạm S4.

### 1.3. Mobile vs web khác nhau ở đâu
- **Mobile:** kéo bằng ngón tay, thumb 28 + vùng chạm 48; bubble giá trị hiện khi đang
  kéo (tay che track nên giá trị phải hiện trên thumb, không hiện dưới); 2 thumb
  trên mobile hẹp phải cách nhau tối thiểu 48 để ngón tay không chạm nhầm.
- **Web:** kéo chuột + nhập số (style 3 là mặc định nên dùng trên web); hover vào thumb
  hiện tooltip giá trị; bàn phím là phương án chính cho người dùng trợ năng.
- **Tablet:** như mobile khi dọc; như web (thêm ô nhập số) khi ngang và đủ chỗ.

### 1.4. CHỐNG AI HÓA (S1–S10) — riêng cho slider
- **S4 — 1 điểm nhấn duy nhất:** chỉ thumb + đoạn track đã chọn tô `primary`; nhãn
  min/max `muted`, không tô màu cả 2 đầu; bubble giá trị chỉ 1 cái, không hiện 3–4
  con số cùng lúc.
- **S5 — cấm gradient tím→xanh:** track đã chọn là `primary` phẳng, cấm gradient
  dọc track; cấm glassmorphism trên bubble giá trị (nền `text` phẳng).
- **S6 — cấm dấu hiệu AI:** không làm slider track dày + thumb to + bubble màu rực
  giống hệt slider template; thumb trắng viền `primary` + track mỏng 4px là đủ nhận ra,
  không cần trang trí thêm.
- **S7 — nội dung thật:** min/max/bước lấy từ dữ liệu thật (VD giá cao nhất trong
  danh sách thật), không bịa khoảng 0–1.000.000 khi sản phẩm đắt nhất chỉ 2 triệu.
- **Khoảng trắng lớn:** slider padding dọc 16–24 (chỗ cho thumb to lên khi kéo),
  không đặt 2 slider sát nhau dưới 24.

---

## 2. File Upload — chọn / tải file lên

### 2.0. Khi nào dùng / khi nào KHÔNG dùng
- **Dùng khi:** cần file từ user (ảnh đại diện, giấy tờ, hóa đơn, file đính kèm).
- **KHÔNG dùng khi:** chỉ cần chụp nhanh 1 ảnh (dùng thẳng camera, bỏ qua bước chọn
  file — xem style 3); chỉ cần chọn ảnh có sẵn trong app (dùng thư viện ảnh/grid
  chọn, không phải upload); file là bắt buộc nhưng user chưa có sẵn (VD giấy tờ
  chưa chụp — cho phép "Bổ sung sau", đừng chặn cả form vì 1 file).
- **Giới hạn phải nói trước:** loại file cho phép (VD JPG, PNG, PDF), dung lượng tối
  đa (VD 10MB), số file tối đa (VD tối đa 5 ảnh) — ghi rõ *trước* khi user chọn,
  không báo lỗi sau khi user đã chọn xong. File sai loại/quá nặng → báo ngay tại
  chỗ bằng icon + chữ `error`, giữ lại các file đúng đã chọn.

### 2.1. CHUẨN THIẾT KẾ (áp cho cả 3 style)
| Mục | Số đo / hành vi |
|---|---|
| Vùng chọn | Cao tối thiểu 96 (mobile) / 120 (web); bo góc = radius `card`; viền `border` 1px nét đứt (dashed) khi chưa có file — nét đứt là tín hiệu "thả file vào đây", khác viền liền của ô nhập |
| Icon + chữ | Icon UploadCloud Lucide 32 `muted` ở giữa (1 icon duy nhất); dòng chính chữ `text` 14 ("Kéo file vào đây hoặc bấm để chọn"); dòng phụ chữ `muted` 12 ("JPG, PNG, PDF — tối đa 10MB/file") |
| File đã chọn | Mỗi file 1 dòng cao 56: thumbnail/icon loại file (Image/FileText Lucide) + tên file + dung lượng + nút X (44×44) để xóa; quá dài thì tên file cắt giữa (VD "hop-dong-...-2026.pdf") |
| Đang tải lên | Progress bar mỏng 4 dưới dòng file (theo luật progress của app, màu `primary` phẳng) + % chữ `muted` 12; cho phép hủy từng file (nút X → icon X thành "Đã hủy") |
| Lỗi | File sai loại/quá nặng: dòng file đó viền `error` + icon AlertCircle + chữ đỏ ("File quá 10MB"); không xóa các file đúng khác |
| Vô hiệu | Vùng chọn mờ 50%, không bấm/kéo được, kèm lý do (VD "Đã đủ 5 ảnh") |
| Trạng thái trống | Chưa có file thì chỉ hiện vùng chọn; đã có file thì vùng chọn thu nhỏ thành nút "+ Thêm file" (không để vùng trống to chiếm chỗ) |

### 2.2. STYLE SẴN — chọn 1 trong 3 (lock `components.fileUpload`)

| # | Tên style | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| 1 | **"Kéo-thả"** | Vùng dashed lớn, kéo file từ máy thả vào là tải lên; bấm vào vùng cũng mở hộp chọn file | Web là chính (desktop có file để kéo); form đính kèm nhiều file, hóa đơn, giấy tờ |
| 2 | **"Nút chọn file"** (mặc định) | Không có vùng dashed to — chỉ 1 nút outline "Chọn file" (cao 48) + danh sách file đã chọn dưới nút; bấm nút mở hộp chọn file của hệ thống | Mặc định mobile + web: gọn, không chiếm chỗ, đủ dùng cho 1–2 file (ảnh đại diện, 1 giấy tờ) |
| 3 | **"Chụp ảnh trực tiếp"** | Nút chính mở camera ngay (icon Camera Lucide); dưới nút có dòng phụ "hoặc chọn từ thư viện" mở picker ảnh; ảnh chụp xong hiện thumbnail để xác nhận/chụp lại trước khi tải | Mobile là chính: CCCD, hóa đơn, biên lai, ảnh sản phẩm — khi file cần là ảnh chụp tại chỗ, không phải file có sẵn |

- **Quy tắc quyết định khi chưa lock:** web + nhiều file → Kéo-thả; 1–2 file, gọn →
  Nút chọn file; mobile + cần ảnh chụp tại chỗ (giấy tờ, hóa đơn) → Chụp ảnh trực tiếp.
- **Khác biệt cốt lõi:** Kéo-thả nhanh nhất cho *nhiều file trên desktop*; Nút chọn file
  gọn nhất, không chiếm diện tích màn; Chụp ảnh trực tiếp bỏ qua bước chọn file khi
  *nguồn file là camera*. Không dùng Kéo-thả trên mobile — mobile không có file để kéo.

### 2.3. Mobile vs web khác nhau ở đâu
- **Mobile:** Nút chọn file mở **action sheet hệ thống** (Chụp ảnh / Thư viện / Tệp);
  style Chụp ảnh trực tiếp là mặc định nên dùng; không có kéo-thả; ảnh chụp xong
  cho xem lại + chụp lại trước khi tải lên (không tự tải ảnh mờ/nhòe).
- **Web:** Kéo-thả là chính; kéo file vào vùng thì viền đổi sang `primary` 2px +
  nền `accent` nhạt để báo "thả được ở đây"; bấm vào vùng mở hộp chọn file; cho
  phép chọn nhiều file 1 lần (Ctrl/Cmd + click).
- **Quyền riêng tư:** camera/thư viện phải xin quyền đúng lúc (khi user bấm nút,
  không xin trước khi vào màn); từ chối quyền thì hiện hướng dẫn mở cài đặt, không
  để nút chết.

### 2.4. CHỐNG AI HÓA (S1–S10) — riêng cho file upload
- **S4 — 1 điểm nhấn duy nhất:** chỉ 1 icon UploadCloud + 1 dòng chính; không xếp
  thêm icon ảnh/file/video minh họa thành hàng trang trí; nút "Chọn file" là điểm
  nhấn duy nhất khi đã có file.
- **S5 — cấm gradient tím→xanh:** vùng dashed nền `surface` phẳng; khi kéo file vào
  thì nền `accent` nhạt phẳng, cấm gradient; cấm glassmorphism trên vùng upload nổi.
- **S6 — cấm dấu hiệu AI:** không làm vùng upload to chiếm nửa màn với icon cloud
  khổng lồ + 3 dòng chữ căn giữa giống template; vùng upload vừa đủ (96–120 cao),
  chữ lệch trái trên mobile, icon nhỏ gọn.
- **S7 — nội dung thật:** giới hạn loại file/dung lượng lấy từ yêu cầu thật của
  backend, không ghi "tối đa 10MB" khi server chỉ nhận 5MB; tên file hiện tên thật,
  không đổi tên thành "file-1.jpg".
- **Khoảng trắng lớn:** vùng upload padding 16–24, danh sách file mỗi dòng cách nhau 8,
  không nhồi thumbnail to vào dòng file (thumbnail 40×40 là đủ).

---

## 3. Autocomplete — gõ thì gợi ý ngay

Khác dropdown có search (`references/form-controls.md` §1) ở chỗ: dropdown chọn 1 trong
list *đóng* (VD tỉnh/thành có sẵn); autocomplete gợi ý từ list *mở* theo chuỗi user gõ
(VD địa chỉ, tên sản phẩm, tên người) — gợi ý thay đổi theo từng ký tự, và user có thể
nhập giá trị không có trong gợi ý.

### 3.0. Khi nào dùng / khi nào KHÔNG dùng
- **Dùng khi:** list gợi ý lớn hoặc mở (địa chỉ, tên đường, sản phẩm, người dùng);
  user thường biết trước mình cần gõ gì, chỉ cần gợi ý để gõ nhanh hơn.
- **KHÔNG dùng khi:** list đóng và ≤ 20 lựa chọn (dùng dropdown có search — gọn và
  rõ hơn); user không biết mình cần gì (dùng list duyệt + bộ lọc, không phải gõ);
  gợi ý không có dữ liệu thật (gợi ý bịa từ vài mẫu cứng là tệ hơn không có gợi ý).
- **Ngưỡng gợi ý:** bắt đầu gợi ý sau **2 ký tự** (1 ký tự thì gợi ý quá rộng, vô dụng);
  tối đa hiện **5–7 gợi ý** (quá thì user phải cuộn trong dropdown nhỏ); debounce
  **200–300ms** sau khi ngừng gõ mới gọi gợi ý (không gọi API mỗi ký tự).

### 3.1. CHUẨN THIẾT KẾ (áp cho cả 3 style)
| Mục | Số đo / hành vi |
|---|---|
| Field | Cao 48, bo góc = radius `input`, viền `border` 1px; icon Search Lucide 20 bên trái; focus thì viền `primary` 2px; đang tải gợi ý thì icon phải thành spinner nhỏ (không thêm spinner khác) |
| Danh sách gợi ý | Thả ngay dưới field, rộng bằng field, bo góc = radius `card`, bóng `shadow-medium`; mỗi dòng cao 48–56, 1 dòng/ngắn gọn; bấm ngoài thì đóng, giữ lại chuỗi đã gõ |
| Dòng gợi ý | Chữ khớp với chuỗi gõ được **in đậm** (`text` đậm), phần còn lại `text` thường; dòng phụ (VD địa chỉ đầy đủ) chữ `muted` 12; đã chọn (bằng bàn phím) thì nền `accent` nhạt |
| Không có kết quả | Hiện empty state 1 dòng: "Không tìm thấy 'xxx'" + gợi ý hành động ("Nhấn Enter để dùng 'xxx'" nếu cho phép giá trị tự do, hoặc "Thử từ khóa khác" nếu list đóng) — không để list trắng |
| Bàn phím | Mũi tên xuống/mở list, lên/xuống di chuyển, Enter chọn, Esc đóng; VoiceOver đọc số gợi ý ("5 gợi ý") |
| Giá trị tự do | Nếu cho phép nhập ngoài gợi ý: Enter khi không chọn gợi ý nào thì dùng đúng chuỗi đã gõ; nếu list đóng: Enter không làm gì, phải chọn 1 gợi ý (và nói rõ bằng chữ nhỏ "Chọn 1 gợi ý bên dưới") |
| Vô hiệu / lỗi | Vô hiệu: field mờ 50% + lý do; lỗi: icon + chữ `error` dưới field, giữ chuỗi đã gõ |

### 3.2. STYLE SẴN — chọn 1 trong 3 (lock `components.autocomplete`)

| # | Tên style | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| 1 | **"Gợi ý dưới field"** (mặc định) | List thả ngay dưới field, tối đa 5–7 dòng, mỗi dòng 1–2 dòng chữ | Mặc định: nhập địa chỉ, tên sản phẩm, tìm người — gọn, không rời khỏi form |
| 2 | **"Gợi ý + ảnh/icon"** | Mỗi dòng gợi ý có thumbnail/icon 40×40 bên trái (ảnh sản phẩm, avatar người, icon loại địa điểm) + tên + dòng phụ | Tìm sản phẩm, tìm người, chọn địa điểm — khi nhìn hình giúp phân biệt nhanh hơn đọc chữ |
| 3 | **"Tìm kiếm toàn màn"** | Bấm vào field thì mở màn riêng (mobile: full-screen; web: modal rộng): ô search lớn trên cùng + list gợi ý full chiều cao + lịch sử tìm kiếm gần đây ở trên cùng khi chưa gõ | Tìm kiếm là nhiệm vụ chính của màn (VD tìm địa điểm trên bản đồ, tìm sản phẩm trong kho lớn); list gợi ý dài, cần xem nhiều |

- **Quy tắc quyết định khi chưa lock:** form thường, gợi ý ngắn → Gợi ý dưới field;
  cần phân biệt bằng hình → Gợi ý + ảnh/icon; tìm kiếm là nhiệm vụ chính / list dài
  → Tìm kiếm toàn màn.
- **Khác biệt cốt lõi:** Gợi ý dưới field không rời khỏi ngữ cảnh form; Gợi ý + ảnh
  đổi *tốc độ nhận biết* (nhìn hình nhanh hơn đọc); Toàn màn đổi *không gian* (đủ
  chỗ cho lịch sử + nhiều gợi ý). Không dùng Toàn màn cho 1 field phụ trong form dài
  — mở màn mới chỉ để chọn 1 gợi ý là phá mạch form.

### 3.3. Mobile vs web khác nhau ở đâu
- **Mobile:** gợi ý dưới field dễ bị bàn phím che — khi field gần đáy màn, list gợi ý
  hiện **phía trên field** hoặc đẩy field lên (scroll form); style Toàn màn là
  phương án an toàn nhất trên mobile khi gợi ý quan trọng.
- **Web:** gợi ý dưới field là chính; hover vào dòng gợi ý thì nền `accent` nhạt;
  bàn phím là phương án chính (mũi tên + Enter); debounce 200ms vì gõ nhanh.
- **Lịch sử tìm kiếm:** chỉ hiện trong style Toàn màn (và chỉ khi có lịch sử thật);
  mỗi mục lịch sử có icon Clock Lucide + nút X xóa từng mục; tối đa 5 mục.

### 3.4. CHỐNG AI HÓA (S1–S10) — riêng cho autocomplete
- **S4 — 1 điểm nhấn duy nhất:** chỉ phần chữ khớp được in đậm; không tô `primary`
  cả dòng gợi ý, không thêm badge/tag màu vào từng dòng; dòng đang chọn chỉ nền
  `accent` nhạt.
- **S5 — cấm gradient tím→xanh:** list gợi ý nền `surface` phẳng; cấm gradient trên
  field search, cấm glassmorphism trên list thả.
- **S6 — cấm dấu hiệu AI:** không hiện 10 gợi ý giống hệt nhau + icon giống hệt nhau
  như list template; mỗi gợi ý có dòng phụ thật khác nhau (địa chỉ/tên riêng), không
  lặp 1 mẫu câu.
- **S7 — nội dung thật:** gợi ý lấy từ dữ liệu thật (API/từ điển của app); không bịa
  gợi ý mẫu; lịch sử tìm kiếm chỉ hiện khi user đã tìm thật.
- **Khoảng trắng lớn:** mỗi dòng gợi ý padding 12–16, khoảng cách field–list 4–8,
  không nhồi thêm mô tả dài vào dòng gợi ý (tối đa 2 dòng chữ/dòng).

---

## 4. Map — bản đồ

### 4.0. Khi nào dùng / khi nào KHÔNG dùng
- **Dùng khi:** chọn vị trí (địa chỉ giao hàng, điểm hẹn, vị trí cửa hàng); xem vị
  trí các điểm trên bản đồ; chỉ đường/ước tính khoảng cách.
- **KHÔNG dùng khi:** chỉ cần địa chỉ dạng chữ (dùng autocomplete địa chỉ — nhanh hơn
  mở bản đồ); chỉ cần hiển thị 1 địa chỉ cố định (dùng dòng text + nút "Mở bản đồ"
  ra app ngoài, đừng nhúng cả bản đồ vào màn); màn đã chật và vị trí chỉ là thông
  tin phụ (dùng thumbnail bản đồ tĩnh nhỏ, bấm mới mở bản đồ đầy đủ).
- **Luôn có phương án text:** mọi tác vụ trên bản đồ (chọn vị trí, tìm địa điểm) đều
  làm được bằng nhập địa chỉ/autocomplete — bản đồ không phải là đường duy nhất.
  Người không dùng được bản đồ (khiếm thị, mạng yếu) vẫn hoàn thành được nhiệm vụ.
- **Vị trí mặc định:** mở bản đồ ở vị trí hiện tại của user (nếu cho phép) hoặc vị trí
  đã chọn trước đó; không mặc định về 1 tọa độ bịa (VD 0,0 giữa biển) hay trung tâm
  thành phố không liên quan.

### 4.1. CHUẨN THIẾT KẾ (áp cho cả 3 style)
| Mục | Số đo / hành vi |
|---|---|
| Khung bản đồ | Bo góc = radius `card`; viền `border` 1px; mobile: chiều cao tối thiểu 240 (xem) / full màn (chọn điểm); web: cao 360–480 trong card |
| Ghim (pin) | Ghim đã chọn: icon MapPin Lucide 28 màu `primary` + bóng `shadow-light`; ghim thường: MapPin 24 `muted` hoặc màu `text`; ghim phải có vùng chạm 48×48; ghim đã chọn to hơn ghim thường, không dùng 2 màu rực khác nhau |
| Nút điều khiển | Nút vị trí hiện tại (icon LocateFixed Lucide, 44×44, nền `surface`, bo tròn, bóng `shadow-light`) góc phải dưới; nút +/− zoom gom 1 cụm 44×44 mỗi nút (web là chính; mobile dùng chụm 2 ngón, không cần nút zoom) |
| Thông tin điểm | Chạm ghim → bottom sheet (mobile) / card nổi (web) hiện tên + địa chỉ + khoảng cách + nút chính ("Chọn điểm này" / "Chỉ đường"); sheet theo `references/bottom-sheet-modal.md` (peek → half) |
| Tải / lỗi | Đang tải bản đồ: skeleton khung xám (theo `references/skeleton.md`, tối đa 3s), không để khung trắng; lỗi mạng/không tải được: empty state trong khung ("Không tải được bản đồ" + nút "Thử lại" + dòng "Hoặc nhập địa chỉ bên dưới" dẫn tới autocomplete) |
| Vô hiệu | Bản đồ xem-only thì tắt kéo/chọn ghim, vẫn cho zoom/xem; ghi rõ bằng chữ nhỏ nếu cần ("Bản đồ chỉ để xem") |
| Quyền vị trí | Xin quyền vị trí đúng lúc (khi user bấm nút vị trí hiện tại, không xin khi vừa vào màn); từ chối thì bản đồ vẫn mở ở vị trí mặc định + hiện hướng dẫn bật quyền, không chặn màn |

### 4.2. STYLE SẴN — chọn 1 trong 3 (lock `components.map`)

| # | Tên style | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| 1 | **"Bản đồ tĩnh + ghim"** (mặc định) | Ảnh/khung bản đồ không kéo được (hoặc kéo nhẹ để xem), 1 ghim vị trí duy nhất, bấm ghim xem thông tin; không chọn điểm mới | Mặc định: hiển thị vị trí cửa hàng, địa chỉ đã có, màn chi tiết — khi vị trí chỉ để xem |
| 2 | **"Bản đồ tương tác chọn điểm"** | Kéo/thả bản đồ, ghim giữa màn (ghim cố định giữa, bản đồ di chuyển dưới ghim) hoặc thả ghim bằng chạm giữ; nút "Xác nhận vị trí này" (primary, cao 48) ở đáy; địa chỉ của ghim hiện text cập nhật theo thời gian thực | Chọn điểm giao hàng, điểm hẹn, vị trí đăng tin — khi user phải tự chọn vị trí trên bản đồ |
| 3 | **"Bản đồ + danh sách"** | Bản đồ 1 nửa màn + list các điểm gần đó ở nửa còn lại; chạm ghim thì dòng tương ứng trong list sáng lên (nền `accent` nhạt) và ngược lại — 2 chiều đồng bộ | Tìm cửa hàng/quán gần đây, chọn chi nhánh, xem nhiều điểm cùng lúc — khi cần so sánh các điểm |

- **Quy tắc quyết định khi chưa lock:** chỉ xem 1 vị trí → Bản đồ tĩnh + ghim; user
  phải chọn vị trí → Bản đồ tương tác chọn điểm; nhiều điểm để so sánh → Bản đồ +
  danh sách.
- **Khác biệt cốt lõi:** Tĩnh + ghim là *xem*; Tương tác là *chọn 1 điểm*; Bản đồ +
  danh sách là *so sánh nhiều điểm*. Không dùng Bản đồ + danh sách khi chỉ có 1 điểm
  — list 1 dòng là list thừa.

### 4.3. Mobile vs web khác nhau ở đâu
- **Mobile:** bản đồ chọn điểm **full màn** (style 2) với ghim giữa màn + nút xác nhận
  dính đáy trong tầm ngón cái; dùng chụm 2 ngón để zoom, không cần nút +/−; vị trí
  hiện tại lấy từ GPS; sheet thông tin điểm trượt từ dưới.
- **Web:** bản đồ trong **card** (không full màn trừ khi là màn bản đồ chuyên dụng);
  nút +/− zoom + kéo chuột là chính; tìm địa điểm bằng autocomplete trên cùng bản đồ
  (ô search nổi trên góc trái bản đồ, nền `surface`, bóng `shadow-light`).
- **Hiệu năng:** mobile giới hạn số ghim hiện cùng lúc (tối đa ~20, quá thì gom cụm
  cluster thành 1 ghim số); web có thể hiện nhiều hơn nhưng vẫn gom cụm khi > 50.

### 4.4. CHỐNG AI HÓA (S1–S10) — riêng cho map
- **S4 — 1 điểm nhấn duy nhất:** chỉ ghim đã chọn màu `primary`; các ghim khác
  `muted`/`text`, không tô mỗi loại địa điểm 1 màu (đỏ/vàng/xanh lá) như bản đồ
  template; nút chính trên bản đồ chỉ 1 nút ("Xác nhận vị trí này").
- **S5 — cấm gradient tím→xanh:** khung bản đồ và card thông tin nền `surface` phẳng;
  cấm gradient trên header bản đồ, cấm glassmorphism trên ô search nổi (nền `surface`
  phẳng + bóng `shadow-light` là đủ).
- **S6 — cấm dấu hiệu AI:** không xếp ghim đều nhau thành lưới + card thông tin
  bo tròn giống hệt nhau như bản đồ mẫu; ghim theo vị trí thật (lệch, cụm, thưa
  là bình thường); card thông tin lệch trái, nút gom phải.
- **S7 — nội dung thật:** vị trí/ghim/địa chỉ lấy từ dữ liệu thật; không bịa ghim mẫu
  quanh vị trí user để bản đồ "trông đầy"; không có điểm nào thì list hiện empty
  state thật ("Không có cửa hàng gần đây").
- **Khoảng trắng lớn:** card thông tin trên bản đồ padding 16, khoảng cách các nút
  điều khiển ≥ 12, không nhồi 4–5 nút điều khiển lên góc bản đồ (tối đa 2 cụm:
  vị trí hiện tại + zoom).
