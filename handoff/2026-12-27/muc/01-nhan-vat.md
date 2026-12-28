# Mục 1 · Người chơi nam, nữ (#54, #55)

**Người nhận: Codex.** Luật chung và prompt: [prompt chuẩn](../../../docs/prompt-imagegen.md). Thư mục lưu nằm dưới `assets/imagegen/`, bản thử mới, không ghi đè.

Prompt: **Người**. Lưu `sheets/characters/ban-thu/`. Mẫu: `v4-nam-4/`.

| Thứ tự | Việc | Số khung |
|---|---|---:|
| 0 | Làm trước: đứng yên và tung chiêu mềm hơn, [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62). Mẫu bước 1 và 2 xong mới sang nữ và các việc dưới | 26 mẫu, đủ bộ 114 |
| 1 | Nam đi hướng phải, `v4-nam-di-4/`, lỗi ở [bản 83](../lich-su/83-claude-sua-quai-5-nam-4.md) | 8 |
| 2 | Nam ba hướng còn lại (đứng 12, đi 24), lỗi ở [bản 79](../lich-su/79-claude-sua-quai-nam-v4.md) | 36 |
| 3 | Nam đánh 6, phép 6, trúng 3, gục 6 | 21 |
| 4 | Nữ, giày trắng: đứng bốn hướng làm chuẩn rồi đủ bộ | 69 |

## Tiến độ #54

- [Hướng phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/right/so-sanh.png) đủ 4 đứng và 8 đi. [Chi tiết 5×](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/right/detail.png), [số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/right/measurements.txt), [nhịp bước](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/right/checks.txt), [GIF](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/right/preview-1.gif). Mỗi nửa chu kỳ có đỉnh đầu y 16, 17, 16, 15 và mép trái đế trụ ở y 104–105 đi từ x 70 qua 64, 58, 52 đến 47. Ngọc x 65–68, y 56,5–58,1. Không còn alpha từ 1 đến 16. Đã xem khung tĩnh, chưa xác nhận cỡ đầu trong 3% hay chuyển động trong game.
- Bộ phải làm trước khi nhận prompt chuẩn mới. Lấy riêng vùng đai khung 5 từ ImageGen, giữ phần còn lại của bản 3, căn tua và chân bằng script. Chân xa dùng mặt nạ tối bám nếp vải. Kiểm lại ở 5×, nếu phải sửa bóng thì dùng prompt Sửa trên từng ô, không tô bằng script. Mẫu và prompt ở cạnh bản thử.
- Lưu ý khi đưa vào game từ bản 83. Tâm chân đứng x khoảng 62,5. Lật quanh x 60 gây lệch khoảng 5 px. Thử vào bước ở walk-2.
- [Hướng trái](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/so-sanh.png) đủ 12 khung, hai lượt ImageGen. Mũi giữ ở x 49, đã đủ ngọc và tua. [Chưa đạt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/notes.txt) vì chân trước 0/4 và 3/7 cùng độ sáng, tay gần 3 chưa vung đủ. Bước 2→3 dài 8,5 px, ngọc 5→6 nhảy 4,1 px. Lượt sau sửa từng ô, giữ neo đầu. Không vẽ lại cả sheet.
- [Hướng xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/down/so-sanh.png) đã có 12 khung sau lượt đầu. Có đổi chân, tay vung đối bên, đủ ngọc và tua. [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/down/checks.txt) cho thấy đầu nhún 3 px, ngọc 5→6 nhảy 3 px. Xem nhịp 3→4 và 7→0 vì chân dẫn vươn sớm.
- Hướng lên chưa có tệp sau khi giao, đã dừng lượt bị treo. Bắt đầu ở `v4-nam-di-4/up/`, tham chiếu `v4-nam-4/up.png` và `v4-nam-di-1/up/`, dựng hình que 4 × 3. Giữ pha chân đi ngang qua, bàn tay phải ở 0–3, bỏ dải trắng thừa dưới đai. Sau đó xử lý các lỗi đã ghi ở ba hướng rồi tiếp các dòng 3 và 4.

### Căn hướng xuống

- [Bản căn lại](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/down/lan-2/so-sanh.png) dùng nguồn và prompt cũ của `down/`. Chạy `cut.py` trong `down/lan-2/` để tái xuất. Giới hạn chiều cao khi thu nhỏ về 89–90 px và làm tròn tâm mặt cùng phía. [Đo lại](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/down/lan-2/checks.txt) được tâm mặt x 60–60,5, đỉnh đầu y 16–18, đế thấp nhất y 105, ngọc 5→6 từ x 67,5 đến 65,5. Đủ 12 PNG không điểm rời và hai GIF 28 khung. [Chi tiết](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/down/lan-2/detail.png) còn bước 3→4 và 7→0 gần lặp. Chưa xác nhận cỡ đầu theo sai số 3% hoặc trượt chân khi chạy game.

### Hướng lên sau hai lượt

