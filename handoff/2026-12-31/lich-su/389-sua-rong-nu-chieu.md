# Sửa rồng cưỡi, nữ cầm Kiếm và ba chiêu Kiếm · 31/12/2026

**Người nhận: Codex.**
**Trạng thái: Xong.** Đã chuyển kết quả và phần chưa đạt sang [bản 390](390-kiem-rong-nu-chieu-boss.md).

Claude đã kiểm [bản 388](388-kiem-sau-duyet-v4.md). **Mũi tên Cung đạt**, bộ V4 đã duyệt được đưa lên repo. Ba phần còn lại hình vẽ đẹp, lỗi chủ yếu ở khâu ghép và dựng. Chỉ vẽ mới **bốn thân nữ**, còn lại sửa bằng script.

Mỗi phần lưu vào thư mục mới, chép script cũ sang rồi sửa. Đây là lần sửa thứ nhất của cả ba phần. Cùng một lỗi sửa ba lần chưa được thì dừng và ghi rõ.

## 1. Rồng cưỡi · [#63](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/63), chỉ dùng script

Đạt: dáng dài, bốn chân, màu, người ngồi vắt chân đúng lưng, yên nhấp nhô nhẹ. Lưu ở `assets/imagegen/quai/ban-thu/toa-ky-rong-2/`.

| Lỗi | Sửa |
|---|---|
| Cỡ đầu rồng đổi giữa các dáng: dáng 4, 5, 7 nhỏ hơn dáng 0 khoảng 10–12% (ước lượng bằng khớp điểm ảnh, sai số chừng 4%). Mõm nhích tới lui tới 19 px trên ảnh 1840. [Tám đầu](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-5/rong-dau.png) | Theo luật "đầu vẽ một lần": cắt đầu của `rong-0.png` gồm sừng, má vàng, râu, đặt lên cả tám dáng. Mép cắt giấu dưới chùm lông má vàng, bờm phía sau giữ của từng dáng. Xóa đầu cũ bên dưới. Đầu đi theo đường cong đều, nghiêng tối đa 3° |
| Sóng lưng khựng hai lần mỗi vòng. Đỉnh sóng lùi khoảng 150 px mỗi dáng, riêng 1→2 và 7→0 chỉ khoảng 65–100 px | Đổi thời gian giữ dáng 0 đến 7 thành 170, 80, 175, 150, 150, 145, 160, 90 ms |
| Vạt áo trước bị xén chéo mép phải, mất viền vàng, và có đường nối mờ trên đùi xa. [Ảnh phóng to](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-5/rong-vat-ao.png) | Vẽ lại đa giác `mask` trong `ghep.py` đi theo mép ngoài của vạt áo. Lớp sau chỉ gồm chân xa, cho hai lớp chồng nhau 2 px |
| Người cứng như tượng trong khi rồng uốn | Lớp tóc `ru.png` đung đưa ±3°, trễ hơn yên một dáng. Thân và mặt giữ nguyên |

- [ ] Chồng tám đầu lên nhau: cùng cỡ, không thấy mép cắt ở cỡ gấp ba.
- [ ] Vạt áo đủ viền vàng, không đường nối trên đùi.
- [ ] GIF tốc độ thật và ¼, hai hướng, hai nền như bản 1.

## 2. Nữ cầm Kiếm · [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55)

Đạt: năm nhịp thở, chân đứng yên, ngón ôm cán, năm thân chém, thân chạy 0 đến 2, đứng cạnh nam. Lưu ở `assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-2/`, dùng lại chín thân đạt và **vẽ mới bốn thân**.

**Chạy 3, 4, 5.** Tay cầm kiếm vung ra trước ngực, nên kiếm nhảy khoảng 33 px giữa khung 8→9 và 11→6, trông như đâm. Lỗi do yêu cầu trước của Claude chỉ cho đổi bàn tay. Nam đã duyệt giữ tay kiếm sát hông suốt sáu bước, chỉ tay kia vung. [Nữ](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-5/nu-chay.png) · [Nam](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-5/nam-chay.png) · [Hai tay phóng to](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-5/nu-tay.png)

Ảnh 1 là `b7-nu-kiem-1/chay-3.png`, `-4`, `-5`. Ảnh 2 là `b7-nhan-vat-4/manh/chay-3.png`, `-4`, `-5` cùng số. Ảnh 3 là `b7-nu-kiem-1/chay-0.png`.

