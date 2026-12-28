# Mục 2 · Quái, boss, linh thú (#36)

**Người nhận: Codex.** Luật chung và prompt: [prompt chuẩn](../../../docs/prompt-imagegen.md). Thư mục lưu nằm dưới `assets/imagegen/`, bản thử mới, không ghi đè.

Prompt: **Thú, quái, boss**. Danh sách con theo [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36). Nét theo Sa Hạt.

| Thứ tự | Việc | Số hình |
|---|---|---:|
| 1 | Ba quái thử `hieu-ung/quai-v4-5/`, bảng lỗi ở [bản 83](../lich-su/83-claude-sua-quai-5-nam-4.md) | 18 |
| 2 | 29 con đủ sáu tư thế và Linh Hồ đủ sáu | 180 |
| 3 | 11 boss đi 4, đánh 3; 21 quái thường thêm 1 khung đi | 76 |
| 4 | Linh thú trang trí game đang dùng (khóa `beast*` trong `src/client`), hết chibi | 30 |

Không lặp lỗi cũ: vũng tím dưới `mob4-volcano-11, -13`, đáy phẳng và viền hồng `-2, -3`, mảnh rời `mob3-forest-2`.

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