- [Bộ hướng lên](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/so-sanh.png) đủ 4 đứng và 8 đi. [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/prompt.txt) dùng hai hình que `guide.png` và `guide-pass.png`. [Khung phóng to](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/detail.png) cho thấy cả hai tay, cần xem mép vải sáng nhọn sát đai ở 0/1/4/5. [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/checks.txt) còn bề ngang đầu 17–19 px, tâm trâm x 59,5–60,5.
- **Chưa đạt** sau hai lượt. Đã thay riêng 2, 3, 6, 7. Ở 2 và 6, hai đế ngang nhau nhưng giống tư thế đứng. Ở 3 và 7, bàn chân nhấc 7 px, cần giảm độ nhấc khi chuyển bước. Đã khử viền hồng nhưng tóc và áo bốn ô mới còn tối và lạnh hơn trên [nền tối](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/edge.png). Lần sau tách từng ô, dùng dáng chân qua nhau với gót nhấc nhẹ, không gửi lại cả bộ. Giữ đủ tay phải 0–3.

### Hướng trái sau hai lần sửa riêng

- [Bộ hướng trái mới](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-2/so-sanh.png) đã thay vùng tay gần khung 3 và bóng chân xa khung 7, căn ngọc ở 5→6 còn lệch 0,1 px ngang và 0,8 px dọc. [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-2/prompt.txt) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-2/checks.txt) · [Chi tiết](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-2/detail.png).
- Chưa đạt vì chân trước 0/4 chưa khác độ sáng, bóng chân xa 3 chưa rõ. Khoảng dịch của đế trụ 2→3 còn 8,5 px. Mũi x 49, đế y 105. Chưa đo trượt thực trong game và chưa xác nhận sai số cỡ đầu 3%. Lần tiếp theo lấy `left/lan-2/` làm gốc, chỉ sửa từng ô lỗi.

### Căn đế trái và kiểm hướng phải

- [Trái lần 3](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-3/so-sanh.png) dùng [script](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-3/cut.py) căn giày trụ 2 và 5 sang phải 1 px từ dưới ống chân. Giữ nguyên từng điểm ảnh tới y 91 và mười khung khác. [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-3/checks.txt) theo tâm khoảng tiếp xúc cho hai nửa bước là 7 / 5,5 / 7,5 / 7 và 5 / 6,5 / 7 / 7,5 px, kể cả 7→0. Xem [chi tiết 5×](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-3/detail.png). Tiếp tục từ đây khi sửa bóng chân xa 0/4 và 3. Dùng [prompt gốc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-2/prompt.txt) và hình que hướng trái.
- Phải đã xem lại tám ô chi tiết 5×. Thấy một ngọc và một tua ở 5, còn nếp tối trên quần ở 3 và 4, chỉ lộ ít vải ở 5 và 7. Không thấy đường cắt ngang rõ. Theo số đo trên, ngọc giữa hai khung liền nhau lệch tối đa 1,5 px ngang, 1,3 px dọc, tính cả nối vòng. Đế trụ lùi 6 / 6 / 6 / 5 px mỗi nửa chu kỳ theo mép trái. Đây là đo trên ảnh tĩnh, chưa kết luận độ trượt trong game.

### Hướng lên sau sửa chân và khớp màu

- [Lần 2](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-2/so-sanh.png) dùng [hai prompt và hình que](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-2/prompt.txt), mỗi lượt một cặp cùng pha. Chỉ ghép từ y 78 trở xuống. Khung 2/6 đổi chân trụ, chênh đế 4 px. Khung 3/7 giảm từ 7 xuống 5 px.
- Tiếp từ [lần 3](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-3/so-sanh.png). [Khớp màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-3/normalize.py) bằng khop-mau.py với 0/1/4/5 làm chuẩn, giữ nguyên alpha. [Trung vị kênh đỏ vùng tóc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-3/tone.txt) tăng từ 53–54 lên 60–62, cùng khoảng với bốn ô chuẩn. [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-3/checks.txt) còn bề ngang đầu 17–19 px tại y 29–37, vượt 3%, tâm trâm x 59,5–60,5. Chưa đạt. Kiểm lại màu, mép vải sát đai và nhịp 3→4, 7→0. Chưa kiểm trong game.

### Bóng chân hướng trái

- Tiếp từ [lần 4](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-4/so-sanh.png). [Prompt từng ô](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-4/prompt.txt) · [Chân 5×](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-4/detail.png) · [Đo sáng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-4/notes.txt). Đã phân biệt chân xa 0, 3, 4, giữ nguyên alpha, mũi và điểm tiếp xúc lần 3. Còn sáng lên ở chân xa 4→5. Bề ngang vùng da mặt 10–11 px, cần đo lại cỡ đầu bằng mốc ổn định hơn để xác nhận ngưỡng 3%.

### Hướng xuống lần 3

- [Đổi bước 3→4 và 7→0](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/down/lan-3/doi-buoc.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/down/lan-3/prompt.txt) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/down/lan-3/checks.txt). Một lượt với hình que, nền #FF00FF. Chỉ thay từ y 94 trong hai ô 3 và 7. Mười ô khác giữ nguyên. Hai chỗ nối đã đổi bên chân trụ, đế y 105 và 101 trước khi đổi, tâm giày dịch ngang tối đa 2 px qua nối.
- [Hai nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/down/lan-3/edge.png). Còn nét nối nhẹ bên trái màn hình trên ống chân ô 7 ở 5×. Đã kiểm 12 PNG và giải mã hai GIF. Chưa xác nhận cỡ đầu 3% và trượt trong game.

