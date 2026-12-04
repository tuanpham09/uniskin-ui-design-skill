# Date Picker / Time Picker / Calendar — Chọn ngày, giờ, xem lịch

Gọi: `UniSkin date-picker` / `UniSkin time-picker` / `UniSkin calendar`.
Chi tiết về sheet mở từ dưới: `references/bottom-sheet-modal.md`.
Luật chung form: `references/form-controls.md` §0 (4 trạng thái bắt buộc, label luôn hiện,
lỗi = icon + chữ, không chỉ đổi màu).

QUAN TRỌNG (user chốt 01/12/2026 ~00:58): 3 thành phần này **được chọn sẵn trong lock
`components`** — user chọn 1 trong 3 dạng ở mỗi §, agent dùng đúng dạng đó khi dựng màn.
Khi chưa lock, các style dưới đây do **AGENT TỰ CHỌN khi thiết kế màn, theo ngữ cảnh**
(xem quy tắc quyết định ở §4 cuối mỗi thành phần). Đổi 1 thành phần không đổi style,
palette hay các thành phần khác — giống cơ chế `components.dropdown` đã có.

Khóa lock đề xuất (parent tổng hợp vào Setup Wizard + `check.py` sau):

```json
"components": {
  "datePicker": "month",   // month | wheel | typed
  "timePicker": "wheel",   // wheel | clock | typed
  "calendar": "month"      // month | multi | events
}
```

Mặc định khi lock thiếu key: date picker `month`, time picker `wheel`, calendar `month`.

## 0. Luật chung cho cả 3 thành phần

- **Touch target ≥ 48** (mobile) / **44** (iOS tối thiểu). Ô ngày trong lưới lịch tối thiểu
  40×40pt, nhưng vùng chạm mở rộng vô hình lên 44×44 — không thu nhỏ ô dưới 40.
- **Trạng thái bắt buộc đủ:** mặc định / đã chọn / hôm nay (today) / vô hiệu (disabled) /
  lỗi / đang mở (focused). Thiếu 1 trạng thái là chưa xong.
- **Vô hiệu:** mờ 50%, không bấm được, phải có lý do (VD ngày đã qua, hết chỗ) — không để
  user đoán vì sao không bấm được. Ngày vô hiệu vẫn hiện (mờ), không giấu hẳn khỏi lịch.
- **Lỗi:** icon AlertCircle Lucide + chữ `error` dưới field, không chỉ đổi màu viền.
  Ngày không hợp lệ (VD ngày kết thúc trước ngày bắt đầu) thì giữ lựa chọn cũ, không tự reset.
- **Màu — chỉ token đã lock:** ngày đã chọn = nền `primary` + chữ trắng (`on-primary`,
  trắng/primary ≥ 4.5:1 đã kiểm ở C8/C9); ngày hôm nay = viền `primary` 1px + chữ `text`,
  không tô nền; ngày vô hiệu = chữ `muted` mờ 50%; viền dùng `border`; chữ dùng `text` /
  `muted`. Không dùng màu lạ ngoài token.
- **Định dạng ngày theo locale:** Việt Nam `dd/MM/yyyy` (VD 01/12/2026), không dùng
  `MM/dd/yyyy` khi locale là vi-VN. Thứ viết tắt 2 chữ (T2, T3, ..., CN), không viết tắt 1 chữ.
- **Label luôn hiện trên field**, không dùng placeholder thay label. Field luôn hiện giá trị
  đã chọn dạng text đầy đủ (VD "Thứ Hai, 01/12/2026"), không hiện mỗi số.
- **Motion 150–300ms**, tôn trọng Reduce Motion (tắt trượt/xoay, chỉ fade nhanh ≤ 150ms
  hoặc không motion). Icon chỉ **Lucide** (Calendar, Clock, ChevronLeft, ChevronRight, X,
  Check) — cấm emoji/icon text.
- **Bàn phím / trợ năng:** mọi chức năng làm được bằng bàn phím (Tab tới ngày, Enter chọn,
  mũi tên chuyển ngày); VoiceOver/TalkBack đọc "Thứ Hai, 1 tháng 12 năm 2026, đã chọn".
  Focus visible (viền `primary` 2px), không truyền thông tin chỉ bằng màu.

---

