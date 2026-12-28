# Mục 2 · Quái, boss, linh thú (#36)

**Người nhận: Codex.** Luật chung và prompt: [prompt chuẩn](../../../docs/prompt-imagegen.md). Thư mục lưu nằm dưới `assets/imagegen/`, bản thử mới, không ghi đè.

Prompt: **Thú, quái, boss**. Danh sách con theo [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36). Nét và màu theo nam đã duyệt `v4-nam-4/`, xem [luật đồng bộ](../../../docs/nhan-vat-v4.md#đồng-bộ-nét-và-màu-toàn-bộ-v4). Không theo Sa Hạt.

| Thứ tự | Việc | Số hình |
|---|---|---:|
| 0 | [Đổi nét và màu](#đổi-nét-và-màu--làm-trước-mọi-việc-khác-của-mục-này) cho các con đã vẽ | 17 con × 6 |
| 1 | Ba quái thử `hieu-ung/quai-v4-5/`, bảng lỗi ở [bản 83](../lich-su/83-claude-sua-quai-5-nam-4.md) | 18 |
| 2 | 29 con đủ sáu tư thế và Linh Hồ đủ sáu | 180 |
| 3 | 11 boss đi 4, đánh 3; 21 quái thường thêm 1 khung đi | 76 |
| 4 | Linh thú trang trí game đang dùng (khóa `beast*` trong `src/client`), hết chibi | 30 |

Không lặp lỗi cũ: vũng tím dưới `mob4-volcano-11, -13`, đáy phẳng và viền hồng `-2, -3`, mảnh rời `mob3-forest-2`.

## Đổi nét và màu · làm trước mọi việc khác của mục này

Đo khung đứng của 33 con đã vẽ, 28/12/2026. Mảng gần đen: nam 1,0–1,4%, ngưỡng 3%.

| Nhóm | Con | Việc |
|---|---|---|
| Mẫu đầu | `mob4-desert-2` (16,5%) | Đổi nét bằng prompt "Đổi nét cho con đã có dáng đạt". Đạt bảng kiểm rồi mới làm con khác |
| Quá ngưỡng, 16 con | `mob4-ghost-6` 15,8 · `boss4-11` 13,4 · `mob4-volcano-1` 12,2 · `mob4-volcano-13` 11,7 · `mob4-desert-0` 10,9 · `mob4-ghost-13` 10,4 · `mob4-volcano-11` 7,0 · `boss2-4` 7,0 · `mob4-volcano-2` 6,5 · `mob-forest-4` 5,8 · `boss3-3` 5,6 · `boss4-4` 4,4–5,2 · `mob3-snow-3` 4,4 · `mob-element-4` 4,3 · `mob4-desert-12` 4,0 · `boss3-12` 3,9 | Đổi nét cả sáu tư thế, theo thứ tự này |
| Dưới ngưỡng, 16 con | Các con còn lại, gồm Linh Hồ | Đo đủ sáu tư thế, đặt cạnh nam. Chỉ đổi con còn nét dày, mảng cứng hoặc màu quá rực (`mob4-volcano-3` bão hòa 0,94) |

Lưu vào `quai-v4-5/<mã>/net-mem/`, giữ bản cũ. Lỗi dáng của từng con sửa sau khi đổi nét, để khỏi sửa hai lần.

## Tiến độ #36

- [Cuồng Lang](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/so-sanh.png) đã vẽ sáu tư thế, sửa riêng down nằm nghiêng ngửa, chân duỗi. Xem lại hurt có giống tru khi chạy GIF không.
- [Cổ Lôi Giao](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-11/so-sanh.png) đã vẽ sáu tư thế và sửa riêng windup. Script chuẩn hóa khoảng mắt đến mõm về 37 px theo mốc đo tay. Kiểm lại tỷ lệ thân và bước nhảy giữa dáng cuộn và duỗi ở move.
- Sự cố khi tra cách xuất rồng. Lệnh `export.py --help` trong `quai-v4-3/boss4-11/` bỏ qua cờ, đã ghi lại 12 ảnh thử cũ từ nguồn cũ. Đã đối chiếu cả ba GIF với ghi chú cũ, vẫn 320 × 216 và đáy y 189 ở cả chín khung. Không có mã băm trước sự cố để xác nhận giống từng byte. Không chạy lại script trong thư mục cũ.
- [Sa Hạt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-0/so-sanh.png) giữ idle và run trùng từng byte bản 4. Đã sửa riêng hurt lượt hai, còn nét mảnh hơn windup, attack và down. Khung GIF đánh và gục rộng 344 px để chứa trọn ngòi. Cần kiểm số đốt đuôi và chân xa giữa các tư thế.
- Ba con trên đã dùng hai lượt ImageGen mỗi con. [Trang duyệt](../../../catalog/duyet-v4.html) đã trỏ đến bản 5, 85 ảnh. Đã giải mã chín GIF, kiểm đủ 18 PNG mỗi ảnh một vùng alpha. Chưa kiểm trong game. [Danh sách đợt 2](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) có đúng 30 mã tính cả Linh Hồ.
- [Linh Hồ](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-fox/so-sanh.png) đủ sáu dáng, hai lượt vẽ. Sửa hurt quay phải và mắt nhắm. Sau khi cắt lại alpha sau thu nhỏ, cả sáu PNG không còn điểm rời, alpha nhỏ nhất 17. Khi down chỉ đếm được khoảng 5–6 đầu đuôi vì chồng nhau. Run và attack còn khá giống, move mới có hai khung. [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-fox/prompt.txt).
- [Thủ Sơn Khôi Lỗi](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-element-4/so-sanh.png) đủ sáu PNG và ba GIF sau một lượt. Chuẩn hóa bề ngang đầu 46 px theo mốc trong khung.json. Không còn điểm rời. Kiểm lại tay giơ bên trái ảnh khi windup nhưng đánh bằng tay phải ảnh ở attack. [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-element-4/prompt.txt). Tiếp theo là Phong Điêu, mã mob-forest-8.

- [Thủ Sơn Khôi Lỗi lần 2](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-element-4/lan-2/so-sanh.png). Đổi tay ở windup không thành công nên đã bỏ ảnh sửa đó và vẽ riêng attack. Tay giơ từ vai trái ảnh vung chéo qua ngực về bên phải, ấn ngực khuất một phần. Đã mở lại ảnh, đối chiếu năm PNG còn lại trùng từng byte, đầu quy về 46 px, sáu PNG không điểm rời, ba GIF giải mã đủ. [Prompt hai lượt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-element-4/lan-2/prompt.txt) · [Kiểm tra](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-element-4/lan-2/kiem-tra.txt). Chưa xem trong game.
- [Phong Điêu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-forest-8/so-sanh.png) đủ sáu tư thế. Đã thấy mỏ và chân vàng, đầu trắng, hai chân đưa ra trước ở attack, hai cánh xếp khi gục. [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-forest-8/prompt.txt) · [Kết quả](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-forest-8/kiem-tra.txt). Sáu PNG không có điểm rời, đã giải mã ba GIF. Chưa kiểm trong game. Tiếp theo là Huyễn Điệp `mob-butterfly` của Thiên Phong Sơn, sau đó Tàn Binh Cổ Thành `mob4-ghost-6`.
- Phong Điêu đã thay riêng idle ở lượt hai cho góc nhìn nghiêng sang phải thay vì ngực chính diện. Mốc mắt đến đầu mỏ quy về 22 px theo mốc tay. Khi gục cánh xa gần như khuất, chỉ lộ vài đầu lông phía sau đầu. Xem chuyển tiếp idle → run khi kiểm chuyển động.
- Cánh Phong Điêu ở run và attack còn gần giống nhau, phân biệt chủ yếu bằng chân. GIF move mới có hai khung.

### Huyễn Điệp

- [Sáu dáng](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-butterfly/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-butterfly/prompt.txt) · [Kiểm tra](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-butterfly/kiem-tra.txt). Hai lượt ImageGen, lượt hai sửa riêng down. Đã xem lại sheet, tay đánh vươn sang phải, gục lộ bốn đầu cánh. Đầu chuẩn hóa theo mốc 24 px. Sáu PNG không điểm rời, ba GIF giải mã được.
- Thân idle còn gần chính diện, cánh dưới phía xa bị che ở run, windup, hurt. Nét down mảnh hơn. Kiểm lại chuyển động khi đổi từ đứng sang bay, chưa thử trong game.

### Tàn Binh Cổ Thành

- [Sáu tư thế](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-6/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-6/prompt.txt) · [Kiểm tra](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-6/kiem-tra.txt). Lượt 2 đã quay idle sang phải và giữ trọn mũi kiếm attack. Mốc đầu 35 px đo tay. Sáu PNG không điểm rời, ba GIF đọc được.
- Chưa đạt. Lưỡi kiếm attack ngắn hơn idle, khiên từ trước ngực ở windup ra sau vai ở attack. Khi sửa lấy riêng attack và tham chiếu windup để giữ tay khiên, so chiều dài kiếm với idle. Chưa thử trong game. Tiếp theo theo bảng đợt 2 là mob4-ghost-8 và mob4-ghost-12.

### Bí Cảnh Hồn Thú · mob4-ghost-8

[Sáu dáng](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-8/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-8/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-8/kiem-tra.txt). Hai lượt ImageGen. Mốc ngang mặt 34 px. Nguồn có nền trắng bán trong suốt, đã tách theo viền. Chưa đạt vì windup giơ tay gần nhưng attack dùng tay xa. Lượt hai vẫn giơ tay gần nên bỏ windup-new.png. Lần sau sửa riêng attack cho tay gần vươn qua ngực. Mắt down còn vệt sáng, kiểm lại số móng ở tay gần khi gục.

### Thạch Sư Thủ Môn · mob4-ghost-12

[Sáu dáng](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-12/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-12/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-12/kiem-tra.txt). Hai lượt ImageGen. Mốc tai đến mũi 45 px. Lượt hai dùng attack-new.png, dây chuyền về dưới cằm, tua bị chân trước che. Đã mở rộng ô down về trái lấy đủ chân sau. Chân sau xa khuất khi ngồi. Kiểm lại nhịp từ ngồi sang phóng vì move mới có hai khung, còn thiếu khung boss theo bước 3.

Cả hai đã xem trên nền sáng và tối, đo theo mốc tay ở cỡ GIF. 12 PNG không điểm rời, mỗi sheet có sáu vùng tách biệt, giải mã đủ sáu GIF. Chưa xem chuyển động thời gian thực hoặc thử trong game. Tiếp Huyết Nham Hiệp theo #36.

### Huyết Nham Hiệp

- [Nham Giáp Quy](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-11/so-sanh.png) · [Prompt và mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-11/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-11/kiem-tra.txt). Một lượt. Mắt đến mỏ 26 px. Khi đi chân trước xa nâng, chân gần trụ. Khi gục thấy ba chân, cần kiểm chân thứ tư bị che. Còn khung boss bước 3.
- [Xích Nham Giải](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-13/so-sanh.png) · [Prompt và mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-13/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-13/kiem-tra.txt). Hai lượt. Bề ngang mai 90 px, dùng bụng làm mốc khi lật. down-new.png đã đủ bốn càng và sáu chân. Chưa đạt ở hurt vì hai càng nhỏ giống chân nhọn. Kiểm càng nhỏ phía xa ở run và windup, chân xa bị che khi đánh. Càng lớn phía phải ảnh giơ rồi vươn đánh.
- [Huyết Nham Tích](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-12/so-sanh.png) · [Prompt và mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-12/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-12/kiem-tra.txt). Hai lượt. Mắt đến mõm 32 px. hurt-new.png đã thêm sừng xa. Có ba gai má thay vì hai như prompt. Chân sau xa khuất khi chùng xuống, kiểm lại số móng lúc chạy và đánh.

Mốc chọn tay để chuẩn hóa, chưa xác nhận độc lập ngưỡng 5%. Đã xem hai nền và mẫu chân 3×. Nền xanh đã khử trước và sau đổi cỡ riêng cho ba con tông nóng. 18 PNG không điểm rời, ba sheet mỗi tấm sáu vùng không chạm biên ô, không còn điểm có kênh xanh lá vượt đỏ hơn 25. Chín GIF giải mã được, chưa xem đúng tốc độ trong game. Tiếp Thiên Công Thành theo #36.

### Thiên Công Thành

- [Hỏa Tích Dịch](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-2/so-sanh.png) · [Prompt và mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-2/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-2/kiem-tra.txt). Mắt đến mõm 27 px. Mõm attack còn nguyên, chân nâng khỏi nền 34 px. Cánh xa chồng cánh gần lúc chạy, đánh và gục. Chân sau xa khuất khi lấy đà. Kiểm lại chuyển từ ngồi sang chạy và thêm khung boss ở bước 3.
- [Viêm Giác Câu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-3/so-sanh.png) · [Prompt và mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-3/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-3/kiem-tra.txt). Gốc tai đến mõm 28 px. Nới ô attack và down để giữ sừng và đuôi. Đủ bốn móng và một sừng từng ô. Chỉ thấy rõ tai gần. Kiểm lại tỷ lệ thân dài ở attack và down, khung chạy bay cao 18 px.
- [Địa Hỏa Khôi Lỗi](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-1/so-sanh.png) · [Prompt và mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-1/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-1/kiem-tra.txt). Mốc đầu 40 px, riêng hurt lấy bề ngang theo góc ngửa nên cần đo lại. Tay gần giơ rồi đấm ngang qua ngực. Chạy đưa chân gần và tay xa ra trước, ngược bên với prompt nhưng vẫn đối tay chân. Kiểm chân xa khi gục và ngón tay khi mở bàn tay.

Mỗi con một lượt ImageGen nền xanh lá. Đã xem hai nền và mẫu đáy 3×. Mốc tay để chuẩn hóa, chưa xác nhận độc lập sai số 5%. 18 PNG không điểm rời, ba sheet mỗi tấm sáu vùng không chạm biên ô, chín GIF giải mã đủ. Chưa xem đúng tốc độ trong game. Tiếp Bắc Cương theo #36.

### Bắc Cương

- [Sương Ưng](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-7/so-sanh.png) · [Prompt và mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-7/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-7/kiem-tra.txt). Mắt đến chóp mỏ 22 px. Thấy hai tay và hai chân ở cả sáu dáng. Cánh xa chồng lên cánh gần lúc lấy đà, đánh và gục. Kiểm số móng chân khi bay và thêm khung boss ở bước 3.
- [Tuyết Lang](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-0/so-sanh.png) · [Prompt và mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-0/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-0/kiem-tra.txt). Mắt đến mũi 24 px. Đủ bốn chân và một đuôi. Hurt ngửa mõm dễ đọc thành tru, kiểm khi nối sang down. Nếu cần sửa riêng hurt, hạ mõm ngang và ép tai về sau.
- [Băng Giáp Tượng](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-14/so-sanh.png) · [Prompt và mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-14/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-14/kiem-tra.txt). Mắt đến đai ngà gần 24 px. Lượt hai thay riêng attack bằng attack-new.png, thấy đủ bốn chân có vòng và hai ngà. Chân xa khuất một phần khi gục và lấy đà. Kiểm tỷ lệ thân khi chuyển từ đứng sang chạy và độ dài vòi khi cuộn.

Nền #00FF00, chỉ hạ xanh lá vượt cả đỏ và xanh lam khi tách. Sương Ưng và Tuyết Lang mỗi con một lượt. Đã xem ảnh trên hai nền, kiểm 18 PNG không điểm rời, alpha hữu hình từ 17, ba sheet mỗi tấm sáu vùng không chạm biên ô và giải mã chín GIF. Mốc đo tay để chuẩn hóa, chưa kiểm độc lập ngưỡng 5%, chưa soát trọn bộ 3× hoặc xem đúng tốc độ trong game. Tiếp Vạn Tượng Thành theo #36.

### Vạn Tượng Thành

- [U Hồn Quỷ Thị](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-9/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-9/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-9/kiem-tra.txt). Alpha thật. Lượt hai thay riêng attack để tay gần vươn qua ngực, năm ô còn lại khớp mã băm. Mốc mắt đến cằm 16 px. Còn thêm khung boss ở bước 3.
- [Thiên Cơ Khôi Lỗi](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-3/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-3/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-3/kiem-tra.txt). Lượt hai sửa riêng attack để đấm bằng tay gần. Mốc vương miện đến cằm 44 px. Tay xa khuất khi gục, vai gần dày hơn khi đấm, chân gần dịch 4,5 px từ lấy đà sang đánh.
- [Tà Tu Quỷ Thị](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-13/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-13/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-13/kiem-tra.txt). Lượt hai thay riêng attack để ống tay gần vắt qua ngực. Năm PNG khác giữ nguyên. Mốc sọ 32 px. Cần soát tay xa lùi về bên trái ảnh, ngón khuất và vạt áo run cao hơn idle 24 px.

Đã xem cả ba bộ trên hai nền, kiểm 18 PNG không điểm rời, ba sheet mỗi tấm sáu vùng không chạm biên ô và giải mã chín GIF. Mốc chọn tay để chuẩn hóa, chưa xác nhận độc lập ngưỡng 5% và nhịp trong game. Tiếp Diêu Quang Mộng Cảnh.

### Tách lại sheet Sa Hạt

Kiểm lại 22 bộ trước Diêu Quang. Các PNG lẻ đều liền khối. Riêng sheet Sa Hạt có 97 cụm alpha khác 0 sau thu nhỏ. [Bản tách riêng](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-0/tach-lai/sheet.png) · [Script](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-0/tach-lai/clean.py). Bỏ alpha ≤ 16 và bốn điểm rời ở idle, còn đúng sáu cụm, không chạm biên, mọi điểm alpha ≥ 64 giữ nguyên. Chỉ dùng sheet mới khi kiểm tiếp, PNG lẻ, GIF và prompt dùng thư mục cha.

### Diêu Quang Mộng Cảnh

- [Mộng Giao](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-14/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-14/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-14/kiem-tra.txt). Lượt hai thay riêng hurt nhắm mắt, bờm và râu còn hồng hơn các ô khác. Chuẩn hóa mốc mắt đến mũi theo idle 40,21 px trên nguồn. Góc mõm thay đổi, cần kiểm cỡ đầu thực và chuyển từ cuộn sang duỗi. Sheet ô 633 px. Còn thêm khung boss ở bước 3.
- [Mộng Cốt Vương](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-7/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-7/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-7/kiem-tra.txt). Lượt hai sửa bàn tay dư ở attack, tay gần vươn ngang ngực, tay xa tựa ngai. Năm PNG khác trùng SHA-256. Kiểm lại cỡ đầu khi ngửa và cúi ở hurt, down. Răng sọ tay ngai và viền đế hơi thay đổi.
- [Mộng Thủy Quái](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-tra.txt). **Chưa đạt số xúc tu**. Prompt yêu cầu 10. Attack vươn xúc tu gần, đếm được 10. Idle 12, run 11–12, windup ít nhất 11, hurt 13–14, down khoảng 10 nhưng chồng. Lượt hai sửa down còn thừa đầu, lề trên chỉ 5 px. Giữ lượt một để đối chiếu. Lượt sau dùng sơ đồ đánh số 10 đầu, giữ attack, sửa riêng các ô sai.

Đã kiểm 25 bộ, dùng Thủ Sơn Khôi Lỗi lần 2 và sheet Sa Hạt tách lại. 150 PNG không điểm rời, 25 sheet mỗi tấm sáu vùng không chạm biên ô, 75 GIF giải mã đủ. Chưa kiểm trong game hoặc xác nhận độc lập ngưỡng cỡ đầu 5%.

### Thái Hằng Di Chỉ

- [Cốt Ma](../../../assets/imagegen/hieu-ung/quai-v4-5/boss2-4/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss2-4/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss2-4/kiem-tra.txt). Sửa riêng attack để tay gần cầm trượng, down nằm nghiêng lộ đủ hai bàn chân và hai tay. Lề nhỏ nhất 73 px trên ô 608 px. Soát cỡ sọ khi ngửa và nằm, điểm neo trượng. Còn khung boss bước 3.
- [Cửu Đầu Mãng](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/kiem-tra.txt). Lượt hai thêm đầu thứ chín vào năm ô, down giữ lượt đầu. Đếm đủ chín từng ô ở cỡ lớn. Ở run và windup đầu mới sát đầu bên cạnh, cần kiểm khả năng phân biệt khi thu nhỏ. Hurt còn mắt mở.
  [Ảnh đếm từng đầu](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/dem-9-dau.png). Down cũng còn ánh xanh ở mắt.
- [Thủ Đài Thạch Linh](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/kiem-tra.txt). Bàn chân down vượt ranh ô sang trái 64 px. Đã lấy lại từ nguồn đầu, cắt từ x 950. Down rộng 560 px tính cả lề, năm PNG kia giữ nguyên. Hurt và down còn mắt sáng, rêu thành cụm lá và cành. Có [bản thử down nhắm mắt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/source-down-thu-2.png) để so sánh, chưa ghép. Soát tay ra đòn khi thu nhỏ.

Đã kiểm 18 PNG liền khối, ba sheet đủ sáu cụm tách biệt không chạm biên ô, chín GIF giải mã đủ. Chưa chốt ngưỡng cỡ đầu 5%, cỡ thân và nhịp trong game. Tiếp Vạn Linh Cốc theo #36.

### Vạn Linh Cốc

- [Thiết Bối Hùng](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-forest-4/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-forest-4/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-forest-4/kiem-tra.txt). Lượt hai sửa riêng attack cho chân gần vồ theo windup. Chân vồ hơi dài, down chỉ thấy rõ ba bàn chân, idle và hurt che chân sau xa. Còn khung boss bước 3.
- [Thanh Xà Đầm](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-forest-2/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-forest-2/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-forest-2/kiem-tra.txt). Đã cân mốc mắt–mũi. Còn bóng mỏng sát bụng ở run và down, số hoa thay đổi. Soát đuôi đổi phía ở hurt.
- [Lôi Vũ Ưng](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-element-3/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-element-3/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob-element-3/kiem-tra.txt). Lượt hai sửa riêng attack, tách hai cánh và hai chân giương vuốt. Cánh xa khuất ở idle, hurt còn hé mắt. Mốc mắt–mỏ 19 px theo điểm đo tay.

Đã xem cả ba bảng so sánh. 18 PNG liền khối, ba sheet mỗi tấm sáu cụm tách biệt, chín GIF giải mã đủ. Chưa xác nhận cỡ đầu trong ngưỡng 5% và nhịp trong game. Tiếp Vực Khởi Nguyên theo #36, sau đó đối chiếu đủ mã và sửa lỗi còn lại trước bước 3.

### Vực Khởi Nguyên

- [Cổ Hồn Thủ Vực](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-10/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-10/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-10/kiem-tra.txt). Lượt hai sửa riêng attack, châu ở tay gần như windup, hurt, down. Idle và run còn cầm châu tay xa, cần sửa riêng hai ô đó. Còn lấm tấm ở tóc và mão. Chưa xác nhận cỡ đầu trong 5%.
- [Cửu Vĩ Tàn Hồn](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-15/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-15/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-15/kiem-tra.txt). Lượt đầu tám đuôi. Lượt hai bổ sung đuôi dưới cùng, đã đếm chín đầu đuôi mỗi ô. Mắt đến mũi đo lại lần lượt 30,9 / 30,4 / 35,2 / 30,9 / 28,6 / 36,1 px. Windup, hurt, down vượt 5% so với idle. Kiểm lại góc xoay và mốc mí mắt nhắm trước khi đổi cỡ. Down thấy ba bàn chân. Soát chỗ đuôi ghép sát chân ở run và attack.

Đã đối chiếu đủ 33 mã của [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) với bản thử và [mã game](https://github.com/giathanh/van-hon-van-dao/blob/d976f0d7d5d19fa358dc964212af83cbe773af84/src/client/monster-tex.ts). Đã đếm lại [chín đầu Cửu Đầu Mãng](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/dem-9-dau.png) đủ ở cả sáu ô. Đã kiểm 198 PNG liền khối, 33 sheet sáu cụm không chạm mép ô, giải mã 99 GIF. Chưa thử trong game. Tiếp sửa [Tàn Binh Cổ Thành](#tàn-binh-cổ-thành), giữ các lỗi còn lại để sửa trước bước 3.

### Sửa hai khung đánh Bí Cảnh

- [Tàn Binh Cổ Thành](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-6/lan-2/so-sanh.png) · [Prompt và mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-6/lan-2/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-6/lan-2/kiem-tra.txt). Một lượt nền trong. Khiên ở trước thân dưới tay kiếm. Sau khi quy mốc đầu về 35 px, lưỡi dài khoảng 57 px nên đã thu đoạn giữa về tổng chiều dài khoảng 46 px theo idle, giữ chắn tay và mũi. Năm PNG còn lại trùng từng byte bản trước.
- [Bí Cảnh Hồn Thú](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-8/lan-2/so-sanh.png) · [Hai prompt và mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-8/lan-2/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-ghost-8/lan-2/kiem-tra.txt). Lượt đầu có quầng, dùng lượt hai nền xanh. Tay gần vươn ngang qua ngực, mỗi tay bốn móng ở attack. Mốc mặt 34 px. Đã giữ lại răng bị tách nhầm ở windup và hurt từ nguồn cũ. Idle, run, down trùng từng byte. Attack tím sáng hơn windup, cần xem độ đổi màu khi chạy. Vẫn cần kiểm mắt và móng ở down.
- Cả hai dùng thư mục `lan-2/` riêng dưới mã tương ứng. Đã xem trên nền sáng và tối, 12 PNG không điểm rời, 6 GIF đọc đủ khung. Mốc đầu đo tay để đổi cỡ, chưa kiểm độc lập sai số 5% hay nhịp trong game. Tiếp sửa hai càng nhỏ ở hurt của Xích Nham Giải.

### Sửa Xích Nham Giải

[So sánh](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-13/lan-2/so-sanh.png) · [Hai prompt và mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-13/lan-2/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-13/lan-2/kiem-tra.txt) · [Hurt 3×](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-13/lan-2/hurt-3x.png) · [Run 3×](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-13/lan-2/run-3x.png).

Hai lượt nền trong, mỗi lượt sửa riêng một ô theo idle. Hurt và run đều thấy hai càng lớn, hai càng nhỏ mở và ba chân mỗi bên trên cả hai nền. Bề ngang mai quy về 90 px theo mốc tay, chưa kiểm độc lập sai số 5%. Sáu PNG không điểm rời, ba GIF giải mã đủ. Idle, windup, attack và down trùng từng byte với bản trước. Chưa thử trong game. Windup chỉ thấy một càng nhỏ mở rõ, attack khuất chân xa. Tiếp sửa riêng windup theo run mới, giữ càng lớn bên phải ảnh giơ cao. Kiểm chân xa ở attack trước khi sửa.

### Xích Nham Giải lần 3

[So sánh](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-13/lan-3/so-sanh.png) · [Mai 3×](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-13/lan-3/mai-3x.png) · [Đòn đánh](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-13/lan-3/attack.gif) · [Prompt và mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-13/lan-3/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-13/lan-3/kiem-tra.txt).

Nền trong. Lấy đà lượt đầu chỉ thấy hai mũi chân xa. Lượt hai dùng run làm gốc, windup làm mẫu tay. Dùng windup-2.png và attack-new.png để xuất. Cả hai ô mới thấy bốn càng mở, sáu chân tách rõ. Mai có ba gai chính và thêm một gai nhỏ bên trái ở windup, hai gai nhỏ hai bên ở attack. So với idle và run trước khi sửa tiếp. Đã đủ hai lượt windup trong lần giao này. Mốc ngang mai chọn tay quy về 90 px, chưa đo độc lập ngưỡng 5%. Bốn PNG còn lại trùng từng byte lần 2. Sáu PNG liền khối, sheet sáu cụm, ba GIF giải mã đủ. Chưa thử trong game.

### Nham Giáp Quy lần 2 và đối chiếu mai Giải

[So sánh](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-11/lan-2/so-sanh.png) · [Gục 3×](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-11/lan-2/down-3x.png) · [Prompt và mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-11/lan-2/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-11/lan-2/kiem-tra.txt) · [GIF](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-11/lan-2/down.gif).

Nham Giáp Quy dùng `mob4-volcano-11/lan-2/`. Một lượt nền trong theo down và hurt cũ. Chân trước xa hiện dưới cổ, giữa chân gần và đầu. Đếm được bốn bàn chân, mỗi chân ba móng trên hai nền 3×. Mắt nhắm, miệng núi tắt. Năm PNG khác trùng từng byte bản cũ. Mốc mắt đến mỏ chọn tay quy về 26 px, chưa kiểm độc lập sai số 5%.

[Xích Nham Giải 3×](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-11/lan-2/doi-chieu-mai-giai.png) theo thứ tự idle, run, windup, attack. Ba gai chính và hai gai phụ ở idle, run, attack. Gai phụ phải khuất ở chỗ càng dựng trong windup, không xác nhận được đỉnh gai. Giữ lần 3 vì góc che hợp lý, bốn càng và sáu chân rõ. Cả hai bộ có sáu cụm mỗi sheet, 12 PNG không điểm rời, sáu GIF giải mã đủ. Chưa thử trong game. Tiếp kiểm Huyết Nham Tích.

### Huyết Nham Tích lần 2

[Đối chiếu trước sửa](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-12/doi-chieu-gai-mong.png) · [Hai nền sau sửa](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-12/lan-2/so-sanh.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-12/lan-2/prompt.txt) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-12/lan-2/kiem-tra.txt).

Má gần ở idle và hurt cùng ba gai, gai dưới cùng ở hurt vàng hơn. Giữ theo idle dù prompt gốc ghi hai. Chân sau xa bị thân che ở windup, không xác nhận được số móng. Bản đầu run chỉ thấy ba móng mỗi bàn, attack có bốn móng sau gần và ba trên mỗi bàn trước.

ImageGen nền xanh lá. Dòng đầu dùng run-ref.png. Lần sửa toàn khung còn thiếu móng sau xa nên dùng thêm foot-ref.png. Với attack-wide.png chỉ lấy bàn gần vì bàn xa sinh năm móng, dùng far-ref.png sửa riêng bàn xa. Chạy ghep.py rồi xuat.py trong lan-2. Đã đếm bốn móng trên cả bốn bàn run và ba bàn lộ ở attack. Chân sau xa ở attack vẫn khuất. Bốn PNG khác trùng từng byte với bản đầu. Sáu PNG không điểm rời, sheet sáu cụm không chạm biên ô, ba GIF giải mã đủ. Chưa thử trong game. Tiếp kiểm Hỏa Tích Dịch ở Thiên Công Thành.

### Soát Thiên Công Thành

[Hỏa Tích Dịch](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-2/lan-2/doi-chieu-canh-chan.png) · [Nhịp](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-2/lan-2/doi-chieu-nhip.png) · [Số đo](../../../assets/imagegen/hieu-ung/quai-v4-5/mob4-volcano-2/lan-2/kiem-tra.txt). Cánh xa còn lộ mép khi chạy, đánh và gục. Chân sau xa khi chùng và tay xa khi gục bị che. Mốc đầu dịch 36,6 px khi lặp ngồi và chạy mỗi ô 150 ms. Bước 3 tách idle khỏi vòng chạy, bổ sung khung đổi chân.

Viêm Giác Câu có bốn móng mỗi ô. Thân duỗi ngang ở attack và down, run cách đế 18 px. Địa Hỏa Khôi Lỗi lộ hai chân khi gục và bốn ngón mỗi tay khi hurt. Chưa xác nhận sai số đầu ở góc ngửa và độ dài thân ngựa khi đổi góc. Không vẽ mới. Đã kiểm 18 PNG liền khối và chín GIF. Chưa thử trong game.

### Soát Bắc Cương

[Ba đoạn nối từ GIF gốc](../../../assets/imagegen/hieu-ung/quai-v4-5/kiem-bac-cuong/nhip.png) · [Diện tích theo alpha ≥ 128](../../../assets/imagegen/hieu-ung/quai-v4-5/kiem-bac-cuong/do.txt). Đã kiểm lại 18 PNG không điểm rời, ba sheet đọc được và chín GIF. Băng Giáp Tượng khi lấy đà và đánh có diện tích lần lượt 106,3% và 102,3% so với đứng, hai ngà và bốn vòng chân thấy rõ khi đánh. Đây là diện tích cả bóng hình, chưa xác nhận kích thước thân theo mốc giải phẫu. Tuyết Lang trúng đòn 180 ms ngửa mõm, nhắm mắt và co một chân trước rồi gục. Khi xem riêng vẫn dễ hiểu là tru. Lần sau thử hạ mõm, ép tai về sau, chỉ sửa hurt trong `mob3-snow-0/lan-2/` theo [prompt gốc](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-0/prompt.txt).

### Sương Ưng lần 2

[Prompt ImageGen](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-7/lan-2/prompt.txt) · [Trước](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-7/lan-2/mong-attack-152434.png) · [Sau](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-7/lan-2/mong-attack-sua-fff0da.png) · [Bảng kiểm](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-7/lan-2/soat-sau-o.md). Dùng `mob3-snow-7/lan-2/`. Một lượt vẽ, thay 539 px ở chân bên phải màn hình trong attack. Thấy ba chóp móng trước ở mỗi chân. Năm PNG còn lại giữ nguyên từng byte, sáu PNG liền khối, sheet đủ sáu ô và ba GIF đọc được. Cánh xa còn chồng khi lấy đà và gục. Chưa kiểm trong game.

### Tuyết Lang lần 2

[Trước và sau](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-0/lan-2/hurt-truoc-sau-fff0da.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-0/lan-2/prompt.txt) · [Bảng kiểm](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-0/lan-2/soat-sau-o.md). Dùng `mob3-snow-0/lan-2/`. Mũi hạ dưới mắt, mắt nhắm, chân trước xa co. Đủ bốn chân và một đuôi, tai xa chìm trong bờm. Mắt đến mũi căn 24 px. Sáu PNG liền khối, năm PNG giữ nguyên từng byte. Ba GIF đọc được.

### Soát Vạn Tượng Thành

[Sáu tư thế](../../../assets/imagegen/hieu-ung/quai-v4-5/kiem-van-tuong/soat.png) · [Ba khung từ mỗi GIF đánh](../../../assets/imagegen/hieu-ung/quai-v4-5/kiem-van-tuong/danh.png) · [Kiểm 18 PNG và chín GIF](../../../assets/imagegen/hieu-ung/quai-v4-5/kiem-van-tuong/kiem.txt). U Hồn Quỷ Thị vươn tay gần, tay xa thu về eo. Tà Tu Quỷ Thị giữ bốn mặt tím mỗi ô, tay xa ở bên trái ảnh khi đánh. Ngón tay che nhau, chưa đếm chắc. Ở bước 3 cần thêm chuyển tiếp cho vạt áo chênh 24 px giữa đứng và chạy.

Thiên Cơ Khôi Lỗi có hai nắm tay ở ô đánh, tay xa sát mặt. Đo trực tiếp trên GIF ở y 188, bàn gần từ x 87–128 sang 81–126, tâm lệch 4 px, vượt ngưỡng 2 px. Bàn xa từ 159–202 sang 158–204, tâm lệch 0,5 px. Cần sửa riêng bàn gần ở attack, giữ bàn xa và thân. Chưa xác nhận độc lập ngưỡng đầu 5% hay nhịp trong game.

### Mười xúc tu

[Sơ đồ đứng](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/so-do/idle.png) · [Bốn sơ đồ còn lại](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/so-do/bon-o.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-3/prompt.txt) · [Trước và sau](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-3/idle-truoc-sau-fff0da.png). Mẫu đứng Mộng Thủy Quái `boss4-4/lan-3/idle.png` có đúng mười đầu, mỗi bên ba móc và hai cuộn sát đất. Không điểm rời. Mắt đến cằm căn 15,5 px ở cỡ xem. Ảnh mới 369 × 323, cũ 368 × 298. Lề trên nguồn còn 6 px, chóp vàng đủ. Chưa ghép sheet hay so nhịp.

Tiếp dùng từng ảnh `so-do/<tư thế>.png` làm hướng dẫn cùng PNG gốc, giữ đúng mười đầu được đánh số, bỏ nhánh thừa và mọi dấu số. Kiểm riêng run, windup, hurt, down trong `lan-3/`. Giữ nguyên attack. Kiểm chiều cao và lề trước khi ghép.

### Soát hai boss Diêu Quang

[Khung GIF](../../../assets/imagegen/hieu-ung/quai-v4-5/kiem-dieu-quang/soat.png) · [Giới hạn hình theo pixel](../../../assets/imagegen/hieu-ung/quai-v4-5/kiem-dieu-quang/moc.txt) · [Kiểm PNG và GIF](../../../assets/imagegen/hieu-ung/quai-v4-5/kiem-dieu-quang/kiem.txt). Mỗi bộ theo thứ tự đứng, chạy, lấy đà, đánh, trúng đòn, gục. 12 PNG không điểm rời, sáu GIF giải mã đủ.

Mộng Giao giữ đáy y 189, bề ngang 109 → 187 px từ đứng sang chạy, chóp sừng hạ 45 px. Bước 3 thêm tư thế nửa duỗi giữa hai ô này. Bờm hurt vẫn hồng. Mộng Cốt Vương ở run lệch trái 11 px và nâng cả ngai 3 px so với idle. Khi làm chuyển tiếp cần giữ ngai di chuyển liên tục. Đánh có hai tay, một tay vươn và một tay đặt trên sọ. Chưa xác nhận cỡ đầu 5% khi ngửa, cúi hoặc nhịp trong game.

### Soát Thái Hằng ở cỡ GIF

[So sáu dáng](../../../assets/imagegen/hieu-ung/quai-v4-5/kiem-thai-hang/soat.png) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/kiem-thai-hang/moc.txt) · [Kiểm 18 PNG và chín GIF](../../../assets/imagegen/hieu-ung/quai-v4-5/kiem-thai-hang/kiem.txt). Cốt Ma giữ trượng trong tay khi vung ngang. Cửu Đầu Mãng ở run khó tách các mõm sát ngực, ở windup hai đầu thấp bên trái chồng nhau. Dùng ảnh đếm đầu ở mục Thái Hằng Di Chỉ khi sửa mắt.

Thủ Đài Thạch Linh giữ đáy y 212. **Đổi tay giữa lấy đà và đánh**. Tay gần bên trái ảnh có dây leo đang giơ lên lại hạ xuống hông, tay xa bên phải ảnh đấm ra. Lần sau sửa riêng windup để tay xa lấy đà, giữ tay gần thấp và giữ hai chân. Còn mắt sáng ở hurt và down.

### Thiên Cơ Khôi Lỗi lần 2

[Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-3/lan-2/prompt.txt) · [So ba tư thế](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-3/lan-2/kiem-3x-fff0da.png) · [Kiểm](../../../assets/imagegen/hieu-ung/quai-v4-5/mob3-snow-3/lan-2/kiem-tra.txt). Dùng bản thử `mob3-snow-3/lan-2/`. Ghép riêng phần dưới chân gần vào ô đánh. Đo lại hai khung GIF ở y 188, lấy hai mép khác nền. Tâm bàn gần 107,5 → 109 px, lệch 1,5 px so với 4 px trước đây. Tâm bàn xa 180,5 → 181 px. Cả hai trong ngưỡng 2 px. Năm PNG còn lại trùng từng byte, cả sáu liền khối, sheet có sáu cụm, ba GIF giải mã đủ. Chưa thử trong game.

### Soát Vạn Linh Cốc và Vực Khởi Nguyên

[Vạn Linh Cốc](../../../assets/imagegen/hieu-ung/quai-v4-5/kiem-van-linh/van-linh.png) · [Vực Khởi Nguyên](../../../assets/imagegen/hieu-ung/quai-v4-5/kiem-van-linh/vuc.png) · [Biên từng dáng](../../../assets/imagegen/hieu-ung/quai-v4-5/kiem-van-linh/moc.txt) · [Kiểm 30 PNG và 15 GIF](../../../assets/imagegen/hieu-ung/quai-v4-5/kiem-van-linh/kiem.txt). Mỗi con hai hàng, đọc ngang từ đứng, đi, lấy đà đến đánh, trúng và gục. PNG liền khối. Giữ các lưu ý ở hai mục gốc.

- Thiết Bối Hùng vồ đúng tay gần, bàn chân sau ở run nhấc 9 px. Thanh Xà Đầm đổi đuôi sang phải ở hurt rồi sang trái ở down. Sửa riêng đuôi hurt, giữ đầu ngửa. Lôi Vũ Ưng có hai chân vươn ở attack, kiểm mắt hurt khi phóng to.
- Cổ Hồn Thủ Vực cần đổi tay cầm châu ở idle và run sang tay gần. Cửu Vĩ Tàn Hồn ở run và attack có bàn sau chồng lên đuôi thấp nhất, chưa thấy tách rời. Còn kiểm ba mốc đầu vượt 5% đã ghi ở trên.

### Mộng Thủy Quái bốn dáng lần 3

[Trước và sau](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-3/bon-o-truoc-sau-fff0da.png) · [Nền tối](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-3/bon-o-truoc-sau-152434.png) · [Số đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-3/do-bon-o.txt). Prompt [run](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-3/prompt-run.txt), [sửa run](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-3/prompt-run-2.txt), [windup](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-3/prompt-windup.txt), [sửa windup](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-3/prompt-windup-2.txt), [hurt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-3/prompt-hurt.txt), [down](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-3/prompt-down.txt). Dùng nguồn trong suốt, ảnh gốc và sơ đồ của từng dáng.

Giữ `boss4-4/lan-3/*-thu.png` riêng. Run, hurt, down đủ mười đầu. Windup hết mỏ hồng ở cuộn 7, còn móc xanh đậm ngay trên cung 4 dưới giáp vai trái ảnh, dễ đọc thành đầu thứ 11. Đã vẽ hai lượt windup. Lượt sau cắt riêng vùng móc để sửa theo sơ đồ, giữ cuộn 7. Mắt–cằm căn tay 31 px ở ảnh 2×, chưa xác nhận ngưỡng 5% theo mốc thứ hai. Nếu đặt mắt run tại x 160 ở cỡ GIF, mép trái sẽ ra ngoài khoảng 19 px. Tăng bề rộng khung xem và giữ chung neo đầu khi ghép. Chưa ghép sheet hoặc GIF, giữ idle lần 3 và attack gốc.

[Chi tiết kiểm bốn ô](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-3/soat-bon-o.md). Run và down thiếu lề 12% trong ô 512 px. Dùng ô 640 px khi ghép thử để giữ cỡ đầu.

### Mộng Thủy Quái lần 4

[Prompt sửa cục bộ](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-4/prompt.txt) · [Trước và sau](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-4/windup-truoc-sau-fff0da.png) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-4/do-windup.txt). Đủ mười đầu, hết móc trên cung 4, cuộn 7 nguyên. Kênh alpha trùng lần 3. Thay 2.663 điểm ảnh ở vùng (64,126)–(131,185).