### Soát bốn hướng nam

[Nhận xét từng hướng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/kiem-4-huong/notes.md) · [Đế chân 5×](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/kiem-4-huong/transitions.png) · [Đo 48 khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/kiem-4-huong/measurements.txt). Không vẽ mới. Đứng xuống chênh 2 trên 90 px tính cả tóc, vượt ngưỡng 2%. Sửa vệt y 94 ô 7 xuống, quần xa 4→5 trái, vải sát đai 0, 1, 4, 5 lên. Soát thêm ô 7→0 phải gần lặp, ánh tím trâm hướng lên. Chưa chốt cỡ đầu 3% và trượt trong game.

### Hướng xuống lần 4

[Ống chân 5×](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/down/lan-4/ong-chan.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/down/lan-4/prompt.txt) · [Đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/down/lan-4/checks.txt). Đứng cao 89, 89, 90, 89 px tại alpha ≥ 128, đế cùng y 105. Đã dùng ImageGen sửa màu 8 điểm quanh y 94 ô đi 7, alpha giữ nguyên. Vẫn thấy một góc nhỏ trên viền ống chân ở 5×. Đã kiểm 12 PNG và hai GIF. Chưa chốt cỡ đầu và trượt chân. Tiếp chân xa 4→5 hướng trái và vải sát đai hướng lên.

### Chân xa hướng trái lần 5

[Khung 4 và 5 trên hai nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-5/doi-buoc.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-5/prompt.txt) · [Đo sáng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-5/notes.txt) · [Kiểm hình](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/left/lan-5/checks.txt). Một lượt ImageGen với hình que. Ghép nếp vải vào 143 điểm của walk-5, trọng số 183/255. Giữ alpha và 11 ảnh khác. Trung vị độ sáng vùng x 48–51, y 85–88 ở ô 4 là 153, ô 5 từ 216,5 xuống 150. Kết quả check.py trùng lần 4. Đã kiểm 12 PNG không điểm rời và hai GIF đủ 28 khung mỗi tệp. Cần xem chuyển tiếp 5→6 trong game. Tiếp vải sát đai hướng lên ô 0, 1, 4, 5.

### Hướng lên lần 4

[Trước và sau trên hai nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-4/vai-sat-dai.png) · [Prompt và mẫu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-4/prompt.txt) · [Vùng thay](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-4/patch.txt) · [Đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-4/checks.txt). Đã xem lại vải sát đai sau một lượt ImageGen. Bốn ô đi 0, 1, 4, 5 lần lượt đổi 66, 65, 70, 69 điểm trong dải y 74–84. Mũi vải trắng đã hết. Chạy lại script kiểm với lên lần 4, trái lần 5, xuống lần 4 và phải, đủ 48 PNG liền khối và tám GIF đọc được.

Bề ngang đầu tính cả tóc hướng lên còn 17–19 px. Tiếp so hình đầu và trâm 2/3/6/7 với 0/1/4/5, giữ vùng vải đã sửa. [Game main](https://github.com/giathanh/van-hon-van-dao/blob/d976f0d7d5d19fa358dc964212af83cbe773af84/src/client/main.ts#L870-L910) lấy bốn khung theo đồng hồ 120 ms ở nhánh đi thông thường. Bản thử có tám khung đi 80 ms. Chưa có phép đo trượt chân trong game cho nhịp mới.

### Trâm hướng lên lần 5

[Đối chiếu 5×](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-5/doi-chieu-tram.png) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-5/notes.txt) · [Bốn hướng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-5/nhip.png). Khử viền tím bằng despill.py cho 12, 8, 9, 9 điểm ở ô 2, 3, 6, 7. Không vẽ mới. Giữ alpha và vùng từ y 31 xuống. Tóc rộng 17–19 px, trâm 18–20 px. Đã kiểm 12 PNG và hai GIF 28 khung.

Hàng cuối hướng phải, ô 7 → 0 cùng thế chân dang, bàn chân trước hạ xuống. [Tổng chênh lệch RGB](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-5/nhip.txt) vùng x 15–104, y 78–109 trên nền #243040 cao nhất ở 7 → 0 và thấp nhất ở 5 → 6. Không trùng ảnh. Kiểm thời gian tì chân và trượt khi phát 80 ms, chưa đo trong game.

### Chân trụ phải trên nền bản đồ

[Đo dải đế](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/right/kiem-tru/do.txt) · [Hai nền 3×](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/right/kiem-tru/hai-nen.png) · [Bốn hướng trên nền Vạn Tượng Thành](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/kiem-nen/noi.png) · [GIF thường](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/kiem-nen/nen-1.gif) · [GIF chậm](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/kiem-nen/nen-4.gif). Dùng các PNG có sẵn, không vẽ lại. Đã giải mã hai GIF 24 khung, mỗi lượt đứng 1.600 ms, đi hai vòng 640 ms rồi dừng 1.600 ms ở tốc độ thường.

