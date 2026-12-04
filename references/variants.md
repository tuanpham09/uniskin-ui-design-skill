# Thư viện biến thể màn — chọn sẵn, không cần thiết kế lại (user chốt 01/12/2026 ~00:53)

Mỗi màn có **ít nhất 3 biến thể** (cùng nội dung, khác bố cục). User chỉ việc
chọn sẵn biến thể mình thích — không cần thiết kế từng cái một nữa. Tổng cộng
**62 biến thể cho 18 màn** (login 11, 17 màn × 3). Login 7–11 từ 5 ảnh mẫu
Tuấn gửi 01/12/2026 ~01:03 — phân tích đo thật xem
`references/reference-analysis-login.md`.

## Cách chọn — OPT-IN TỪNG MÀN (user chốt 01/12/2026 ~00:52)

**KHÔNG phải màn nào cũng bắt chọn biến thể.** User chỉ tick chọn biến
thể cho màn mình muốn (ví dụ chỉ login variant 3); các màn khác
(dashboard, chat...) không chọn thì agent tự dùng biến thể mặc định
(variant 1) hoặc tự chọn bố cục hợp lý theo template — không hỏi lại
từng màn.

- **Lock:** `uniskin.config.json` chỉ ghi `variants` cho màn nào user đã
  chọn rõ, VD `"variants": {"login": 3}`. Màn nào thiếu key = mặc định
  variant 1. Tạo bằng `python3 scripts/setup.py --variant login=3
  --root <project>` (cờ `--variant` lặp lại được; Windows dùng `python`
  thay `python3`).
- **Gọi màn không kèm variant:** `UniSkin login` → dùng biến thể đã lock
  cho login (nếu lock không ghi login thì dùng variant 1).
- **Gọi màn kèm variant:** `UniSkin login variant 3` (hoặc `UniSkin login 3`)
  → dựng đúng biến thể 3 cho lần này, **chỉ đổi variant cho login**,
  không chạm các màn khác; rồi **hỏi user có lock luôn biến thể đó
  không** (ghi `variants.login = 3` vào lock) — không tự lock.
- **Bỏ chọn:** `UniSkin variant clear login` → xoá key `login` khỏi
  `variants` trong lock, login về lại variant 1 mặc định.
  `UniSkin variant clear all` → xoá toàn bộ block `variants`.
- **Setup Wizard:** mỗi màn có ô tick riêng (chỉ tick màn nào muốn chọn
  biến thể); màn không tick thì câu lệnh không ghi gì về biến thể của
  màn đó. Khi tick 1 màn thì hiện ô chọn số biến thể của màn đó. Câu
  lệnh copy thêm `<màn>-variant=<số>` (VD `login-variant=3`) — chỉ ghi
  màn đã tick (bỏ tham số khi là mặc định 1). Xem `references/setup-wizard.md`.
- Biến thể chỉ đổi **bố cục** — style, palette, font, bóng, viền, mascot
  vẫn theo lock. Biến thể Mascot chỉ dùng được khi `mascot.enabled = true`
  (check C14 bắt lỗi nếu lock chọn biến thể Mascot mà mascot đang TẮT).

## Bảng biến thể (số → tên bố cục) — nguồn chuẩn duy nhất