```text
Image 1 = the exact body to edit: keep the dress, skirt, both legs, boots, lean, colors, line and shading unchanged. Image 2 = arm pose only. Image 3 = how the near arm, wide sleeve and closed fist look on this woman.
Redraw only the two arms of image 1. NEAR arm (her sword arm, on the viewer's side): upper arm down along the ribs, elbow bent, forearm low, closed fist beside the near hip at the same place as in image 2, never in front of the chest or belly. The fist wraps an invisible round handle, back of the hand toward the viewer. FAR arm: swung backward behind the torso with a loosely bent elbow, mostly hidden, only the sleeve and hand visible behind her back as in image 2. The chest, collar, sash bow and jade flower are now fully visible.
Exactly two arms and two boots. Headless, collar to soles, facing SCREEN RIGHT. Transparent background. No head, hair, weapon, ground, shadow or text.
```

**Vận công.** Đang giống thế đứng rồi giơ một tay, kiếm vẫn chúc xuống. Mẫu là kiếm dựng đứng trước thân. [So với mẫu](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-5/nu-van-cong.png). Ảnh 1 là `b7-nu-9/manh/than.png`, ảnh 2 là ô `kiem phai` trong `mau/khung-xuong/van-cong.png`. Khi ghép, kiếm nghiêng khoảng -85°, mũi lên trời, không che mặt.

```text
Image 1 = the exact dress, body size, colors, line and shading to keep: long layered peach robe, embroidered outer panels, full pink underskirt reaching the top of the boots, wide sleeves, coral sash bow with the jade flower, white boots. Image 2 = the pose to follow.
Draw ONE headless body of this young woman gathering spirit energy, three-quarter view facing SCREEN RIGHT, collar to soles, upright and calm, feet close together, knees slightly soft. NEAR hand: closed fist held forward at waist height, clearly in front of the body, gripping an invisible VERTICAL round handle, thumb side up, back of the hand toward the viewer. FAR hand: raised to chest height just behind that handle in a two-finger sword seal, index and middle finger straight up, other fingers folded. Wide sleeves hang and lift slightly at the hems.
Slender feminine shoulders, wrists and hands. Knees and thighs stay covered. Exactly two arms and two boots. Transparent background. No head, hair, weapon, ground, shadow or text.
```

- [ ] Sáu bước chạy: điểm nắm lệch nhau tối đa 5 px ở cỡ 90 px, góc kiếm 16–18°. Tay kia ra trước ở bước 0 đến 2, ra sau ở bước 3 đến 5.
- [ ] Chân, váy của chạy 3 đến 5 không đổi so với bản 1.
- [ ] Tô đen: vận công khác hẳn đứng thở, mũi kiếm cao hơn đỉnh đầu.
- [ ] GIF chạy, và GIF đứng → vận công → đứng, tốc độ thật và ¼, hai hướng.

Đạt mẫu này thì mới làm bảy hệ còn lại.

## 3. Ba chiêu Kiếm · [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110), chỉ dùng script

Đạt: cả ba `art.png`, số lượng, hai bản trái và phải, vòng đỏ. **Giữ nguyên hình, sửa `dong.py`.** Lưu ở `assets/imagegen/hieu-ung/ban-thu/31-chieu-kiem-2/<chiêu>/`. Làm xong Lưu Vân Thứ, tự xem đạt rồi mới làm hai chiêu kia.

Lỗi chung:

- **Không đi ra từ kiếm.** Dùng mũi kiếm thật, tính từ điểm giữa hai chân của người, ở cỡ đang ghép: khung chém 2 (150–190 ms) là `(+71, -79)`, khung chém 3 (190–310 ms) là `(+79, -10)`. Trước 150 ms không có vệt nào ngoài vài sợi gió ngắn **bám dọc lưỡi**.
- **Không thấy lúc chạm.** Khi chạm: mục tiêu giật lùi 8–10 px rồi về trong 120 ms, kèm một chùm 4–6 mảnh gió cắt từ `art.png` của chính chiêu đó, nở ra 120–160 ms, có mảnh sau và mảnh trước mục tiêu. Không vẽ chớp trắng.
- **Tan bằng cách mờ tại chỗ,** thành bóng xám chồng lên đầu thỏ. Đổi thành kéo dài, tách mảnh và bay tiếp theo hướng đang đi, hết trong 160 ms.
- **Màu GIF sai:** thỏ của Lưu Vân ngả đỏ, có mảng đen. Dùng một bảng màu chung lấy mẫu từ nhiều khung, có đủ màu người, thỏ, chiêu và nền.