Tâm chân trụ y 104–105 ở 5→6 và 7→0 cùng lùi 6 px. Nếu tiến 6 px mỗi 80 ms thì sai số theo riêng y 105 là ±0,5 px. Ở 0→1, tâm chỉ lùi 2 px khi đổi từ gót sang cả đế, còn phải theo cùng một điểm trên giày. GIF bốn hướng giữ gốc đứng yên để xem viền và nối khung. Chưa xác nhận trượt trong game hay sai số đầu 3%.

### Mẫu đánh nam

[Prompt và ảnh mẫu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/prompt.txt) · [Hình que](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/guide.png) · [Hai nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/hai-nen.png) · [GIF](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/preview.gif) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/kiem-tra.txt). Lượt thử theo chỉ đạo gom loạt trong bàn giao. Chọn đấm tay không hướng phải, chân sau giữ tại x 53,5 và y 105. Sáu PNG 120 × 120, mỗi ô một cụm. GIF 100, 100, 60, 50, 60, 110 ms, tổng 480 ms. Đã xem trên hai nền, thấy trâm, ngọc và tua. Tiếp kiểm bước trước 2→3, tay thu cạnh đai ở 3→4, so cỡ đầu với mẫu đứng và ghép đi → đánh → đứng. Chưa xác nhận ngưỡng 3% hoặc thử trong game. Chưa duyệt.

### Mẫu đánh nam lần 2

[Prompt 1](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-2/prompt.txt) · [Prompt 2](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-2/prompt-2.txt) · [Sáu khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-2/day-thu.png) · [Đi → đánh → đứng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-2/noi-thu-1.gif) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-2/kiem-tra.md). Sửa ô 2 và 4. Chân trước ô 3→4 lùi 0,5 px. Tay thu cạnh đai thấy được. Ô 2→3 hết lùi nhưng mũi tiến 10 px khi đáp, cần xem nhịp và kiểm cỡ đầu ô 2 theo ngưỡng 3%. Sáu PNG 120 × 120 liền khối, bốn GIF nối đủ 16 khung mỗi GIF. Chưa thử trong game.

### Gót chân phải và ba hướng còn lại

[So gót 0→1→2](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/right/kiem-tru/got.png) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/right/kiem-tru/got.txt) · [Trâm và ống chân](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/kiem-nen/chi-tiet/soi.png). Dùng PNG cũ. Mép sau gót ở y 104 với alpha ≥ 128 có x 70 → 64 → 58. Bù 6 px mỗi 80 ms thì cả ba cùng x 70, còn ở y 105 là 70 → 71 → 72. Tâm đế thay đổi do mũi hạ xuống. Gót trong ngưỡng 2 px với tốc độ giả định này.

Hàng trên là hướng lên 0–7. Đầu trâm sáng hơn ở 2, 3, 6, 7. Hàng giữa là hướng xuống 6→7→0. Ống chân ô 7 nối liền, ô 0 lộ mặt đế. Hàng dưới là hướng trái 4→5→6. Quần chân xa bị vạt áo che ở ô 5, còn thấy ủng. Chưa xác nhận cỡ đầu 3% hoặc độ trượt khi chơi.

### Mẫu đánh nam lần 3

[Prompt A](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-3/prompt.txt) · [Prompt B](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-3/prompt-2.txt) · [Đối chiếu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-3/doi-chieu.png) · [Mốc đầu và chân](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-3/kiem-tra.md). Cả hai chưa đạt. A vượt điểm đáp 6 px rồi lùi. B có mũi giày x 87 → 90 → 95 nhưng đáy y 102 → 97 → 103. Ba khoảng cách trên đầu B lệch khoảng +7%, −8%, +11% so với đứng. Góc mặt và sai số chọn mốc ảnh hưởng phép đo. Lần 2 cũng chưa xác nhận được 3%. Giữ lần 2 để kiểm, dùng B so nhịp. Đã giải mã sáu GIF 16 khung mỗi GIF. Lần sau thử lấy riêng chân từ B, so với đầu mẫu đứng trước khi ghép. Không vẽ lại cả người chỉ để sửa chân.

### Mẫu đánh nam lần 4

[So chân đáp](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-4/doi-chieu.png) · [GIF nối](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-4/noi-thu-1.gif) · [Cách ghép và số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-4/kiem-tra.md) · [Prompt B](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-3/prompt-2.txt). Ghép riêng ủng B vào ô 2 lần 2. Mũi tiến x 87 → 91 → 95, đáy y 102 → 100 → 103, tâm đế sau x 53,5 ở y 105. Sáu PNG liền khối, hai GIF đủ 16 khung. Giữ nhịp chân lần 4. Ba mốc mặt ô 2 vẫn lệch +11,2%, −8,0%, +5,2% so với đứng.

### Mẫu đánh nam lần 5

[Cổ và tóc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-5/co-va-toc.png) · [GIF](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-5/noi-thu-1.gif) · [Mốc và nguồn ảnh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-5/kiem-tra.md). Tịnh tiến đầu đứng hướng phải vào sáu ô, ba khoảng cách trên đầu giữ nguyên. Từ y 50 trở xuống trùng lần 4. Sáu PNG liền khối và hai GIF đủ 16 khung. Còn góc tối ở gáy ô 4 và mắt lùi 9 px từ ô 4 về 5. Kiểm riêng nhịp thu người trước khi dùng, tránh dời cả thân làm trượt chân. Chưa xác nhận ngưỡng 3% cho 48 ô đứng và đi.