[Sáu dáng](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/sau/so.png) · [Lề trái, trên, phải, dưới](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/le.txt) · [Đi](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/sau/move.gif) · [Đánh](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/sau/attack.gif) · [Gục](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/sau/down.gif). Ghép idle, run, hurt, down lần 3, windup lần 4 và attack gốc. Dùng ô thử 720 px vì khi căn mắt chung, run và attack cần lề ở hai phía đối diện. Lề nhỏ nhất 93 px, run còn 98 px bên trái. Neo mắt ước tính tại x 456, đáy y 570 trên sheet. Sáu ảnh liền khối, ba GIF 2, 4, 3 khung đúng thời lượng gốc. Chưa kiểm độc lập mốc mặt thứ hai, bước 3 hoặc nhịp trong game. Giữ nguyên atlas.

### Thủ Đài Thạch Linh lần 2

[Prompt tay](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-2/prompt.txt) · [Prompt dây leo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-2/prompt-2.txt) · [Đối chiếu](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-2/so-sanh-fff0da.png) · [GIF](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-2/attack-thu.gif) · [Số đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-2/kiem-tra.txt). Tay bên phải ảnh co lấy đà rồi đấm ra, tay gần hạ xuống hông. Hai cổ tay có dây leo. PNG liền khối, từ y 345 xuống trùng chân gốc. GIF bốn khung 1.050 ms. Đầu và thân trên được vẽ lại, còn kiểm cỡ đầu 5% và mắt sáng ở hurt, down. Chưa thay bộ gốc.

