# Hướng dẫn sử dụng UniSkin — Dài hạn

Bản tiếng Anh: [USER-GUIDE-EN.md](USER-GUIDE-EN.md)

UniSkin là bộ hướng dẫn giúp trợ lý AI (gọi là agent) thiết kế màn hình
điện thoại đẹp theo chuẩn chung. Bạn không cần biết code. Bạn chỉ cần
nói cho agent biết bạn muốn gì, agent sẽ làm theo luật của UniSkin.

Thuật ngữ dùng trong tài liệu này:

- **Agent**: trợ lý AI bạn đang trò chuyện (Muse, Claude Code, Codex...).
- **Style**: phong cách thiết kế (ví dụ: sạch sẽ, vui tươi, cao cấp).
- **Palette**: bộ màu đi kèm style.
- **Lock**: bản chốt. Khi bạn chốt 1 style + 1 palette, UniSkin ghi lại
  để mọi màn hình sau này dùng đúng bộ đó, không mỗi màn một kiểu.
- **Token**: bảng màu, cỡ chữ, khoảng cách đã chốt. Agent chỉ được lấy
  màu và số đo từ đây, không tự bịa.
- **Màn**: một màn hình trong app, ví dụ màn đăng nhập, màn trang chủ.

## 1. Hành trình 5 phút đầu

Bước 1: Mở Setup Wizard (trang chọn nhanh của UniSkin).
Bước 2: Bấm chọn 1 style bạn thích nhất (có 8 style).
Bước 3: Bấm chọn 1 palette (bộ màu, có 10 bộ).
Bước 4: Bấm nút Copy để sao chép câu lệnh.
Bước 5: Dán câu lệnh đó vào khung chat với agent rồi gửi.
Bước 6: Nói với agent màn đầu tiên bạn muốn, ví dụ: "UniSkin login".
Bước 7: Xem màn agent làm ra. Ưng thì dùng tiếp, chưa ưng thì nói rõ
chỗ chưa ưng để agent sửa.

Chỉ vậy là xong phần bắt đầu. Từ giờ mọi màn sau đều theo đúng style
và palette bạn đã chốt.

## 2. Dùng hàng ngày

### Làm thêm màn mới

Gõ lệnh theo mẫu, thay tên màn bằng màn bạn cần:

- `UniSkin login` — màn đăng nhập.
- `UniSkin register` — màn đăng ký.
- `UniSkin dashboard` — màn trang chủ / tổng quan.
- `UniSkin chat` — màn trò chuyện.
- `UniSkin settings` — màn cài đặt.
- `UniSkin checkout` — màn thanh toán.
- `UniSkin search` — màn tìm kiếm.
- `UniSkin paywall` — màn mua gói trả phí.

Bạn cũng có thể nói bằng lời thường, ví dụ: "UniSkin làm màn giỏ hàng
cho shop nhỏ". Agent tự hiểu và làm theo style đã chốt.

### Đổi style cho toàn app

Gõ: `UniSkin change style <tên style mới>`.

Ví dụ: `UniSkin change style warm`. Agent sẽ hỏi lại để bạn xác nhận,
vì đổi style là đổi toàn bộ app, không phải một màn. Xác nhận xong,
mọi màn đều đổi theo.

### Đổi font

Gõ: `UniSkin change font`. Agent sẽ cho bạn xem thử vài cặp font rồi
bạn chọn 1 cặp. Đổi font cũng là đổi toàn app, giống đổi style.

### Tự chọn màu

Gõ: `UniSkin custom` kèm 6 màu bạn muốn đổi: chữ, nền, viền, nút,
màu chính, màu phụ. Màu nào bạn không ghi thì giữ nguyên theo palette
đang dùng. Ví dụ: `UniSkin custom primary=xanh đậm button=xanh đậm`.

Muốn quay lại palette gốc, gõ: `UniSkin custom reset`.

### Bật / tắt nền màu

Mặc định nền là trắng. Muốn có nền màu theo palette, nói với agent:
"bật nền màu". Muốn về nền trắng, nói: "tắt nền màu".

## 3. Khi gặp vấn đề

Có 3 lệnh kiểm tra và sửa. Bạn không cần hiểu chúng làm gì bên trong,
chỉ cần biết khi nào dùng và kết quả ra sao.

### UniSkin check — kiểm tra toàn bộ

- Khi nào dùng: sau khi cài đặt lần đầu, và bất cứ lúc nào bạn thấy
  màn hình làm ra trông sai sai.