### Mẫu đánh nam lần 6

[So gáy](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-6/truoc-sau.png) · [GIF nối](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-6/noi-thu-1.gif) · [Số đo và cách ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-6/kiem-tra.md) · [Prompt gốc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-danh-1/lan-6/../prompt.txt). Giữ ô 0–3, dịch riêng đầu ô 4 sang trái 2 px và ô 5 sang phải 1 px. Mắt từ ô 4 qua 5 về đứng đi qua x 78, 72, 66. Ba khoảng cách trên mặt không đổi. Từ y 50 xuống trùng lần 5. Đã xem gáy trên hai nền, sáu PNG liền khối và hai GIF 16 khung. Cần xem nhịp thu đòn trong game.

### Đo vùng đầu và thử ghép hướng lên

[48 ô căn theo đầu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/kiem-dau/dau.png) · [Ước lượng tỉ lệ](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/kiem-dau/ty-le.txt) · [Tách ngang và dọc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/kiem-dau/hai-truc.txt). So với idle-0 cùng hướng bằng cách khớp độ sáng và alpha ở hai vùng y 13–36 và 15–35. Cả hai phép khớp cùng báo chênh trên 3% ở mười ô gồm lên đi 2, 3, 6, 7, trái đi 3, 5, phải đứng 3 và đi 1, 2, 5. Đây là dấu hiệu để kiểm, có ảnh hưởng của góc mặt, tóc và trâm. Hướng xuống đi 2, 4 còn lệch ngang khoảng 3,4 px so với đứng.

[Hướng lên lần 6](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-6/gay.png) · [GIF](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-6/preview-1.gif) · [Đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-6/do.txt) · [Prompt nguồn](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/up/lan-5/prompt.txt). Ghép phần trên từ idle-0 lần 5 đến trước hàng 36 hoặc 37, không đổi thân chân. Cả 12 PNG liền khối, cao 90–91 px, trâm và búi trùng nhau. Hai GIF 28 khung. Giữ cả lần 5 để so độ tự nhiên vì lần 6 khóa đầu, còn vệt tối ngang chỗ nối tóc ở bước 2 và 6. Chưa chốt dùng lần 6.

### Nam thi pháp lần 1

[Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-phep-1/prompt.txt) · [Hai nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-phep-1/doi-chieu.png) · [GIF nối](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-phep-1/noi-1.gif) · [Mốc mặt và chân](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-phep-1/kiem-tra.md) · [Sheet ô 128](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-phep-1/sheet-128.png). Sáu tư thế hướng phải. Đã ghép đầu đứng dịch xuống 1 px, giữ cỡ theo ba mốc. Hai chân trụ lệch 0–1 px trong đoạn thi pháp. Đã kiểm sáu PNG liền khối và hai GIF 16 khung. Khung 120 px có lề dưới 13 px. Bản sheet 128 thêm 4 px trong suốt quanh từng ô, lề dưới thành 17 px, cắt lại vùng giữa trùng bản 120. Chưa xem chuyển từ đứng sang thế hai chân mở rộng trong game. Tiếp ba khung trúng đòn.

### Nam trúng đòn lần 1

[Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/prompt.txt) · [Sửa ô hồi](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/prompt-hoi-2.txt) · [Hai nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/doi-chieu.png) · [Nối đứng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/noi-khung.png) · [GIF](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/noi-1.gif) · [Đo và nguồn](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/kiem-tra.md). Ba khung ngửa đầu, khuỵu và hồi có đế ủng gần lệch tối đa 1 px so với đứng. Hai GIF đủ năm khung. Mốc tai đến mũi ước 10,9 và 9,5 px ở hai ô đầu so với 10,2 px khi đứng, vượt 3%. Kiểm lại bằng mốc thứ hai trước khi sửa. Mắt ô hồi lệch phải vài px, ủng xa khuất. Giữ sheet ô 128 có lề dưới 17–18 px. Chưa thử game.

### Nam gục lần 1

[Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/prompt.txt) · [Sửa nền và ngọc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/prompt-2.txt) · [Hai nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/doi-chieu.png) · [Nối đứng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/noi.png) · [GIF](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/noi-1.gif) · [Sheet 128](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/sheet-128.png) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/kiem.txt) · [Script](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/xuat.py)

Hai lượt ImageGen. Nguồn đầu có quầng và hai ngọc ở ô chống tay. Dùng source-2.png nền #FF00FF, mỗi ô thấy một ngọc và một tua, tay xa khuất lúc nằm. Sáu PNG 120 liền khối, đáy y 105, lề sheet 128 ít nhất 18 px. Tại y 104, mép trái vùng tiếp xúc x 57 khi đứng và ở ô 0, 1. Hai GIF bảy khung gồm đứng và sáu ô gục, nhịp thử, chỉ lặp để xem lại.

Chưa đạt kiểm cỡ đầu. Chọn mốc tai và mũi bằng mắt trên nguồn rồi tính theo tỉ lệ 0,184. So với 10,2 px khi đứng, ô 0–5 lần lượt lệch −3,3%, −3,2%, −2,4%, −3,3%, −5,1%, −4,8%. Đo thêm mốc thứ hai vì mặt xoay dần. Xem lại tay gần từ chống sang duỗi ở 4→5 và khoảng hở dưới má ở ô cuối. Chưa chạy game.