### Đo đầu hai boss và thử căn lại Mộng Thủy Quái

Đặt mốc tay trên ảnh phóng, dùng [script đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/kiem-dau/do.py) từ thư mục `quai-v4-5/`. Các tọa độ là điểm trong ô 400 × 400 của ảnh so, khoảng cách quy về pixel PNG. Thứ tự là mắt gần, mắt xa, cằm và đỉnh đá hoặc chóp mũ giữa trán. Mắt nhắm và góc ngửa làm mốc khó xác định.

- Thủ Đài Thạch Linh có [sáu mặt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/kiem-dau/mat.png), [số đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/kiem-dau/do.txt) và [bốn khung nối](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/kiem-dau/noi.png). Lấy đà lần 2 lệch −3,4% từ giữa hai mắt đến cằm và −1,9% từ đỉnh đá đến cằm. Tay xa đấm đúng bên, chân trụ đổi vị trí khi đánh. Khi trúng đòn hai mốc lệch −6,9% và −10,5%. Khi gục khoảng cách hai mắt tăng 21%. Còn sửa mắt sáng ở cả hai dáng rồi đo lại.
- Mộng Thủy Quái có [sáu mặt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/moc/mat.png) và [số đo trước chỉnh](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/moc/do.txt). Down ngắn 15,9% từ giữa hai mắt đến cằm và 10% từ mũ đến cằm. [Thử tăng riêng down 14% từ nguồn](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/moc/thu.py), giảm x của attack 10 px để căn giữa hai mắt. [So sáu dáng](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/thu-co/so.png) · [Gục](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/thu-co/down.gif) · [Đánh](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/thu-co/attack.gif) · [Đi](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/thu-co/move.gif). Sáu cụm liền, [lề](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/moc/le.txt) tối thiểu 100 trên ô 816, đọc đủ 9 khung GIF. Theo tỉ lệ mới, hai mốc down ước lệch −4,1% và +2,6%. [Mắt xa còn vệt xanh sáng](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/moc/down.png). Kiểm lại mắt xa, thân và xúc tu lớn hơn khi gục, góc ngửa hurt (mũ đến cằm +10,1%) và khoảng cách mắt attack (−9,3%) trước khi chọn giữa `sau/` và `thu-co/`.

