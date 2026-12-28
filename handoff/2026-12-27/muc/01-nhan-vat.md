# Mục 1 · Người chơi nam, nữ (#54, #55)

**Người nhận: Codex.** Luật chung và prompt: [prompt chuẩn](../../../docs/prompt-imagegen.md). Thư mục lưu nằm dưới `assets/imagegen/`, bản thử mới, không ghi đè.

Prompt: **Người**. Lưu `sheets/characters/ban-thu/`. Mẫu: `v4-nam-4/`.

| Thứ tự | Việc | Số khung |
|---|---|---:|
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