### Đo hai mốc mặt và sửa tay khi gục

[Ảnh mốc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/kiem-moc/moc.png) · [Script đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/kiem-moc/do.py) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/kiem-moc/do.txt). Thứ tự đứng, trúng 0–2 rồi gục 0–5. Chấm cách nhau 1 px ở cỡ game. Chọn bằng mắt trên nguồn phóng theo tỉ lệ xuất, lấy vành ngoài tai (vàng) đến mũi (xanh lam) và cằm (xanh lá). Đo lại cả dáng đứng theo cùng cách, được 10,67 và 9,88 px. Không trộn với mốc tai cũ 10,2 px. Trúng 0 lệch +17,7% và +23,5%, cần ưu tiên sửa. Trúng 1 và 2 cùng vượt 3% theo hai mốc nhưng sát ngưỡng ở cằm. Gục 4 và 5 lệch −10,3% và −12% ở cằm, mũi trong ngưỡng. Mặt cúi và xoay nên chưa thể kết luận phải thu phóng toàn đầu. Gục 1–3 có một trong hai mốc ngoài ngưỡng.

[Tham chiếu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/kiem-moc/tay.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/kiem-moc/prompt.txt) · [Nguồn](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/kiem-moc/source.png) · [Xuất](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/kiem-moc/xuat.py) · [Kiểm](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/kiem-moc/kiem.txt) · [Gục 4, 5 cũ, 5 mới](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/kiem-moc/so.png) · [Sheet](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/kiem-moc/sheet-128.png) · [GIF](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-guc-1/kiem-moc/noi-1.gif). Một lượt ImageGen nền #FF00FF. Bàn tay gần giữ hướng về trước, tay xa khuất, một ngọc và một tua. Má ở trên đáy bàn tay khoảng 2 px theo nguồn, trước là 3 px ở PNG. Một cụm alpha, lề dưới ô 128 là 18 px. Hai GIF đủ bảy khung. Mốc tai–mũi mới 10,42 px, tai–cằm 8,33 px (−15,7%). Chưa đạt. Giữ cả hai bản, thử cho má tựa tay và giữ chiều dài hàm ở lần sau.

### Nối bước với thi pháp

[Đế 5×](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-phep-1/kiem-noi/de.png) · [Đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-phep-1/kiem-noi/do.py) · [Kết quả](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-phep-1/kiem-noi/do.txt) · [Qua walk-0](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-phep-1/kiem-noi/noi.gif) · [Qua walk-4](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-phep-1/kiem-noi/noi-4.gif) · [Chỗ nối qua walk-4](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-phep-1/kiem-noi/noi-4.png).

Tại y 100–106, alpha ≥128, đứng có một vùng x 57–68. Sáu ô phép đều x 42–55 và 71–84. Nối thẳng cast-5 → đứng làm cả hai chân thu cùng lúc. Thử vào bước 2 hoặc 6, đi đến 0 hoặc 4 rồi thi pháp, về đứng qua 3 → 2. Đọc đủ 16 khung mỗi GIF, nhịp thử. Ưu tiên xem bản qua 4 vì tay đang phía trước, còn ở 0 tay vung ra sau. Khi thu chân qua 3 vẫn thấy bước dài và tay hạ nhanh. Cần thử riêng một tư thế thu chân, giữ một chân trụ. Chưa xác nhận chuyển động trong game.

### Trúng 0 lần 2

[Mẫu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/lan-2/ref-hurt.png) · [Prompt 1](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/lan-2/prompt.txt) · [Prompt 2](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/lan-2/prompt-2.txt) · [Prompt 3](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/lan-2/prompt-3.txt) · [Xuất](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/lan-2/xuat.py) · [Đo 1](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/lan-2/kiem-1.txt) · [Đo 2](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/lan-2/kiem-2.txt) · [Đo 3](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/lan-2/kiem-3.txt).

Ba lần sửa hurt-0. Lần đầu nền trong suốt có quầng, mặt lệch +8% và +14,9%. [Lần hai](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/lan-2/doi-chieu.png) dùng nền #FF00FF, lệch −3,1% và +4,3%. Lần ba sửa tiếp cằm trên nền đó, [mốc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/lan-2/moc-3.png) tai–mũi 10,24 px (−4%), tai–cằm 10,09 px (+2,1%). [Hai nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/lan-2/thu-3/doi-chieu.png) · [Nối đứng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-trung-1/lan-2/thu-3/noi-1.gif). Đế x 58–69 tại y 105, dư 1 px bên phải. Một cụm alpha, lề ô 128 tối thiểu 18 px, hai GIF đủ 5 khung. Chưa đạt đồng thời hai mốc ±3%. Chưa chạy game. Chờ chủ dự án quyết định riêng khung này.

### Kiểm ổn định 69 khung nam

