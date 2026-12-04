# Font theo ngôn ngữ — đề xuất + preview để user chọn

Gọi: `UniSkin fonts` hoặc `UniSkin font preview`. Mặc định vẫn là font hệ thống; chỉ đổi khi user yêu cầu hoặc app đa ngôn ngữ.

## Luật
- **Font phải có đủ dấu / ký tự của ngôn ngữ đó, kiểm thật không đoán:** tiếng Việt phải có đủ dấu (à á ả ã ạ, đ, ơ ư...); tiếng Trung phải đủ Hán tự thường dùng; font nào thiếu là loại ngay, dù đẹp.
- **Mỗi ngôn ngữ 1 cặp display + body, không dùng 1 font cho mọi ngôn ngữ:** cặp font được lock vào token theo ngôn ngữ, đổi ngôn ngữ thì đổi font theo, không ép font Latin lên chữ Hán.
- **Preview trước khi lock:** agent phải cho user xem cùng 1 câu mẫu bằng 2–3 font, ở 3 cỡ (title 28 / body 17 / caption 12), rồi user chọn. Không tự chốt font thay user.

## Đề xuất theo ngôn ngữ
### Tiếng Việt — cần dấu đẹp, không vỡ dấu
| Font | Tính cách | Dùng khi |
|---|---|---|
| Be Vietnam Pro | Hiện đại, dấu Việt chuẩn, do người Việt làm | Mặc định cho app Việt |
| Inter | Sạch, trung tính, dấu Việt tốt | App công việc / dữ liệu |
| Noto Sans (Vietnamese subset) | Hệ thống, an toàn | Khi cần tương thích rộng |
| Playfair Display (có dấu Việt) | Serif sang | Title editorial, không dùng cho body dài |
- Cấm: font không có subset Vietnamese (dấu sẽ bị fallback sang font khác, trông lệch).

### Tiếng Trung — cần Hán tự rõ, nét đều
| Font | Tính cách | Dùng khi |
|---|---|---|
| PingFang SC (iOS) / Noto Sans SC | Hệ thống, rõ, hiện đại | Mặc định mobile |
| Noto Serif SC | Serif, truyền thống | App học / văn hoá / editorial |
| ZCOOL / Ma Shan Zheng | Viết tay, vui | Chỉ cho title ngắn, không body |
- Lưu ý: chữ Hán không có italic thật — không dùng italic giả; nhấn bằng weight và màu, không nghiêng.

### Tiếng Anh — cần tính cách rõ
| Font | Tính cách | Dùng khi |
|---|---|---|
| Inter / SF Pro | Sạch, trung tính | Mặc định |
| Sora / Space Grotesk | Hiện đại, có cá tính | Startup / tech |
| Playfair Display / Fraunces | Serif sang | Editorial / cao cấp |
| Sora + Inter | Display + body | Cặp khuyên dùng khi muốn khác biệt nhẹ |

## Font theo loại app — đề xuất theo phong cách user đã chọn
Agent phải hỏi hoặc đọc từ style đã lock: app này cho ai, phong cách nào — rồi đề xuất font theo bảng dưới, không dùng 1 cặp font cho mọi app. Ngôn ngữ vẫn áp luật trên (font phải đủ dấu/ký tự).