## 1. Date Picker — chọn 1 ngày (hoặc 1 khoảng ngày)

### 1.0. Khi nào dùng / khi nào KHÔNG dùng
- **Dùng khi:** ngày sinh, ngày hẹn, ngày đi / ngày về, ngày bắt đầu – kết thúc.
- **KHÔNG dùng khi:** chỉ cần chọn tháng/năm (dùng dropdown tháng + năm, gọn hơn lịch);
  chọn ngày trong 7 ngày tới (dùng chip ngang 7 ngày, nhanh hơn mở lịch); ngày đã biết
  trước và ít thay đổi (VD năm sinh — dùng nhập tay + bánh xe năm, cuộn lịch 30 năm là
  tra tấn). Khoảng ngày (range) chỉ dùng khi thật sự cần 2 đầu; 1 ngày thì đừng bắt
  user chọn 2 lần.
- **Khoảng ngày:** ngày bắt đầu và kết thúc hiện 2 field riêng, mỗi field mở cùng 1 lịch;
  ngày trong khoảng tô nền `accent` nhạt, 2 đầu tô `primary`; ngày kết thúc trước ngày
  bắt đầu thì báo lỗi ngay, không đợi bấm Xong.

### 1.1. CHUẨN THIẾT KẾ (áp cho cả 3 style)
| Mục | Số đo / hành vi |
|---|---|
| Field (đóng) | Cao 48, bo góc = radius `input` của style đã lock, viền `border` 1px; icon Calendar Lucide 20 bên phải (bên trái nếu RTL); chữ đã chọn = `text`, chưa chọn = placeholder `muted` (VD "Chọn ngày") |
| Lưới lịch | 7 cột, mỗi ô 40×40, khoảng cách giữa các ô ≥ 4; hàng thứ T2–CN cao 32, chữ `muted` 12–13, không bấm được |
| Header tháng | Tháng + năm chữ `text` 16 đậm, 2 nút ChevronLeft/Right 44×44 hai bên; bấm tháng/năm thì nhảy tới chọn tháng/năm nhanh (không bắt bấm từng tháng) |
| Ngày đã chọn | Nền `primary`, bo tròn 50% (tròn) hoặc radius `button` (nếu style mono radius 0 thì vuông), chữ trắng |
| Ngày hôm nay | Viền `primary` 1px, chữ `text` đậm; nếu hôm nay cũng là ngày đã chọn thì ưu tiên nền `primary` |
| Ngày vô hiệu | Chữ `muted` mờ 50%, không bấm; VD ngày quá khứ khi đặt lịch hẹn tương lai |
| Nút hành động | "Hủy" (ghost, chữ `muted`) + "Xong" (primary, chữ trắng) ở đáy; mobile: nút Xong full-width, cao 48 |
| Đổi tháng | Vuốt ngang ≤ 200ms hoặc bấm chevron; Reduce Motion thì đổi ngay không trượt |
| Đóng | Bấm ngoài / nút Hủy / vuốt sheet xuống; đóng không lưu thì giữ giá trị cũ |

### 1.2. STYLE SẴN — chọn 1 trong 3 (lock `components.datePicker`)

| # | Tên style | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| 1 | **"Lịch tháng"** (mặc định) | Lưới tháng đầy đủ, thấy cả tháng; chọn ngày bằng 1 chạm vào ô | Mặc định cho hầu hết trường hợp: đặt hẹn, chọn ngày đi, xem ngày trống |
| 2 | **"Cuộn bánh xe"** | 3 cột bánh xe dọc: ngày / tháng / năm, cuộn như iOS picker; không thấy lưới tháng | Ngày sinh, ngày xa hiện tại (cuộn năm nhanh hơn bấm từng tháng); mobile là chính |
| 3 | **"Nhập tay + lịch"** | Field cho gõ `dd/MM/yyyy` trực tiếp, icon lịch mở lưới tháng làm phương án phụ | Web + form nhập liệu nhanh; user đã biết chính xác ngày (VD nhập ngày trên giấy tờ) |

- **Quy tắc quyết định khi chưa lock:** ngày gần hiện tại (trong 3 tháng) → Lịch tháng;
  ngày xa (năm sinh, ngày hết hạn) → Cuộn bánh xe (mobile) hoặc Nhập tay + lịch (web);
  form web nhập liệu hàng loạt → Nhập tay + lịch.