[Toàn bộ khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-kiem-69/69.png) · [Chuỗi đánh, phép, trúng, gục](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-kiem-69/chuoi.gif) · [Danh sách nguồn và phép đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-kiem-69/kiem.csv) · [Kết quả](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-kiem-69/kiem.txt) · [Script](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-kiem-69/kiem.py). Chạy `uv run --with pillow --with scipy python kiem.py` trong thư mục kiểm. Bản ghép dùng gục 5 gốc và trúng 0 bản 3. GIF hai nền gồm 25 khung ở nhịp thử, lặp sau khi gục để xem lại.

Tạm ổn để chuyển sang mẫu nữ. Tất cả PNG 120 × 120 có một cụm alpha và lề thấp nhất 13 px. Ở alpha ≥128, 67/69 khung có đáy y 105, đi lên ô 4 ở y 106 và gục 5 ở y 104. 16 dáng đứng cao 89–91 px, cùng đáy y 105, trong từng hướng chênh tối đa 1 px. Tâm vùng chạm đất khi đứng phải, trúng 0, 1, 2 lần lượt x 62,5 → 63,5 → 63 → 63. Đọc hai GIF trúng đòn, khung đầu và cuối giống từng pixel ở cả hai tốc độ. Giữ `v4-nam-trung-1/lan-2/thu-3/hurt-0.png` để kiểm tiếp, sai lệch tai–mũi 0,43 px vẫn vượt 3%. Chưa duyệt phát hành, chưa thử trong game. Còn các mốc mặt, bước và chỗ nối đã nêu trên.

### Mẫu nữ giày trắng