### Cửu Đầu Mãng lần 3

[Prompt 1](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-3/prompt.txt) · [Prompt 2](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-3/prompt-2.txt) · [Bản ghép mí](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-3/hurt-ghep-mi.png) · [Chín vùng mắt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-3/kiem-ghep-chin-mat.png) · [Cỡ game](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-3/kiem-ghep-co-game.png). Dùng `hurt-ghep-mi.png`. Bản vẽ lại toàn ô `lan-3/hurt.png` làm đổi mõm và sừng. Đã dùng [script](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-3/ghep-mi.py) chỉ ghép vùng mắt từ lượt hai vào khung gốc. Đã kiểm lại mắt thứ bảy gần ngực hết sáng xanh, đủ chín đầu, 1.969 pixel đổi màu và kênh alpha trùng gốc. Còn kiểm tương quan cỡ đầu với idle và các đầu chồng ở run, windup.

[GIF ghép mí](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-3/down-ghep-mi.gif) · [Biên bản](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-3/kiem-ghep.txt).

### Thủ Đài Thạch Linh lần 3

[Ảnh mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-3/mau.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-3/prompt.txt) · [Ghép mí](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-3/ghep.py) · [Trước và sau](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-3/mat.png) · [GIF](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-3/guc.gif) · [Đo lại](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-3/do.txt).