| Loại app | Cảm giác cần có | Display | Body | Lưu ý |
|---|---|---|---|---|
| Trẻ em / kids | Cute, tròn, vui | Baloo 2 / Fredoka | Nunito / Quicksand | Chữ tròn, nét dày vừa; vẫn phải đọc rõ ở cỡ nhỏ, không dùng font quá nghịch cho body dài |
| Học hành / giáo dục | Gọn gàng, ngăn nắp, tin cậy | Sora / Be Vietnam Pro | Inter / Be Vietnam Pro | Body phải rất dễ đọc, line-height 1.5–1.6; số và chữ cái rõ ràng |
| Tài chính / ngân hàng | Chắc chắn, chính xác | Inter Tight / IBM Plex Sans | Inter / IBM Plex Sans | Số dùng font có tabular figures (số thẳng hàng), không dùng font trang trí cho số tiền |
| Sức khỏe / làm đẹp | Nhẹ, mềm, thư giãn | Fraunces / Quicksand | Nunito / Inter | Serif nhẹ cho title, body tròn mềm |
| Game / giải trí | Cá tính, đậm, vui | Fredoka / Bungee (chỉ title ngắn) | Nunito / Inter | Font cá tính CHỈ cho title, body luôn là font dễ đọc |
| Cao cấp / editorial | Sang, có gu | Playfair Display / Fraunces | Inter / Source Serif | Serif chỉ cho title, body sans để đọc lâu không mỏi |
| Công việc / dữ liệu dày | Hiệu quả, gọn | Inter Tight | Inter | Ưu tiên gọn và phân cấp rõ, không font trang trí |
| Mạng xã hội / cộng đồng | Thân thiện, trẻ | Sora / Nunito | Inter / Nunito | Title có cá tính nhẹ, body trung tính |
| Thương mại / shop | Mua nhanh, tin cậy | Poppins / Archivo | Inter / DM Sans | Giá và nút phải rõ, không font mảnh cho giá |
| Ăn uống / đồ ăn | Ngon, ấm, gần gũi | Fraunces / Baloo 2 | Nunito / Quicksand | Title có thể vui, body tròn mềm |
| Du lịch | Tự do, khám phá | Sora / Fraunces | Inter / Nunito | Title có cá tính, body dễ đọc ngoài trời |
| Âm nhạc / giải trí | Cá tính, nhịp | Space Grotesk / Bungee (title ngắn) | Inter / Nunito | Font cá tính chỉ title, body trung tính |
| Thể thao / fitness | Mạnh, năng động | Archivo Black / Inter Tight | Inter / Archivo | Chữ đậm, số to rõ |
| Tin tức / media | Nghiêm túc, đọc lâu | Playfair Display / Source Serif | Source Serif / Inter | Serif cho bài dài, sans cho UI |
| Y tế / chăm sóc | Sạch, an tâm | Inter / Sora | Inter / Noto Sans | Không font trang trí, độ tương phản cao |
| Bất động sản | Sang, chắc chắn | Fraunces / Playfair Display | Inter / DM Sans | Title serif sang, body sạch |
| Thời trang | Có gu, tối giản | Fraunces / Playfair Display | Inter / Jost | Tracking rộng cho title, body gọn |
| Xe / công nghệ | Hiện đại, chính xác | Space Grotesk / Sora | Inter / IBM Plex Sans | Số kỹ thuật dùng font mono/tabular |
| Thú cưng | Vui, ấm | Baloo 2 / Fredoka | Nunito / Quicksand | Tròn, vui như app trẻ em nhưng nhẹ hơn |
| Nhiếp ảnh / sáng tạo | Nghệ thuật, tối giản | Fraunces / Space Grotesk | Inter / DM Sans | Title có gu, body lùi xuống để ảnh nổi |
| Hẹn hò / cộng đồng | Ấm, thân thiện | Quicksand / Sora | Nunito / Inter | Mềm, không quá nghiêm túc |
| Năng suất / ghi chú | Gọn, tập trung | Inter Tight / Sora | Inter / IBM Plex Sans | Ưu tiên đọc nhanh, phân cấp rõ |

## Nhiều cặp font để chọn — mỗi loại app 3 cặp
Mỗi loại app có 3 cặp display + body để user chọn, không chỉ 1 cặp mặc định. Ví dụ:
- **Trẻ em:** (1) Baloo 2 + Nunito, (2) Fredoka + Quicksand, (3) Mali + Nunito
- **Học hành:** (1) Sora + Inter, (2) Be Vietnam Pro + Inter, (3) Lexend + Be Vietnam Pro
- **Tài chính:** (1) Inter Tight + IBM Plex Sans, (2) Archivo + IBM Plex Sans, (3) DM Sans + Inter
- **Sức khỏe:** (1) Fraunces + Nunito, (2) Quicksand + Inter, (3) Sora + Nunito
- **Game:** (1) Fredoka + Nunito, (2) Bungee + Inter (title ngắn), (3) Space Grotesk + Inter
- **Cao cấp:** (1) Playfair Display + Inter, (2) Fraunces + Inter, (3) Source Serif + DM Sans
- **Công việc:** (1) Inter Tight + Inter, (2) Sora + Inter, (3) IBM Plex Sans + Inter
- **Mạng xã hội:** (1) Sora + Nunito, (2) Nunito + Inter, (3) Poppins + DM Sans
- **Shop:** (1) Poppins + Inter, (2) Archivo + DM Sans, (3) Sora + Inter
- **Ăn uống:** (1) Fraunces + Nunito, (2) Baloo 2 + Quicksand, (3) Sora + Nunito
- **Du lịch:** (1) Sora + Inter, (2) Fraunces + Nunito, (3) Space Grotesk + Inter
- **Thể thao:** (1) Archivo Black + Inter, (2) Inter Tight + Archivo, (3) Space Grotesk + Inter
- **Tin tức:** (1) Playfair Display + Source Serif, (2) Source Serif + Inter, (3) Fraunces + Inter
- **Thời trang:** (1) Fraunces + Jost, (2) Playfair Display + Inter, (3) Sora + DM Sans
- **Thú cưng:** (1) Baloo 2 + Nunito, (2) Fredoka + Quicksand, (3) Quicksand + Nunito
- **Y tế:** (1) Inter + Inter, (2) Sora + Inter, (3) Noto Sans + Inter

- **Quy tắc chốt:** mỗi app chỉ 1 cặp display + body. Muốn đổi font thì đổi cả app qua `UniSkin change font`, giống luật lock style — không mỗi màn 1 font.
- **Tiếng Trung theo loại app:** kids → ZCOOL KuaiLe (title) + Noto Sans SC (body); học hành → Noto Sans SC; tài chính → Noto Sans SC (số rõ); cao cấp → Noto Serif SC.

## Câu mẫu preview (dùng đúng câu này cho mọi font)
- Việt: "Học 10 từ mỗi ngày, nhớ lâu hơn mỗi tuần."
- Trung: "每天学十个词，记得更久。" (Mỗi ngày học 10 từ, nhớ lâu hơn.)
- Anh: "Learn 10 words a day, remember them longer."