- **Khác biệt cốt lõi:** Lịch tháng cho thấy *bối cảnh* (ngày trong tuần, ngày kề trước/sau);
  Cuộn bánh xe cho tốc độ *nhảy xa*; Nhập tay cho tốc độ *gõ chính xác*. Không dùng
  Lịch tháng để chọn năm sinh — bấm 300 lần sang tháng là lỗi thiết kế, không phải lỗi user.

### 1.3. Mobile vs web khác nhau ở đâu
- **Mobile:** mở bằng **bottom sheet** (peek → half → expanded, theo
  `references/bottom-sheet-modal.md`); lịch chiếm gần full chiều rộng, 1 tháng/màn;
  bánh xe là pattern gốc iOS/Android. Không dùng popover thả — popover trên mobile
  dễ tràn màn hình và che field.
- **Web:** lịch **thả xuống (popover)** ngay dưới field, rộng 320–360, bo góc = radius
  `card`, bóng `shadow-medium` của style; bấm ngoài thì đóng; có thể hiện 2 tháng cạnh
  nhau khi chọn khoảng ngày. Nhập tay là phương án chính, lịch là phụ.
- **Tablet:** như mobile (sheet) khi ở dọc; như web (popover) khi ở ngang và đủ chỗ.

### 1.4. CHỐNG AI HÓA (S1–S10) — riêng cho date picker
- **S4 — 1 điểm nhấn duy nhất:** trong lưới lịch chỉ ngày đã chọn được tô `primary`;
  ngày hôm nay chỉ viền, không tô thêm màu; không tô cả tuần, cả tháng, cả ngày lễ
  bằng màu rực — lễ/tết chỉ 1 chấm nhỏ `muted` dưới số ngày, không tô nền.
- **S5 — cấm gradient tím→xanh:** nền ngày đã chọn là `primary` phẳng, cấm gradient;
  cấm glassmorphism trên sheet lịch (nền `surface` phẳng, không mờ nền sau).
- **S1 — visual thesis:** trước khi dựng, ghi 1 dòng — VD "Lịch đặt hẹn: ngày trống
  phải đọc được trong 1 giây" — mọi quyết định (tô ngày trống hay ngày bận) theo dòng đó.
- **S6 — cấm dấu hiệu AI:** không bo tròn mọi ô giống hệt nhau + bóng đều nhau +
  header tháng căn giữa với icon 2 bên đối xứng hoàn hảo như template; tháng/năm lệch
  trái, nút điều hướng gom phải — có điểm bất đối xứng có chủ ý.
- **S7 — nội dung thật:** lịch hiện ngày/tháng/năm thật, không dùng ngày ví dụ
  "01/01/2000"; ngày trống/bận lấy từ dữ liệu thật của app, không bịa.
- **Khoảng trắng lớn:** lưới lịch padding 16, khoảng cách tháng–lưới 12, không nhồi
  thêm sự kiện/chú thích vào từng ô ngày.

---

## 2. Time Picker — chọn giờ + phút

### 2.0. Khi nào dùng / khi nào KHÔNG dùng
- **Dùng khi:** giờ hẹn, giờ nhắc, giờ mở/đóng, giờ bắt đầu – kết thúc.
- **KHÔNG dùng khi:** chỉ cần chọn khung giờ trong vài lựa chọn cố định (VD 9:00 / 14:00 /
  19:00 — dùng chip hoặc segmented, nhanh hơn mở picker); chọn khoảng thời lượng
  (VD 30 phút / 1 giờ — dùng slider hoặc chip, không phải time picker); giờ chỉ là
  thông tin phụ (VD giờ tạo đơn — tự điền, không bắt user chọn).
- **Định dạng giờ:** Việt Nam dùng **24 giờ** mặc định (`14:30`); chỉ dùng 12 giờ + AM/PM
  khi user/app yêu cầu rõ (VD app cho thị trường Mỹ). Không trộn 2 định dạng trong 1 app.
- **Bước phút:** mặc định bước 5 phút (00, 05, 10...); bước 1 phút chỉ khi thật sự cần
  (VD đặt báo thức); bước 15/30 phút cho đặt lịch hẹn (đủ chính xác, cuộn ít hơn).