Dùng `lan-3/hurt.png` và `lan-3/down.png`. Cả bốn mắt khép, không còn vàng trên nền #152434. Alpha trùng bản gốc, đổi 635 và 685 pixel. Đã đọc ba khung 380, 180, 660 ms và xem ảnh nối. Mốc thủ công trên ô phóng 800 px, quy về PNG gốc, lần lượt là khoảng cách hai mắt, giữa mắt đến cằm, mắt gần đến cằm và đỉnh đá đến cằm. Hurt lệch +8,8%, −6,2%, +1,5%, −10,4%. Down lệch +25,7%, +2,7%, +3,6%, +3,9%. Chưa đạt đồng thời các mốc. Khi so với lần trước cần tính sai số đặt mốc mí khép và góc mặt. Chưa thử nền sáng và trong game.

### Kiểm nối Cửu Đầu Mãng lần 3

[Ba khung từ GIF ghép mí](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-3/noi-109.png) dài 420, 220, 940 ms. Chín mõm tách được khi trúng đòn, cổ vươn cao, chân bên phải ảnh nhấc lên. Còn đo cỡ đầu. Đếm đủ chín mõm ở cả run và windup. Khi sửa ưu tiên tách sừng khỏi mõm kế bên ở hai cặp hàng dưới, đặc biệt cặp trái run (mắt x 262 và 306) và cặp phải windup (x 306 và 367). Không thêm đầu.