| Màn | Số | Tên biến thể | Bố cục + khi dùng |
|---|---|---|---|
| login | 1 | Form giữa màn (mặc định) | Logo + tiêu đề "Chào mừng trở lại" trên cùng, form email/mật khẩu ở giữa, nút Đăng nhập full-width ở dưới, divider "hoặc tiếp tục với" + nút Google/Apple, dòng cuối "Chưa có tài khoản? Đăng ký". Dùng cho mọi app — bố cục quen thuộc nhất, ít rủi ro nhất. |
| login | 2 | Logo lớn + form dưới | Logo/hero lớn chiếm nửa trên, tiêu đề + form email/mật khẩu + nút Đăng nhập ở nửa dưới. Dùng khi app có thương hiệu mạnh, muốn logo gây ấn tượng ngay. |
| login | 3 | Chia đôi hình + form | Nửa trên là panel hình (ô logo mờ viền trắng, vòng tròn trang trí mờ, tiêu đề căn giữa), form nằm trong thẻ trắng gối lên mép panel. Dùng khi muốn màn đăng nhập trông "thiết kế" hơn mà vẫn gọn. |
| login | 4 | SĐT / OTP | Nhập số điện thoại → gửi mã OTP 6 ô → xác nhận; không có mật khẩu. Dùng cho app đại chúng, user không muốn nhớ mật khẩu (VD app giao hàng, ngân hàng số). |
| login | 5 | Social login nổi bật | Nút Google/Apple đặt lên trước, to và rõ, form email/mật khẩu thu gọn phía dưới. Dùng khi phần lớn user đăng nhập bằng tài khoản Google/Apple. |
| login | 6 | Mascot (chỉ khi mascot bật) | Như biến thể 1, thêm mascot mờ ở vị trí đã chọn (lớp dưới cùng, chữ/form đè lên trên, không che nút Đăng nhập hay ô nhập). Dùng cho app trẻ em, học tập, giải trí — khi đã bật mascot. |
| login | 7 | Illustration Split (mẫu ASANA teal) | Panel minh họa chiếm ~55% trên (nền teal + tiêu đề trên panel), card form trắng bo 24 gối lên mép panel ~24; form email/mật khẩu + Remember Me / Forgot Password + nút chính full-width + divider "Or Continue With" + 2 nút social Apple/Google ngang. Điểm nhấn: illustration nửa trên. **ẢNH LÀ ẢNH — panel minh họa là ASSET ẢNH THẬT** (ảnh illustration dashboard/task do user cung cấp hoặc từ nguồn có bản quyền dùng được) — **CẤM vẽ lại bằng CSS/SVG/shapes** (không vẽ bánh răng, biểu đồ, người bằng div/SVG); không có ảnh thật thì để placeholder rõ ràng + ghi chú cần ảnh, không vẽ giả. **Lưu ý contrast:** teal sáng của mẫu làm nền nút chỉ 2.61:1 (FAIL) — UniSkin đậm nút lên tông teal đậm (5.36:1 PASS, mã màu xem phân tích), teal sáng chỉ làm nền/mảng màu. Dùng cho app công việc/quản lý (task, project) — khi có illustration riêng của app, không dùng illustration AI generic. Chi tiết: `references/reference-analysis-login.md` §1. |
| login | 8 | Wave (mẫu coral wave) | Nền sóng màu chiếm ~45% trên (đường cong bán kính lớn ~120pt), form trắng bo theo đường sóng gối lên nền; input **chỉ gạch dưới 1px** (không viền hộp), label luôn hiện trên input; nút chính bo 8 vuông nhẹ. Điểm nhấn: mảng sóng màu. **ẢNH LÀ ẢNH — mảng sóng là ẢNH NỀN/PATTERN SÓNG THẬT** (ảnh nền sóng do user cung cấp hoặc từ nguồn có bản quyền dùng được) — **CẤM vẽ sóng giả bằng CSS/SVG**; không có ảnh thật thì dùng mảng màu trơn + bo cong theo token, không vẽ sóng giả. **Lưu ý contrast:** nút san hô sáng của mẫu chỉ 2.38:1 (FAIL) — đậm nút lên tông đỏ san hô đậm (4.83:1 PASS, mã màu xem phân tích); san hô sáng giữ làm nền sóng. Focus phải có indicator 2px rõ (gạch dưới 1px lúc bình thường là được). Dùng cho app trẻ trung, làm đẹp, lifestyle — khi muốn màn đăng nhập mềm mại, khác biệt. Chi tiết: `references/reference-analysis-login.md` §2. |
| login | 9 | Minimal Mono (mẫu đen trắng) | Nền xám nhạt phẳng toàn màn, không hero, không hình; mọi thứ xếp dọc căn giữa: tiêu đề 24 semibold + phụ đề xám → 2 nút social trắng bo tròn ngang nhau → divider "or" → form (label trên input, input trắng bo 12) → toggle điều khoản / Remember me → **nút chính đen duy nhất** full-width. Điểm nhấn: nút đen trên nền xám nhạt. Contrast trắng trên nút đen 20.87:1 PASS. **Lưu ý:** nút mẫu đo được chỉ ~42–48pt — UniSkin chuẩn hoá lên **56**. Dùng cho mọi app muốn tối giản tuyệt đối, sang, không màu mè. Chi tiết: `references/reference-analysis-login.md` §3. |
| login | 10 | Segmented Card (mẫu blue gradient) | Nền gradient xanh đậm toàn màn (navy trên → xanh sáng dưới, mã màu xem phân tích); **card trắng bo 32** gối lên chiếm ~70% chiều cao; **segmented Login/Register ở đầu card** (tab active xám nhạt); input có icon trái; nút chính xanh. Điểm nhấn: card trắng trên nền gradient đậm. **Gradient code được từ token/palette — CẤM thêm họa tiết vẽ** (bánh răng, vòng tròn trang trí, vân) bằng CSS/SVG; nền chỉ gradient trơn. Contrast trắng trên nút xanh 5.52:1 PASS — mẫu duy nhất đạt chuẩn ngay từ gốc. Dùng khi login + register cùng 1 màn, user chuyển tab thay vì chuyển màn. Chi tiết: `references/reference-analysis-login.md` §4. |
| login | 11 | Editorial Image (mẫu Legal AI) | **Ảnh thật toàn màn** chiếm ~60% trên (ảnh chân dung/tượng/kiến trúc — cấm ảnh minh họa AI generic), tiêu đề **serif 28 semibold** + mô tả xám + nút đen full-width bo 28 ở đáy. Điểm nhấn: ảnh thật + tiêu đề serif. **ẢNH LÀ ẢNH — ảnh là PHOTO THẬT** (tượng công lý do user cung cấp hoặc từ nguồn có bản quyền dùng được) — **CẤM vẽ lại bằng CSS/SVG**; không có ảnh thật phù hợp thì dùng mảng màu trơn + serif, không cố chèn ảnh AI. Contrast trắng trên nút đen 18.88:1 PASS. **Lưu ý:** tiêu đề 28 là ngoại lệ editorial (trần hero 24 không áp cho style này). Dùng cho app pháp lý, tin tức, cao cấp — khi hình ảnh là điểm bán chính. Chi tiết: `references/reference-analysis-login.md` §5. |
| register | 1 | Form giữa màn (mặc định) | Tiêu đề "Tạo tài khoản" + form Tên / Email / Mật khẩu / Nhập lại mật khẩu + checkbox điều khoản + nút Đăng ký full-width + divider social. Dùng cho mọi app — đăng ký 1 màn duy nhất. |
| register | 2 | Từng bước (stepper) | Chia 3 bước: 1 Tài khoản (email + mật khẩu) → 2 Hồ sơ (tên + avatar) → 3 Xác nhận; thanh tiến độ + nút "Tiếp tục" từng bước, quay lại được bước trước. Dùng khi form đăng ký dài, muốn user không nản ngay từ đầu. |
| register | 3 | Social nổi bật | Nút Google/Apple lên trước, to và rõ; form đăng ký thu gọn phía dưới (chỉ email + mật khẩu). Dùng khi muốn user đăng ký nhanh nhất có thể bằng tài khoản sẵn có. |
| forgot-password | 1 | Gửi link qua email (mặc định) | Nút Back + tiêu đề "Quên mật khẩu?" + 1 ô email + nút "Gửi link đặt lại" + trạng thái success (icon Check + nút "Gửi lại" sau 60s). Dùng cho mọi app — cách chuẩn nhất. |
| forgot-password | 2 | Mã OTP qua SMS | Nhập số điện thoại → gửi mã OTP 6 ô → nhập mã → đặt mật khẩu mới ngay trong màn. Dùng cho app đã có SĐT user, muốn khôi phục nhanh không cần mở email. |
| forgot-password | 3 | Xác minh 2 lớp | Nhập email → nhận mã OTP qua email → nhập mã → đặt mật khẩu mới. Dùng cho app cần bảo mật cao (tài chính, sức khoẻ) — chậm hơn nhưng an toàn hơn. |
| detail | 1 | Ảnh lớn + nội dung dưới (mặc định) | Top bar (Back + Share/Yêu thích) + ảnh lớn 4:3 + tiêu đề + hàng giá/số liệu + mô tả chi tiết + nút chính full-width ở dưới. Dùng cho mọi mục — bố cục chuẩn của trang chi tiết. |
| detail | 2 | Hai cột (tablet/desktop) | Ảnh ở cột trái, tiêu đề + giá + mô tả + nút chính ở cột phải; mobile tự gộp thành biến thể 1. Dùng khi màn rộng (tablet/web) — tận dụng chiều ngang. |
| detail | 3 | Gallery + card gối | Ảnh gallery cuộn ngang (nhiều ảnh), card nội dung trắng gối lên mép ảnh, tiêu đề + giá + nút chính trong card. Dùng cho sản phẩm/bài viết có nhiều ảnh, muốn cảm giác "tạp chí". |
| onboarding | 1 | Vuốt 3 trang (mặc định) | Tối đa 3 bước, mỗi bước 1 ý chính: hình minh hoạ + tiêu đề + 1 dòng mô tả; dots chỉ bước, nút "Tiếp tục" → bước cuối thành "Bắt đầu", nút "Bỏ qua" luôn bấm được. Dùng cho mọi app — cách onboarding quen thuộc nhất. |
| onboarding | 2 | Một trang cuộn | Tất cả lợi ích (3 ý) xếp dọc trong 1 màn cuộn + nút "Bắt đầu" ghim đáy, không cần vuốt qua từng bước. Dùng khi onboarding ngắn, muốn user thấy hết ngay không phải vuốt. |
| onboarding | 3 | Ảnh toàn màn + CTA | Ảnh full-bleed chiếm toàn màn, tiêu đề + mô tả đè lên ảnh (có lớp nền mờ đủ contrast), 1 nút CTA lớn ở đáy. Dùng cho app du lịch, ảnh đẹp, fitness — khi hình ảnh là điểm bán chính. |
| dashboard | 1 | Thống kê (mặc định) | Header chào + avatar + chuông, card tổng quan với số chính to, 3–4 nút hành động nhanh, list gần đây tối đa 5 dòng, bottom tab. Dùng cho mọi app — xem nhanh trong 5 giây. |
| dashboard | 2 | Danh sách | Header gọn, danh sách mục (giao dịch / công việc / bài viết) làm nội dung chính, card tổng quan thu nhỏ lên trên. Dùng khi nội dung chính của app là danh sách (VD app ghi chú, đơn hàng). |
| dashboard | 3 | Mascot (chỉ khi mascot bật) | Như biến thể 1, thêm mascot mờ phía sau khu vực chào/stat, chữ số liệu đè lên trên, vẫn đọc rõ. Dùng cho app trẻ em, học tập — khi đã bật mascot. |
| chat | 1 | Bong bóng (mặc định) | Header avatar + tên + trạng thái online, list tin nhắn dạng bong bóng (mình: primary, đối phương: surface), input + nút gửi ở dưới. Dùng cho mọi cuộc trò chuyện 1-1. |
| chat | 2 | Danh sách cuộc trò chuyện | List các cuộc trò chuyện (avatar + tên + tin nhắn cuối + giờ + badge chưa đọc), bấm 1 dòng mới vào màn bong bóng. Dùng làm màn danh sách chat chính của app. |
| chat | 3 | Chia đôi (tablet/desktop) | Danh sách cuộc trò chuyện ở cột trái + bong bóng chat ở cột phải cùng 1 màn; mobile tự gộp thành biến thể 1 + 2. Dùng khi màn rộng — xem list và chat cùng lúc. |
| form | 1 | Một cột (mặc định) | Mọi field xếp dọc 1 cột, label luôn hiện, lỗi báo ngay dưới field, nút Submit full-width ở dưới. Dùng cho mọi form mobile — bố cục an toàn nhất. |
| form | 2 | Hai cột (tablet/desktop) | Field chia 2 cột khi màn rộng (VD Họ + Tên cùng hàng); mobile tự gộp thành 1 cột. Dùng cho form dài trên tablet/web — ngắn hơn, đỡ cuộn. |
| form | 3 | Từng bước (wizard) | Form dài chia thành từng bước có stepper + nút "Tiếp tục"/"Quay lại", mỗi bước tối đa 3–4 field, bước cuối có nút Submit. Dùng cho form đăng ký dịch vụ, khảo sát dài. |
| search | 1 | Tìm + gợi ý (mặc định) | Ô search trên cùng + gợi ý/lịch sử tối đa 5 dòng + kết quả list dọc + empty state "Không tìm thấy". Dùng cho mọi app — tìm kiếm chuẩn. |
| search | 2 | Tìm + bộ lọc chip | Thêm hàng chip bộ lọc (loại, giá, danh mục...) ngay dưới ô search; kết quả lọc theo chip đang chọn. Dùng cho app mua sắm, danh bạ, thư viện — khi kết quả cần lọc nhanh. |
| search | 3 | Tìm bằng giọng nói / ảnh | Ô search có thêm nút mic (tìm bằng giọng nói) + nút camera (tìm bằng ảnh); kết quả như biến thể 1. Dùng cho app mua sắm, dịch thuật, nhận diện — khi gõ chữ không tiện. |
| paywall | 1 | So sánh 2 gói (mặc định) | Nút X luôn bấm được + tiêu đề lợi ích + benefit checklist 3–4 dòng + tối đa 2 gói (tháng/năm, gói khuyên dùng preselect) + trial timeline + nút "Bắt đầu dùng thử miễn phí" + giá gia hạn ngay dưới nút. Dùng cho mọi app trả phí — bố cục chuẩn. |
| paywall | 2 | Một gói nổi bật | Chỉ 1 gói duy nhất, trình bày lớn như hero (giá to + lợi ích + trial timeline), không cần so sánh. Dùng khi app chỉ có 1 gói Pro duy nhất. |
| paywall | 3 | Dùng thử miễn phí nổi bật | Trial timeline làm điểm nhấn chính (Day 0 bắt đầu → ngày nhắc → ngày trừ tiền, ghi rõ ngày tháng), gói + giá xếp sau. Dùng khi muốn user yên tâm thử trước, sợ bị trừ tiền oan. |
| permission | 1 | Xin 1 quyền (mặc định) | Hình minh hoạ 1 ý + tiêu đề lợi ích + mô tả 1 dòng + nút chính "Cho phép" + nút phụ "Để sau" luôn có. Dùng cho mọi quyền — xin đúng lúc user sắp dùng tính năng. |
| permission | 2 | Xin nhiều quyền gộp | Checklist các quyền cần xin (thông báo, vị trí, camera...), mỗi dòng icon + lợi ích + switch/bật riêng, nút "Bật tất cả" + "Để sau". Dùng khi onboarding cần xin 2–3 quyền cùng lúc, cho user tự chọn từng cái. |
| permission | 3 | Xin trong ngữ cảnh (inline) | Không có màn riêng — lời xin quyền nằm ngay trong màn tính năng (VD banner nhỏ trên màn chụp ảnh: "Cho phép dùng camera để chụp?"). Dùng khi muốn xin quyền nhẹ nhàng, không chặn luồng dùng app. |
| bottom-sheet | 1 | Nửa màn (mặc định) | Tay cầm ở giữa trên + tiêu đề + nút đóng X + nội dung tối đa 5 lựa chọn + nút chính full-width (nếu có) + bấm ra ngoài/vuốt xuống để đóng. Dùng cho mọi lựa chọn nhanh — bố cục chuẩn. |
| bottom-sheet | 2 | Toàn màn | Sheet chiếm gần toàn màn (khi nội dung dài), có nút thu lại, cuộn được bên trong. Dùng cho form dài, danh sách dài mở từ sheet. |
| bottom-sheet | 3 | Mini (1–2 hành động) | Sheet nhỏ chỉ có 1–2 hành động (VD "Xoá / Huỷ"), không tiêu đề dài, không list. Dùng cho xác nhận nhanh, menu tác vụ của 1 mục. |
| checkout | 1 | Một trang (mặc định) | Tóm tắt đơn (≤ 3 dòng) + thông tin giao hàng/thanh toán + mã giảm giá + tổng tiền cuối + nút "Thanh toán <tổng tiền>". Dùng cho checkout ngắn — 1 màn xong. |
| checkout | 2 | Từng bước | Chia 3 bước: 1 Giỏ hàng → 2 Giao hàng → 3 Thanh toán; thanh tiến độ + nút "Tiếp tục" từng bước. Dùng cho checkout dài, nhiều thông tin — đỡ ngợp hơn 1 trang. |
| checkout | 3 | Thanh toán nhanh | Nút ví (Apple Pay / Google Pay / MoMo) đặt lên trước, to và rõ; form thẻ/giao hàng thu gọn phía dưới. Dùng khi phần lớn user thanh toán bằng ví — nhanh nhất. |
| settings | 1 | Nhóm cài đặt chuẩn (mặc định) | Header avatar + tên + email, các nhóm cài đặt (Tài khoản, Thông báo, Giao diện, Hỗ trợ), mỗi dòng icon + label + giá trị/switch/mũi tên, dòng nguy hiểm (Đăng xuất, Xoá tài khoản) cuối cùng. Dùng cho mọi app — bố cục chuẩn. |
| settings | 2 | List phẳng (không nhóm) | Mọi cài đặt xếp 1 list dọc dài, không chia nhóm, thứ tự theo tần suất dùng (dùng nhiều lên trước). Dùng cho app ít cài đặt (≤ 10 dòng) — gọn hơn chia nhóm. |
| settings | 3 | Có thanh tìm kiếm | Thêm ô tìm kiếm trên cùng (tìm nhanh 1 cài đặt), dưới là các nhóm như biến thể 1. Dùng cho app nhiều cài đặt (VD app hệ thống, app pro) — user không phải nhớ cài đặt nằm nhóm nào. |
| edit-profile | 1 | Form 1 cột (mặc định) | Header chỉ có Quay lại + tiêu đề + avatar tròn ở giữa + form Tên / SĐT / Email / Ngày sinh / Giới tính + CHỈ 1 nút Lưu full-width ở đáy. Dùng cho mọi app — bố cục chuẩn. |
| edit-profile | 2 | Avatar lớn + form | Avatar chiếm nửa trên (ảnh lớn + nút đổi ảnh rõ), form xếp dưới gọn lại. Dùng cho app mạng xã hội, hẹn hò — khi avatar là điểm nhấn. |
| edit-profile | 3 | Sửa từng dòng (inline) | Không có form dài — mỗi trường là 1 dòng (label + giá trị), bấm vào dòng nào thì sửa ngay dòng đó (inline edit), lưu tự động từng dòng. Dùng cho app muốn sửa nhanh 1 trường, không muốn mở cả form. |
| toast | 1 | Dính đáy (mặc định) | 1 lúc 1 toast, dính đáy, cách mép 16, hiện 3s tự mất, vuốt để đóng. Dùng cho mọi thông báo thường — vị trí chuẩn, ít che nội dung. |
| toast | 2 | Dính đỉnh | Toast hiện ở đỉnh màn, dưới status bar, hiện 3s tự mất. Dùng khi đáy màn đang có nút chính/tab bar — tránh che nút quan trọng. |
| toast | 3 | Snackbar có nút hành động | Toast dạng snackbar: chữ + 1 nút hành động (VD "Hoàn tác"), hiện 5s. Dùng khi hành động vừa làm cần cho user huỷ lại (VD đã xoá 1 mục). |
| skeleton | 1 | List (mặc định) | 3–5 dòng xám (avatar tròn + 2 dòng chữ), shimmer/pulse 1.2s, tối đa hiện 3s. Dùng khi đang tải danh sách. |
| skeleton | 2 | Card grid | Khối xám đúng tỉ lệ ảnh + 2 dòng chữ, xếp lưới 2 cột. Dùng khi đang tải lưới sản phẩm/bài viết. |
| skeleton | 3 | Detail | Ảnh lớn xám + tiêu đề + 3–4 dòng chữ xám. Dùng khi đang tải trang chi tiết 1 mục. |
| drawer | 1 | Trượt trái (mặc định) | Menu trượt từ cạnh trái, rộng tối đa 360dp và 80% màn, header avatar + tên + email, tối đa 7 mục/nhóm, mục active có primary + label đậm + nền pill nhạt. Dùng cho mọi app — drawer chuẩn. |
| drawer | 2 | Trượt phải | Như biến thể 1 nhưng trượt từ cạnh phải. Dùng cho app RTL (tiếng Ả Rập/Hebrew) hoặc khi nút menu đặt ở phải. |
| drawer | 3 | Mini chỉ icon (rail) | Drawer thu gọn chỉ còn cột icon (rộng 80), không có label; bấm icon thì mở rộng ra drawer đầy đủ. Dùng cho tablet — tiết kiệm chiều ngang. |

## Thêm biến thể mới

Khi wizard/skill thêm biến thể cho 1 màn: thêm 1 dòng vào bảng trên,
cập nhật `templates/<màn>.md` (mục "Biến thể"), cập nhật
`VARIANT_MAX` trong `scripts/check.py` và `scripts/setup.py`,
rồi chạy `UniSkin check`. Không thêm biến thể chỉ trong wizard mà
không ghi vào bảng này — agent không đọc được wizard.