- Gõ: `UniSkin check`.
- Kết quả tốt: báo 73 kiểm tra đều đạt (73 passed, 0 failed).
- Kết quả xấu: báo có mục fail. Đọc dòng fail đó, sửa theo hướng dẫn
  rồi chạy lại. Chưa đạt thì đừng làm màn mới.

### UniSkin doctor — chẩn đoán màn hình bị lệch

- Khi nào dùng: một màn nào đó có màu, cỡ chữ hay khoảng cách trông
  khác với các màn còn lại.
- Gõ: `UniSkin doctor <đường dẫn tới file màn đó>`.
- Kết quả: liệt kê các chỗ lệch khỏi token đã chốt (ví dụ: màu này
  không có trong bảng màu, cỡ chữ này không có trong thang chữ).

### UniSkin fix — sửa tự động các lỗi an toàn

- Khi nào dùng: sau khi doctor tìm ra lỗi.
- Gõ: `UniSkin fix <đường dẫn tới file màn đó>`.
- Kết quả: tự sửa các lỗi đơn giản (màu sai thì đổi về màu đúng trong
  token, số đo lẻ thì làm tròn về số chuẩn gần nhất). Lỗi nào cần bạn
  quyết thì agent để lại và hỏi bạn, không tự sửa bừa.

## 4. Cập nhật skill lên bản mới mà không mất lock của mình

Lock của bạn sống ở thư mục gốc của dự án (file `uniskin.config.json`
nằm trong thư mục dự án của bạn), không nằm trong thư mục skill. Vì
vậy cập nhật skill không làm mất lock.

Bước 1: Tải bản mới của skill về (clone lại repo hoặc tải file mới).
Bước 2: Copy đè thư mục skill mới vào chỗ cũ.
Bước 3: Không động vào file `uniskin.config.json` trong thư mục dự án.
Bước 4: Chạy `UniSkin check` để chắc chắn mọi thứ vẫn đạt.
Bước 5: Nếu check báo fail sau khi cập nhật, đọc dòng fail và sửa
theo hướng dẫn, hoặc hỏi agent.

Lưu ý: nếu bạn tự sửa tay trong thư mục skill (thêm style, sửa luật),
hãy ghi lại chỗ đã sửa trước khi cập nhật, vì cập nhật sẽ đè mất
phần sửa tay đó.

## 5. Gọi agent làm màn mới — Sách mẫu câu lệnh

Mỗi màn có 2 cách gọi. Cách ngắn dùng khi bạn chỉ cần màn chuẩn.
Cách nói tự nhiên dùng khi bạn muốn thêm chi tiết của riêng mình.

| Màn cần làm | Cách ngắn | Cách nói tự nhiên |
|---|---|---|
| Sửa hồ sơ | `UniSkin edit-profile` | "Làm cho tôi màn sửa hồ sơ có ảnh đại diện, tên, số điện thoại, email" |
| Cài đặt | `UniSkin settings` | "Làm màn cài đặt có nhóm Tài khoản, Thông báo, Giao diện, Hỗ trợ" |
| Đổi mật khẩu | `UniSkin change-password` | "Làm màn đổi mật khẩu có mật khẩu cũ, mật khẩu mới, nhập lại mật khẩu mới" |
| Thông báo | `UniSkin notifications` | "Làm màn thông báo có danh sách tin, tin chưa đọc thì in đậm, vuốt để xoá" |
| Giỏ hàng | `UniSkin cart` | "Làm màn giỏ hàng có ảnh món, số lượng tăng giảm, tổng tiền, nút đặt hàng" |
| Chi tiết sản phẩm | `UniSkin detail` | "Làm màn chi tiết sản phẩm có ảnh lớn, giá, mô tả ngắn, nút thêm vào giỏ" |
| Lịch sử đơn hàng | `UniSkin orders` | "Làm màn lịch sử đơn hàng có mã đơn, ngày mua, trạng thái, nút mua lại" |
| Ví / Tài khoản | `UniSkin wallet` | "Làm màn ví có số dư, nút nạp tiền, lịch sử giao dịch" |
| Hỗ trợ / Trợ giúp | `UniSkin support` | "Làm màn hỗ trợ có ô tìm kiếm, câu hỏi thường gặp, nút chat với hỗ trợ" |

Mẹo: câu nói tự nhiên càng liệt kê rõ thứ trên màn, agent làm càng
đúng ý bạn. Không cần câu chữ hay, chỉ cần đủ ý.

## 6. Màn chưa có trong skill thì gọi sao

Không phải màn nào cũng có sẵn trong skill, và bạn không cần chờ
UniSkin thêm mới. Chỉ cần nói theo mẫu sau:

1. Nói tên màn bạn muốn, ví dụ: "màn đặt lịch hẹn".
2. Liệt kê 3–5 thứ phải có trên màn đó, ví dụ: chọn ngày, chọn giờ,
   chọn nhân viên, ghi chú, nút xác nhận.
3. Nói thêm 1 câu về cảm giác bạn muốn, ví dụ: "nhìn nhẹ nhàng,
   dễ bấm".

Agent tự map yêu cầu của bạn theo luật Global: bố cục mobile-first,
1 điểm nhấn duy nhất, touch đủ lớn, màu lấy từ token đã chốt. Bạn
không cần biết luật, chỉ cần nói rõ màn đó có gì.

## 7. Sửa màn đã có

Sửa bằng lời nói, không cần biết code. Nói đúng 1 ý mỗi lần để agent
sửa chính xác:

1. Đổi vị trí nút: "Chuyển nút Lưu xuống đáy màn hình, làm nút to
   full chiều ngang".
2. Thu nhỏ tiêu đề: "Tiêu đề đang to quá, thu nhỏ lại một nửa".
3. Thêm 1 trường: "Thêm trường Số điện thoại vào dưới trường Tên".
4. Bớt 1 trường: "Bỏ trường Ngày sinh đi, không cần nữa".
5. Đổi màu 1 chỗ: "Đổi màu nút Đặt hàng sang màu chính của app".
6. Thêm màn hình trống khi chưa có dữ liệu: "Khi giỏ hàng trống thì
   hiện hình minh hoạ với dòng chữ 'Giỏ hàng đang trống' và nút
   'Mua sắm ngay'".

Sửa xong nhớ xem lại màn đó rồi mới sửa tiếp chỗ khác. Sửa nhiều chỗ
cùng lúc dễ làm agent hiểu sai.

## 8. Câu hỏi thường gặp

**1. Tôi không biết code thì dùng được không?**

Được. Bạn chỉ cần bấm chọn trên wizard rồi dán câu lệnh cho agent.
Mọi việc còn lại agent làm. Bạn chỉ cần xem và nói ưng hay chưa ưng.

**2. Tôi đổi ý giữa chừng thì sao?**

Đổi được bất cứ lúc nào. Đổi style bằng `UniSkin change style`,
đổi font bằng `UniSkin change font`, đổi màu bằng `UniSkin custom`.
Agent sẽ hỏi xác nhận trước khi đổi toàn app.

**3. Làm sai thì sửa thế nào?**

Nói rõ chỗ sai cho agent, ví dụ: "nút này to quá" hay "màu này tối
quá". Agent sửa theo ý bạn. Nếu màn lệch khỏi token đã chốt, dùng
`UniSkin doctor` rồi `UniSkin fix`.

**4. Tôi có phải trả phí không?**

UniSkin là mã nguồn mở, dùng miễn phí. Bạn chỉ trả phí cho nền tảng
AI mà bạn đang dùng (nếu nền tảng đó thu phí), UniSkin không thu thêm.

**5. Dùng được trên iPhone và Android cùng lúc không?**

Được. UniSkin thiết kế 1 bộ dùng chung cho cả hai. Agent tự sinh
token cho từng nền tảng từ cùng 1 bảng chốt.

**6. Tôi muốn màn hình khác với mẫu có sẵn thì sao?**

Nói yêu cầu bằng lời thường, ví dụ: "làm màn đặt lịch hẹn cho tiệm
nail". Agent áp luật UniSkin vào yêu cầu của bạn, không bắt bạn phải
dùng đúng mẫu có sẵn.

**7. Tại sao agent hỏi tôi xác nhận khi đổi style?**

Vì đổi style là đổi toàn bộ app. Hỏi xác nhận để bạn không vô tình
đổi hết mọi màn chỉ vì một câu nói đùa.

**8. Check báo fail thì có nghiêm trọng không?**

Không. Fail nghĩa là có luật chưa đúng, ví dụ màu chữ khó đọc trên
nền. Sửa theo dòng fail rồi chạy lại cho đến khi đạt. Đừng làm màn
mới khi check chưa đạt.

**9. Tôi có thể dùng UniSkin cho website không?**

Được, nhưng ưu tiên hiện tại là mobile và tablet. Lệnh `UniSkin web`
chuyển sang chế độ website, dùng chung token với mobile.

**10. Tôi muốn góp ý hoặc báo lỗi cho UniSkin thì làm sao?**

Mở một issue trên repo GitHub của UniSkin, mô tả ngắn gọn: bạn đang
làm gì, mong đợi điều gì, thực tế ra sao. Kèm ảnh màn hình nếu có.