### So góc Thủ Đài và mắt Mộng Thủy Quái

[Thủ Đài trên hai nền](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/kiem-goc/so.png) · [Script](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/kiem-goc/so.py) · [Khoảng tỉ lệ](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/kiem-goc/do.txt). Xoay riêng ảnh kiểm 3× để mắt gần cùng vị trí và hai mắt nằm ngang, giữ tỉ lệ. Đứng, trúng và gục có trục mắt lần lượt 13,7°, −26,6° và 55°. Trúng ngửa mặt, gục gần chính diện hơn. Theo mốc lần 3, thu hurt xuống tối đa 96,7% mới đạt khoảng cách mắt nhưng đỉnh đá đến cằm cần ít nhất 106,1%. Với down hai giới hạn là 83,6% và 91,5%. Không có tỉ lệ chung thỏa cả hai. Giữ bản lần 3, nếu sửa hãy khớp góc mặt và vị trí mí, không thu cả đầu. Không thấy quầng màu trên nền kem ở vùng mặt.

[Mộng Thủy Quái hai bản gục](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/kiem-mi/so.png) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/kiem-mi/so.py) · [Kết quả](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/kiem-neo/kiem-mi/do.txt). Cùng tỉ lệ hiển thị, trái là sau, phải là thu-co. Vệt xanh ở mắt xa còn cả hai. Tăng toàn thân từ 444 × 185 lên 507 × 211 khiến diện tích alpha trên 128 tăng 30,2% và xúc tu trái vươn xa hơn. Giữ sau làm mốc thân, thử sửa riêng mặt và mí xa, dùng thu-co so cỡ đầu. Chưa thay sheet.