| Chiêu | Lỗi riêng | Sửa |
|---|---|---|
| Lưu Vân Thứ · [22 khung](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-5/luu-van-thu.png) | 270–420 ms luồng bay ngang ngực trong khi kiếm chúc xuống. Luồng ba chỉ dài 39 px, nhìn như mẩu vụn. Ba luồng rời nhau | Bắt đầu 190 ms tại mũi kiếm, bay lên dần tới ngang thân thỏ. Rộng khoảng 110, 80, 58 px, giữ đúng tỉ lệ ảnh. Mũi luồng sau chạm đuôi luồng trước. Đặt thỏ cách người 320 px ở cả hai khổ để có lúc thấy đủ ba luồng. Ba lần chạm riêng |
| Tật Phong Hoàn · [18 khung](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-5/tat-phong-hoan.png) | Vòng mọc từ trên đầu ở 120–190 ms trong khi kiếm ở phía trước. 390–500 ms che tai và mặt thỏ. Nhìn rõ chỉ khoảng 0,4 giây | Vòng mở từ mũi kiếm ở 190 ms, quét qua trước người, sang trái, ra sau, rồi khép. Thỏ cách người 160 px, chỉ mép vòng chạm thân, mặt thỏ luôn hở. Vòng trọn giữ 330–620 ms, nửa trước độ đậm từ 0,9 |
| Thanh Phong Bất Tuyệt · [26 khung](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-5/thanh-phong-bat-tuyet.png) | Kiếm nhỏ, chìm trên tuyết. 240 ms hiện sẵn ở xa tay. 570 ms trở đi ba kiếm dồn thành búi trên đầu thỏ, một kiếm bay ngang qua thân người | Phóng 1,6 lần, cả vệt dài từ 95 px. Năm kiếm tách lần lượt từ lưỡi, 190–310 ms, tới năm chỗ quanh người ở 380 ms, lượn tới 540 ms. Rồi lao vào thỏ cách nhau 45 ms, năm điểm chạm khác nhau trên thân, chạm xong tan ngay. Đường bay không cắt ngang mặt và ngực người |

- [ ] Khung đầu tiên có chiêu: đầu vệt cách mũi kiếm tối đa 6 px.
- [ ] Xem ở cỡ thật đọc được bốn nhịp tụ, phóng, chạm, tan. Chỉ ra được mốc thời gian của từng nhịp.
- [ ] Có một khung thấy trọn ba luồng, và từ 380 tới 540 ms thấy trọn năm kiếm.
- [ ] Mặt thỏ và vòng đỏ thấy ở mọi khung. Tổng 0,8–1,0 giây, cao tối đa 40% màn hình.
- [ ] Đủ tám GIF mỗi chiêu, thêm một ảnh xếp mọi khung có ghi mốc ms.

## Xong thì

Giao Claude kiểm, ghi rõ phần nào chưa xem được và prompt đã dùng. Chưa kiểm: mọi hình trong game, thay đồ, độ lệch thân 3%. [Các việc kiểm tồn](384-sua-v4-lan-3.md#claude-chưa-kiểm) vẫn giữ. Chưa làm trong lượt này, xem [bảng việc](../../README.md#việc-và-trạng-thái): ảnh phác áo và cánh, bảy hệ của nữ, 26 chiêu còn lại, đứng yên và ba loài cưỡi sau, các nhân vật story khác, đạo cụ rời của ba làng.

## Không được ghi đè

`toa-ky-rong-1/`, `b7-nu-kiem-1/`, `31-chieu-kiem-1/`, `31-kiem-claude-5/`, và [toàn bộ nguồn được bảo vệ ở bản 387](387-sau-duyet-v4.md#không-được-ghi-đè). Không sửa `duyet.md` và `.gitignore`, không commit, không `ship`. Chưa phát hành vào game.