### 2.1. CHUẨN THIẾT KẾ (áp cho cả 3 style)
| Mục | Số đo / hành vi |
|---|---|
| Field (đóng) | Cao 48, bo góc = radius `input`, viền `border` 1px; icon Clock Lucide 20 bên phải; giá trị hiện dạng `HH:mm` (VD "14:30"), chưa chọn = placeholder `muted` ("Chọn giờ") |
| Vùng chọn giờ | Mỗi hàng/cột chọn cao tối thiểu 44; số đang chọn chữ `text` 20 đậm, số kề mờ `muted`; số đã chọn tô `primary` (theo style) |
| Nút hành động | "Hủy" (ghost) + "Xong" (primary, cao 48); mobile Xong full-width ở đáy sheet |
| Xác nhận | Chọn giờ xong phải bấm Xong mới lưu; không tự lưu khi vừa cuộn tới số — cuộn nhỡ tay là mất giờ đã chọn |
| Lỗi | Giờ kết thúc trước giờ bắt đầu → icon + chữ `error` dưới field, giữ giá trị cũ |
| Đóng | Bấm ngoài / Hủy / vuốt sheet xuống; giữ giá trị cũ |

### 2.2. STYLE SẴN — chọn 1 trong 3 (lock `components.timePicker`)

| # | Tên style | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| 1 | **"Bánh xe giờ–phút"** (mặc định) | 2 cột bánh xe dọc (giờ \| phút), cuộn như iOS picker; cột đang chọn có nền `accent` nhạt | Mặc định mobile; chọn nhanh giờ hẹn, giờ nhắc |
| 2 | **"Đồng hồ mặt tròn"** | Mặt đồng hồ tròn, chấm giờ quanh viền, bấm/chạm vào số giờ rồi tới phút; kim chỉ giờ đã chọn | App đặt lịch, hẹn hò, đồng hồ báo thức — khi user nghĩ về giờ theo hình đồng hồ; mobile là chính |
| 3 | **"Nhập tay + AM/PM"** | 2 ô nhập số `HH` `:` `MM` + (nếu 12 giờ) segmented AM/PM; gõ số trực tiếp, Tab chuyển ô | Web + form nhập liệu nhanh; user biết chính xác giờ; desktop gõ phím nhanh hơn cuộn |

- **Quy tắc quyết định khi chưa lock:** mobile → Bánh xe (nhanh, 1 tay); app lịch/báo thức
  có tính hình ảnh → Đồng hồ mặt tròn; web/form nhập liệu → Nhập tay.
- **Khác biệt cốt lõi:** Bánh xe nhanh nhất cho *giờ gần hiện tại*; Đồng hồ trực quan nhất
  cho *giờ trong ngày* (sáng/chiều thấy ngay trên mặt); Nhập tay nhanh nhất cho *giờ
  chính xác đã biết*. Không dùng Đồng hồ mặt tròn trên web hẹp — mặt tròn chiếm chỗ,
  cuộn bánh xe gọn hơn.

### 2.3. Mobile vs web khác nhau ở đâu
- **Mobile:** Bánh xe hoặc Đồng hồ mặt tròn trong **bottom sheet**; thao tác 1 tay, ngón
  cái cuộn được cả 2 cột; không bắt gõ bàn phím số (mở bàn phím che nửa sheet).
- **Web:** Nhập tay là chính (gõ `1430` tự thành `14:30`); bánh xe chỉ là phương án phụ
  khi bấm icon đồng hồ; mặt tròn chỉ dùng khi màn rộng (≥ 768) vì chiếm diện tích.
- **Bước phút theo nền tảng:** mobile bước 5 (cuộn ít); web bước 1 vẫn ổn vì gõ số.

### 2.4. CHỐNG AI HÓA (S1–S10) — riêng cho time picker
- **S4 — 1 điểm nhấn duy nhất:** chỉ số giờ/phút đang chọn tô `primary`; các số còn lại
  `muted`, không tô thêm màu cho giờ sáng/chiều/đêm; AM/PM (nếu có) chỉ 1 đoạn active.