[#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55) · [Mẫu nhận diện](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-dung-1/mau.png) · [Prompt đầu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-dung-1/prompt.txt) · [Prompt chỉnh hoa](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-dung-1/prompt-2.txt) · [Hai nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-dung-1/lan-2/so-sanh-3x.png) · [Sheet](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-dung-1/lan-2/sheet-128.png) · [Kích thước](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-dung-1/lan-2/kiem-tra.txt) · [Ảnh mốc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-dung-1/lan-2/moc-cham.png) · [Đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-dung-1/lan-2/do-dau.txt).

Hai lượt ImageGen nền trong suốt. Lần đầu chỉ sai phía hoa khi nhìn ngang do chỉ dẫn góc nghiêng ngược. Dùng lần 2, hoa bên phải của nhân vật hiện ở hướng phải, khuất ở hướng trái. Bốn hướng xuống, phải, trái, lên đều giày trắng, cao 91 px cùng tỉ lệ, y 105, một cụm alpha, lề ô 128 tối thiểu 18 px. Lề nguồn 6,4%. Chiều dọc búi tóc đến cằm 16,88 px phía trước, 15,53 px bên phải và 15,70 px bên trái, lệch −8% và −7%. Sau lưng không thấy cằm. Chưa đạt đồng thời mốc 3%. Đo thêm mắt–cằm, phân biệt độ cao búi và chiều dài mặt trước khi sửa, giữ đúng hoa. Kiểm tua thắt lưng sau lưng rồi mới triển khai đủ 69 khung.

### Nữ đứng lần 3

[Prompt đầu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-dung-1/lan-3/prompt.txt) · [Prompt tiếp](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-dung-1/lan-3/thu-2/prompt.txt) · [Hai nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-dung-1/lan-3/thu-2/so-sanh-3x.png) · [Sheet](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-dung-1/lan-3/thu-2/sheet-128.png) · [Mốc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-dung-1/lan-3/moc-cham-thu-2.png) · [Đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-dung-1/lan-3/do-moc.txt) · [Kích thước](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-dung-1/lan-3/thu-2/kiem-tra.txt). Giữ lan-3/thu-2/ để thử chuyển động. Bốn hướng cao 91 px, đáy y 105, một cụm alpha mỗi hình. Giày trắng ngà, hoa bên phải cơ thể, tua vàng sau lưng khớp mẫu. Hai góc nghiêng so với chính diện lệch tối đa 1,43% mắt–cằm và 2,76% búi–cằm theo mốc tay, sai số khoảng 1 px nguồn mỗi mốc. Sau lưng không thấy cằm. Búi trước cao hơn lần 2, lề nguồn 2,9%, lề ô 128 tối thiểu 18 px. Tiếp đứng và đi phải, lấy right.png làm mốc, dựng hình que theo prompt chuẩn cho 8 bước. Kiểm chân trụ x 58–66, chuyển động tóc và tỉ lệ mặt trước khi nhân rộng.

### Nữ đi phải lần 2

[Mẫu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/reference.png) · [Hình que](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/guide.png) · [Prompt đứng và đi](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/prompt.txt) · [Prompt đi lần 2](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-2/prompt.txt) · [Sheet](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-2/sheet-128.png) · [Hai nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-2/so-sanh-3x.png) · [GIF nối](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-2/noi-120-152434.gif) · [Mốc mặt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-2/do-mat.tsv) · [Kiểm](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-2/kiem-tra.txt).

Dùng bốn ô đứng lần đầu và tám ô đi lần 2 trong `right/lan-2/`. Lần 2 đã đổi chân gần và xa, tay vung đối nhau. Hoa, hai dải, tua và giày trắng ngà giữ qua 12 ô. Cao 91 px, đáy y 105, lề ô 128 tối thiểu 18 px, lề nguồn dọc chỉ 3,3–5,4%. Mắt–cằm lệch tới +4,63%, búi–cằm +2,14%, sai số 1–2 px nguồn. Đã đọc bốn GIF 29 khung. Chưa chạy game.

Chưa đạt. Đứng phủ x 52–64 hoặc 53–64 so với mẫu 58–66. Chân trụ lùi không đều, walk-2 và 6 chân vung còn ở sau, walk-4 gót trước chưa chạm đất. Lần tới dùng hình que mới, đánh dấu gót chịu lực và chân qua hông ở từng ô, giữ mốc mũi x 67. Không dịch cả người để bù chân. Đo lại mặt trong 3% trước khi nhân sang các hướng khác.

### Nữ đi phải lần 3

[Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-3/prompt.txt) · [Hình que](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-3/guide.png) · [Sheet](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-3/sheet-128.png) · [Nối](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-3/noi-120-152434.gif) · [Mốc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-3/do-mat.tsv) · [Kiểm](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-3/kiem-tra.txt) · [Prompt thử hạ chân](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-3/thu-2/prompt.txt) · [Bản hạ chân](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-3/thu-2/sheet-128.png).

Giữ bản đầu lần 3. Walk-2 và 6 đã đưa đúng chân qua hông nhưng đế còn cao 10 px. Walk-4 gót xa y104, mũi sau y105, tay gần còn dưới vai. Bản hạ chân làm hai ô 2 và 6 trùng bên. Bốn GIF đọc đủ 29 khung. Chưa đạt do chân trụ lùi không đều tới 5,3 px, đứng x52–64 hoặc 53–64 so với mẫu 58–66. Mắt–cằm lệch tới +4,33%, búi–cằm +6,32%. Lề nguồn trên khoảng 10%. Thử sửa riêng phần dưới váy từng ô 2 và 6, giữ phân biệt giày gần sáng và xa tối. Kiểm chân trụ 2 px, mốc mặt 3% và nối đứng trước khi chuyển hướng.

### Nữ đi phải lần 4

[Prompt và mẫu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-4/prompt.txt) · [Hai ô](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-4/hai-khung-152434.png) · [Sheet](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-4/sheet-128.png) · [Nối](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-4/noi-120-fff0da.gif) · [Chân](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-4/do-chan.tsv) · [Mặt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-4/do-mat.tsv) · [Kiểm](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-4/kiem-tra.txt). Walk-2 và 6 đổi đúng giày sáng gần, tối xa. Cả hai đế vung ở y102, cách trụ y105 đúng 3 px. Giữ làm mẫu chân. Trụ lùi lệch đều tối đa 6,67 px, nối đứng x52–64 hoặc 53–64 so mẫu 58–66. Bản vẽ cả ô lệch mắt–cằm tới +7,41%, búi–cằm +8%. Chưa đạt ngưỡng 2 px và 3%. Đã đọc đủ bốn GIF 29 khung.

Ưu tiên [bản ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-4/ghep/sheet-128.png) và [GIF](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-4/ghep/noi-120-152434.gif). Đã kiểm y0–61 giống từng điểm ảnh với lần 3 và y79 trở xuống giữ chân mới. Mốc mặt lần 3 vẫn lệch tới 4,33% và 6,32%.

### Nữ đi phải lần 5

[Hình que](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-5/guide.png) · [Ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-5/ghep.py) · [Sheet](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-5/sheet-128.png) · [Chân](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-5/chan-152434.png) · [Nối](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-5/noi-fff0da.gif) · [Biên alpha](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-5/do.txt). Căn riêng giày trụ trên bản ghép lần 4, không vẽ lại. Dời x lần lượt +4, +6, +4, +7 px ở ô 1, 2, 5, 6. Theo mốc gót lần 4, hai dãy là 73–61–52–41 và 76–61–49–35. Sai số lớn nhất so nội suy hai đầu 1,33 px. Đây là nhịp nội bộ từng nửa vòng. Ô 4 trụ xa chỉ tới y104, y105 là mũi sau. Giữ chênh y 3 px ô 2 và 6. Đã đọc hai GIF 29 khung. Cần kiểm mép váy trên cổ giày 1 và 5, nối đứng, chuyển trụ 3→4 và 7→0. Đầu giữ nguyên nên mốc lần 3 còn lệch 4,33% và 6,32%.

### Nữ đi phải lần 6

[Ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-6/ghep.py) · [Sheet](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-6/sheet-128.png) · [Nối](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-6/noi-152434.gif) · [Soi](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-6/chan-fff0da.png) · [Đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nu-di-1/right/lan-6/do.txt)

Ghép từ lần 5, không gọi vẽ. Vùng x40–79 y10–38 cả 12 ô giống từng pixel với v4-nu-dung-1/lan-3/thu-2/right.png, gồm cả búi, mắt và cằm. Gót xa walk-4 xuống 1 px tới y105. Bốn ô đứng ở y105 từ x58 tới 66. Trong do.txt hàng 0–3 là đứng, 4–11 là đi. Không đổi giày bước 2 và 6, giữ khoảng hở 3 px. Đọc đủ hai GIF 29 khung. Còn kiểm đường ghép tóc y39, cổ chân đứng y98, trụ khi chuyển 3→4, 7→0 và đứng→0. Đầu tĩnh cả vòng.