### Cửu Đầu Mãng lần 4

[Mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-4/mau.png) · [Vị trí](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-4/vi-tri.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-4/prompt.txt) · [Ghép](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-4/xuat.py) · [Chạy](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-4/so-run-fff0da.png) · [Lấy đà](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-4/so-windup-152434.png) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-4/kiem.txt).

Chỉ ghép vùng sừng trái dưới của run và phải dưới của windup. Alpha giữ nguyên. Mỗi dáng thấy chín mõm, các sừng vẫn sát nhau. Theo mắt đến lỗ mũi so với idle, sau khi đặt lại mốc, run lệch trên 5% ở đầu 3–7, windup ở đầu 5. Đầu 5 ngoài cùng bên phải hàng trên lệch nhiều nhất ở cả hai dáng (+16,4% và +8,6%). Xem cả các đầu sát hoặc vượt 5% trong bảng. Đo thêm mốc khác để phân biệt xoay mõm và thay đổi kích thước trước khi chỉnh. Còn đo hurt lần 3.

### Mộng Thủy Quái lần 5

[Mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-5/mau.png) · [Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-5/prompt.txt) · [Nền kem](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-5/so-fff0da.png) · [Nền tối](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-5/so-152434.png) · [GIF](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-5/down-152434.gif) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-5/kiem.txt). Mí xa đã khép, không còn đốm sáng. Đổi 113 điểm RGB, đỉnh độ sáng vùng mắt giảm từ 223,3 xuống 109,1. Giữ alpha, biên dưới y 570 và thân của bản sau. Hai GIF đủ 370, 180, 660 ms. Dùng sheet.png lần 5 cho bước kiểm tiếp. Còn cỡ mặt khi gục và các sai lệch attack, hurt ở trên.

### Mộng Thủy Quái lần 6

[Mẫu gục](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-6/down-ref.png) · [Mẫu đứng](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-6/idle-ref.png) · [Prompt đầu](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-6/prompt.txt) · [Prompt dùng cho bản ghép](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-6/prompt-2.txt) · [So](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-6/so-fff0da.png) · [GIF](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-6/down-152434.gif) · [Mốc](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-6/moc.png) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-6/kiem.txt). Dùng source-2.png ghép vào sheet.png lần 6. Kiểm lại 478 điểm đổi trong ô gục ở cằm, năm ô khác giữ nguyên. Hai mí khép, đáy y 570, hai GIF đọc đủ 370, 180, 660 ms. Giữa mí–cằm từ −15,9% về −4,5%, chóp giáp–cằm từ −10% về +1,8%. Mốc tay sai số khoảng 1 px nên chưa chốt ngưỡng 5%. Thấy mười đầu xúc tu và một cung tím sát mũ đã có ở lần 5. Kiểm lại cung này khi nối tư thế trước khi sửa thêm. Còn attack và hurt.

### Kiểm nối gục Mộng Thủy Quái lần 6