- **S5 — cấm gradient tím→xanh:** mặt đồng hồ nền `surface` phẳng, kim `primary` phẳng;
  cấm gradient trên mặt đồng hồ, cấm glassmorphism trên sheet giờ.
- **S6 — cấm dấu hiệu AI:** không xếp giờ/phút/AM-PM thành 3 cột đều nhau hoàn hảo với
  tiêu đề căn giữa giống template; giờ là điểm nhấn (chữ lớn hơn), phút lùi 1 bậc.
- **S7 — nội dung thật:** giờ mặc định = giờ hiện tại làm tròn lên bước gần nhất
  (VD bây giờ 14:23 → mặc định 14:30), không mặc định 00:00 hay 12:00 bịa.
- **Khoảng trắng lớn:** sheet giờ padding 16–24, không nhồi thêm lịch/ngày vào cùng sheet
  giờ — ngày và giờ là 2 sheet riêng (trừ khi là 1 field datetime duy nhất có lý do rõ).

---

## 3. Calendar — lịch xem + chọn ngày (khối lịch độc lập trên màn)

Khác date picker ở chỗ: date picker là **field + popup** để chọn 1 giá trị trong form;
calendar là **khối lịch đứng riêng trên màn** để xem, duyệt, chọn ngày trong ngữ cảnh
(VD màn lịch hẹn, lịch học, lịch đặt sân). Nếu chỉ cần chọn 1 ngày trong form → dùng
date picker (§1), không dựng cả khối calendar.

### 3.0. Khi nào dùng / khi nào KHÔNG dùng
- **Dùng khi:** màn chính là lịch (xem lịch hẹn, lịch trống, lịch sự kiện); cần thấy
  nhiều ngày cùng lúc để so sánh; cần chuyển tháng nhanh để duyệt.
- **KHÔNG dùng khi:** chỉ cần 1 giá trị ngày trong form (dùng date picker); danh sách
  sự kiện theo ngày là chính, lịch chỉ là bộ lọc phụ (dùng chip ngày ngang 7 ngày +
  list, gọn hơn cả khối lịch); màn đã chật (VD form dài — lịch chiếm nửa màn đẩy
  form xuống dưới).
- **Sự kiện trên lịch:** chỉ hiện dấu hiệu có sự kiện, không hiện tên sự kiện trong ô
  ngày (ô 40×40 không đủ chỗ đọc tên). Tên sự kiện hiện ở list dưới lịch, theo ngày
  đang chọn.

### 3.1. CHUẨN THIẾT KẾ (áp cho cả 3 style)
| Mục | Số đo / hành vi |
|---|---|
| Khối lịch | Nền `surface`, bo góc = radius `card`, viền `border` 1px (kiểu `card` trong lock `border.components`); padding 16; không bóng nặng (bóng `shadow-light` của style, mono thì không bóng) |
| Lưới tháng | 7 cột, ô 40×40, khoảng cách ≥ 4; hàng thứ cao 32, chữ `muted` 12–13 |
| Header | Tháng + năm lệch trái, chữ `text` 18 đậm; nút tháng trước/sau 44×44 gom phải; nút "Hôm nay" (ghost, chữ `primary`) nhảy về tháng hiện tại |
| Ngày đã chọn | Nền `primary` + chữ trắng; ngày hôm nay viền `primary` 1px; ngày ngoài tháng hiện mờ 30% (vẫn thấy để đủ lưới, không bấm được hoặc bấm thì nhảy tháng) |
| Ngày có sự kiện | 1 chấm tròn 4–6 dưới số ngày, màu `primary` (1 màu duy nhất); nhiều sự kiện vẫn chỉ 1 chấm — không xếp 3 chấm 3 màu |
| Ngày bận / trống | Chỉ 1 tín hiệu phụ: ngày trống = số ngày `text` thường; ngày bận/kín = số ngày `muted` + gạch mờ — không tô nền đỏ/xanh cả ô (truyền thông tin không chỉ bằng màu: kèm chữ "Hết chỗ" ở list dưới) |
| Chuyển tháng | Vuốt ngang ≤ 200ms; Reduce Motion thì đổi ngay |
| Chọn ngày | Chạm 1 ngày → list dưới lịch đổi theo ngày đó; ngày đã chọn giữ `primary` tới khi chọn ngày khác |
| Trạng thái | Đang tải lịch: skeleton lưới (theo `references/skeleton.md`, tối đa 3s); tháng không có sự kiện: list dưới hiện empty state "Không có lịch hẹn", không để list trắng |

### 3.2. STYLE SẴN — chọn 1 trong 3 (lock `components.calendar`)

| # | Tên style | Khác nhau ở đâu | Khi nào dùng |
|---|---|---|---|
| 1 | **"Lịch tháng 1 cột"** (mặc định) | 1 tháng, lưới đầy đủ, list sự kiện của ngày đã chọn nằm dưới | Mặc định: màn lịch hẹn, lịch học, lịch đặt sân trên mobile |
| 2 | **"Lịch nhiều tháng"** | 2–3 tháng xếp dọc (mobile) hoặc cạnh nhau (web), cuộn dọc để duyệt xa | Đặt phòng/khách sạn, xem lịch trống dài hạn, chọn khoảng ngày xa |
| 3 | **"Lịch + sự kiện chấm"** | Lưới tháng gọn + chấm sự kiện có phân loại bằng *hình dạng* (tròn = hẹn, vuông = nhắc, tam giác = deadline) — không dùng màu khác nhau để phân loại | Màn lịch làm việc nhiều loại sự kiện; cần phân biệt loại mà không vi phạm "1 accent duy nhất" |

- **Quy tắc quyết định khi chưa lock:** mobile, 1 màn lịch thường → Lịch tháng 1 cột;
  cần duyệt ≥ 2 tháng (đặt phòng, kế hoạch dài) → Lịch nhiều tháng; lịch làm việc
  nhiều loại sự kiện → Lịch + sự kiện chấm.
- **Khác biệt cốt lõi:** 1 cột gọn và tập trung vào *ngày đang chọn*; nhiều tháng phục vụ
  *duyệt xa*; sự kiện chấm phục vụ *quét nhanh loại sự kiện*. Không dùng nhiều tháng
  trên mobile dọc hẹp — 2 tháng cạnh nhau trên 375px thì ô ngày nhỏ dưới 40, vi phạm touch.

### 3.3. Mobile vs web khác nhau ở đâu
- **Mobile:** 1 tháng/màn, full-width, list sự kiện dưới lịch; cuộn dọc trang: lịch
  dính trên (sticky header tháng) khi cuộn list. Không hiện 2 tháng cạnh nhau.
- **Web:** 2–3 tháng cạnh nhau khi màn ≥ 1024; list sự kiện có thể đặt cạnh lịch
  (2 cột: lịch trái, list phải) thay vì dưới lịch; hover vào ngày hiện tooltip tên
  sự kiện (mobile không có hover → chạm mới xem).
- **Tablet:** 1 tháng + list dưới khi dọc; 2 tháng cạnh nhau khi ngang ≥ 768.

### 3.4. CHỐNG AI HÓA (S1–S10) — riêng cho calendar
- **S4 — 1 điểm nhấn duy nhất:** chỉ ngày đã chọn tô `primary`; chấm sự kiện chỉ 1 màu
  `primary` (hoặc phân loại bằng hình dạng, §3.2 style 3) — cấm tô mỗi loại sự kiện
  1 màu (đỏ/vàng/xanh lá) như lịch template AI.
- **S5 — cấm gradient tím→xanh:** khối lịch nền `surface` phẳng; cấm gradient trên
  header tháng, cấm glassmorphism trên khối lịch nổi.
- **S6 — cấm dấu hiệu AI:** không làm lưới 7×6 ô vuông đều nhau + bo tròn giống hệt
  + bóng đều như calendar template; tháng/năm lệch trái, nút gom phải, list sự kiện
  dưới có 1 dòng tiêu đề ngày đang chọn ("Thứ Hai, 01/12/2026") làm điểm neo.
- **S7 — nội dung thật:** sự kiện lấy từ dữ liệu thật; tháng không có sự kiện thì
  hiện empty state thật, không bịa sự kiện mẫu "Họp team 9:00" để lấp chỗ trống.
- **Khoảng trắng lớn:** padding khối lịch 16, khoảng cách lịch–list 24, list sự kiện
  mỗi dòng cao 56–64 có đủ chỗ thở; không nhồi tên sự kiện vào ô ngày.