[Nền tối](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-6/kiem-noi/noi-152434.png) · [Nền kem](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-6/kiem-noi/noi-fff0da.png) · [So lần 6 bên trái và lần 5 bên phải ở hàng dưới](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-6/kiem-noi/so-fff0da.png) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-6/kiem-noi/do.txt) · [Script](../../../assets/imagegen/hieu-ung/quai-v4-5/boss4-4/lan-6/kiem-noi/doi-chieu.py). Giải mã hai GIF, đúng 370, 180, 660 ms, biên dưới cả ba ô y 570. Đúng 478 điểm đổi trong hộp x 433–462 y 542–563 ở cằm. Cằm chạm xúc tu trước, vẫn thấy đường viền. Cung tím hẹp nằm giữa hai gờ vàng, cùng hướng với gai giáp ở ô trúng đòn. Đếm được mười đầu xúc tu riêng khi gục. Giữ ô gục lần 6 để thử tiếp, chưa sửa cung tím. Còn sai số mốc tay sát ngưỡng 5%, góc mặt hurt và attack.

### Ba mốc mõm Cửu Đầu Mãng

[Phóng 5×](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/kiem-mom/moc.png) · [Mốc tay](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/kiem-mom/do.py) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/kiem-mom/do.txt). So đầu ngoài cùng bên phải cung trên, theo thứ tự đứng, chạy, lấy đà, trúng đòn. Ba cột là từ giữa mắt đến lỗ mũi, mép trước mõm và nanh trên. Khi chạy, cả ba tăng (+15%, +13,5%, +9%), khi lấy đà tăng (+7,2%, +8,1%, +5,4%). Ưu tiên kiểm chiều dài mõm khi chạy. Khi trúng đòn, lấy đầu ở (339,104) theo vị trí, mõm ngửa lên, mí khép và nanh đổi góc. Ba mốc giảm (−12,6%, −9,8%, −20,6%). Chưa xác nhận cùng cổ khi xoay, không dùng tỉ lệ này để co giãn cả đầu. Sai số đặt từng điểm khoảng 1 px gốc. Còn tám đầu hurt.

### Thủ Đài Thạch Linh lần 4

[Prompt và mẫu](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-4/prompt.txt) · [Prompt thử thêm](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-4/prompt-2.txt) · [Mí trước và sau](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-4/so-fff0da.png) · [Nối](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-4/noi-152434.png) · [Mốc](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-4/moc.png) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-4/kiem-tra.txt). Dùng hurt.png ghép vùng mắt từ ve.png. Bỏ ve-2.png vì mí gần hạ thấp. Hai mí khép, alpha giữ nguyên, đổi 1.271 điểm RGB, đáy y 401. Hai GIF 380, 180, 660 ms. Khoảng cách hai mí và giữa mí đến cằm lần lượt +2,7% và −2,7%. Mí gần–cằm +5,5%, đỉnh đá–cằm −10,4%, sai số khoảng 1 px mỗi mốc. Chưa kết luận cỡ đầu vì ngửa mặt. Dùng chung với down lần 3 để kiểm tiếp. Chưa chạy game.

### Chín mõm khi trúng đòn

[Ảnh đánh dấu](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/kiem-chin-mom/moc.png) · [Số đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/kiem-chin-mom/do.tsv) · [Script](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/kiem-chin-mom/do.py). Theo thứ tự chín mí của `lan-3/ghep-mi.py`, chấm vàng là giữa mí, xanh là lỗ mũi, cam là mép mõm. Đầu 5 và 6 ngắn nhất, từ mí đến mũi 17,74 và 17,67 px. Trung vị chín đầu khi trúng đòn 20,24 px, giảm 10,7% so với đứng. Lúc chạy và lấy đà trung vị chỉ lệch +0,6% và −1,6%. Không đánh đồng số thứ tự giữa các dáng vì các cổ đổi vị trí. Mốc đặt tay sai số khoảng 1 px. Ưu tiên sửa riêng mõm ngoài bên phải cung trên khi chạy, so lại ba mốc trước khi sửa các đầu ngửa.

### Thủ Đài Thạch Linh lần 5

[Prompt đầu](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-5/prompt.txt) · [Prompt dùng ghép](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-5/prompt-2.txt) · [Mí gục](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-5/so-fff0da.png) · [Nối](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-5/noi-152434.png) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-12/lan-5/kiem-tra.txt). Dùng `lan-5/down.png` với `lan-4/hurt.png`. Hai mắt khép, chỉ đổi 550 điểm RGB ở mắt, alpha giữ nguyên. Khoảng cách hai mí −1,1%, trung điểm đến cằm +3,0% so với đứng, trong 5% theo mốc tay, sai số khoảng 1 px. Hai GIF đứng → trúng → gục có thời lượng từng ô 380, 180, 660 ms. Chưa chạy game.

### Cửu Đầu Mãng lần 5

[Prompt](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-5/prompt.txt) · [Trước và sau](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-5/so-fff0da.png) · [Số đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-5/kiem-tra.txt) · [Khử viền](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-5/khu-vien/tach.py) · [Hai nền](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-5/khu-vien/so.png) · [Khung chạy](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-5/khu-vien/run.png). Rút mõm ngoài phải cung trên khi chạy. Ba mốc mắt đến lỗ mũi, mép mõm và nanh trên lệch −1,4%, −2,7% và −0,8% so với đứng, sai số chấm tay khoảng 1 px. Đủ chín đầu. Đã khử sắc tím ở năm điểm alpha 31–60, giữ nguyên alpha. Tiếp nối chạy với đứng và lấy đà, kiểm đầu 3 và 4 khi chạy, so ba mốc trước khi sửa mõm lấy đà. Chưa chạy game.

### Cửu Đầu Mãng lần 6

[Prompt chạy](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-6/prompt-run.txt) · [Prompt lấy đà](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-6/prompt-windup.txt) · [Mốc](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-6/so-moc-152434.png) · [Nối](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-6/noi-fff0da.png) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-6/do.tsv) · [Kiểm](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-6/kiem-tra.txt). Dùng run.png và windup.png lần 6 để kiểm chuỗi dài. Đủ chín đầu trên hai nền. Độ lệch lớn nhất trong ba mốc mắt đến lỗ mũi, mép mõm và nanh trên giảm từ 7,4% xuống 2,2% ở đầu 3 chạy, 11% xuống 4,4% ở đầu 4 chạy và 11,7% xuống 4,7% ở đầu 5 lấy đà. Hai số cuối sát 5%, mốc tay sai số khoảng 1 px. Sừng dưới mõm đầu 4 hơi bậc ở 8×. Đã đọc hai GIF bốn khung, chưa kiểm neo trong game.

### Góc ngửa đầu 5 và 6

[Lưới](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-7/luoi.png) · [Mốc](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-7/moc.png) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-7/do.tsv) · [Script](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-7/so.py). Hàng trên so đứng 4 với trúng 5, dưới so đứng 5 với trúng 6 theo vị trí cung phải. Đây là cặp tham chiếu tạm vì cổ đổi chỗ. Góc mí tới lỗ mũi so ngang giảm từ 32,9° xuống 7,3° và 25° xuống −4,9°. Ba độ dài tới lỗ mũi, mép mõm, nanh trên giảm 24,0%, 14,2%, 31,1% và 12,8%, 13,4%, 21,6%. Chấm tay sai số khoảng 1 px, nanh khó ghép cặp khi há miệng. Chưa sửa hình. So thêm với đầu ngửa 2 và 8 trong cùng dáng để khóa tỉ lệ trước khi vẽ riêng mõm, không phóng cả đầu.

### So hai cặp đầu ngửa

[Mốc](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-7/moc28.png) · [Đo](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-7/do28.tsv) · [Script](../../../assets/imagegen/hieu-ung/quai-v4-5/boss3-3/lan-7/so28.py)

So trúng 5 với 2 và 6 với 8 trên hurt-ghep-mi lần 3. Mắt đến lỗ mũi, mép mõm, nanh trên ngắn hơn lần lượt 15,4%, 14,1%, 10,8% và 20,1%, 19%, 18,3%. Góc chênh 19,8° và 13,3°. Cặp tạm, mốc tay sai số khoảng 1 px. Chưa vẽ sửa. Dùng cùng lưới để đo bản sửa trước khi ghép.
