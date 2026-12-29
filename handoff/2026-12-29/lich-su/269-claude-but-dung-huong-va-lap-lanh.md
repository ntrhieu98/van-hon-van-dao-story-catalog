# Bút đúng hướng, vũ khí to hơn và lấp lánh · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án xem [bản 268](268-claude-duyet-but-va-hai-ao.md) và trả lời: "Chưa ổn, bút phải hướng theo chiều tương ứng chứ. Làm vũ khí to lên chút, với cho hiệu ứng VFX cho lấp lánh". Xem ảnh phác xong, chủ dự án chọn: **tay phía sau cầm Bút**, **cả bảy món to thêm 15%**, **vũ khí luôn lấp lánh**, kể cả khi đứng yên.

Lượt này chỉ làm **Áo vải**, đủ bảy món. Claude kiểm đạt rồi mới giao hai áo còn lại. Issue: [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91).

## Ảnh phác

Thư mục trong bài nằm ở `assets/imagegen/sheets/characters/ban-thu/`. Phác chỉ để căn vị trí và cỡ, không nộp.

- [Hướng Bút](../../../assets/imagegen/sheets/characters/ban-thu/b6-but-29-phac-2/phac.png): cột 1 là bản bị chê, **cột 4 là bản được chọn**. [Ảnh mẫu của chủ dự án](../../../assets/imagegen/sheets/characters/ban-thu/b6-but-29-phac/mau-chu-du-an.jpg) nhìn sang phải, nhân vật của mình nhìn sang trái, nên phải **lật gương cả thế cầm**.
- [Bảy món, trên là cũ, dưới là to thêm 15%](../../../assets/imagegen/sheets/characters/ban-thu/b6-but-29-phac-2/bay-mon.png), thử trên Bạch Vân Bào.
- [Nhịp lấp lánh, phóng 3 lần](../../../assets/imagegen/sheets/characters/ban-thu/b6-but-29-phac-2/lap-lanh-3x.gif) · [cỡ trong game](../../../assets/imagegen/sheets/characters/ban-thu/b6-but-29-phac-2/lap-lanh-90.gif): cột 2 là thế được chọn.
- Script và số ghép: [phac.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-but-29-phac-2/phac.py) · [bay-mon.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-but-29-phac-2/bay-mon.py).

## Khung ảnh

Thương và Trượng to lên sẽ vượt mép trên. Mọi lớp của bản mới dùng khung **900 × 1240**: thêm 120 hàng trong suốt ở trên, người giữ nguyên cỡ và chỗ đứng. Các tọa độ dưới đây ghi theo khung cũ 900 × 1120, sang khung mới thì cộng 120 vào y.

## 1. Bút

| Phần | Số |
|---|---|
| Hướng | Nghiêng 31° so với phương đứng. **Ngòi ở dưới bên trái**, phía mặt đang nhìn. Đuôi ở trên bên phải |
| Cỡ | Dài 690 px, cán rộng khoảng 23 px |
| Điểm nắm | 0,51 tính từ ngòi, trong lòng **bàn tay bên phải ảnh** (tay trái nhân vật) |
| Tâm tay | Áo vải khoảng (628, 598). Khi tới hai áo kia: Bạch Vân Bào (646, 598), Tử Vân Bào (640, 595). Bút dịch theo tay, không đổi cỡ và góc |
| Thứ tự lớp | Tóc và thân, rồi bút, rồi cẳng tay, ống tay và bàn tay cầm. Bút trước vạt áo và tóc, sau cẳng tay |

- **Bàn tay cầm:** lật ngang `but-hand` của `b6-ao-vai-29-12` rồi khớp vào cổ tay trái, ngón cái quay vào trong thân. Hướng sáng phải là trên bên trái như cả người: chỉnh sáng tối sau khi lật. Lật mà vẫn lệch sáng hoặc lệch nét thì mới vẽ lại bằng prompt dưới.
- **Bàn tay trái buông cũ** nằm liền trong `base`. Tách ra thành lớp riêng và lấp phần vạt áo phía sau, không để thấy hai bàn tay chồng nhau.
- **Tay phải** buông tự nhiên, dùng nguyên `tay-khong-arm`.
- **Cây bút:** xoay và thu từ `but-src` đứng thẳng, không lật ảnh đã nghiêng, để sáng không bị ngược.

```text
Transparent PNG sprite part. Draw ONE isolated LEFT hand with a short stub of bare wrist, hanging straight down at the
side and loosely holding a thick round staff-like shaft. It is the mirror image of the hand in reference one.
The back of the hand faces the viewer, thumb toward the viewer's LEFT. The shaft runs diagonally from the upper RIGHT,
passes BEHIND the wrist, goes through the palm and comes out at the lower LEFT below the thumb, 31 degrees from vertical.
The four fingers wrap around the far side of the shaft and their tips curl back under it. The thumb closes over the near
side and rests along the shaft. Relaxed grip, not a clenched fist, no gap between the fingers and the shaft.
Exactly five fingers, natural knuckles. Light comes from the upper LEFT, as in reference two.
Match reference two exactly: hand size, skin color, line width, dark outline, painted shading.
Draw the shaft as a plain flat magenta cylinder so it can be removed later. Clean smooth antialiased silhouette.
No sleeve, no bracer, no body, no glow, no shadow, no text.
```

Ảnh 1 là [bàn tay đang dùng](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-12/but-hand.png), ảnh 2 là [Áo vải tay không](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-12/tay-khong-b6.png).

## 2. Sáu món còn lại to thêm 15%

Phóng đều 1,15 lần quanh điểm nắm, từ ảnh nguồn lớn nhất còn giữ. Phóng từ lớp đã thu nhỏ mà mờ hơn nét người thì vẽ lại cây vũ khí bằng ImageGen, đúng kiểu cũ. Người, tay và thế cầm giữ nguyên.

| Món | Riêng |
|---|---|
| Kiếm | Mũi xuống khoảng y 1044, còn cách đất |
| Đao | Phóng đúng góc cũ thì mũi chạm đất (y 1088, đế giày y 1085). Xoay thêm khoảng 6° cho mũi ra xa chân, cả nắm tay xoay theo, mũi không thấp hơn y 1062 |
| Thương | Đẩy lên 105 px cho đuôi ở y 1070. Đỉnh ở khoảng y −49 |
| Trượng | Đẩy lên 23 px cho đuôi ở y 1070. Đỉnh ở khoảng y −11 |
| Cung | Tay vẫn đúng giữa cung, hai đầu cách tâm tay chênh tối đa 3%. Dây không chạm mặt và tóc |
| Quạt | Không che mặt. Tay cầm ở chốt quạt |

Cán to hơn 15% nên xem lại từng nắm tay: ngón phải ôm hết cán, không để cán tràn qua ngón. Hở hoặc tràn thì chỉnh lớp ngón, không bóp méo cán.

## 3. Lấp lánh

Theo luật [lấp lánh, không lóe rồi mờ](../../2026-12-27/hieu-ung-chieu.md#phong-cách) và [bảng chất liệu](../../2026-12-27/hieu-ung-chieu.md#chất-liệu-lấp-lánh). Đây là lớp riêng, **không vẽ chết vào vũ khí**, để game bật tắt được và dùng chung cho ba áo. Làm bằng script, không gọi ImageGen.

- Vòng lặp 16 khung, 80 ms mỗi khung, khung cuối nối liền khung đầu.
- **Vệt sáng** mảnh chạy từ đuôi tới mũi trong 10 khung đầu, chỉ nằm trên vũ khí, không tràn lên tay và áo.
- **Đốm sao** bốn cánh, tâm sáng, cánh thuôn nhọn. Cùng lúc có 1–3 đốm, mỗi đốm sống 4 khung rồi hiện ở chỗ khác.
- **Bụi nhỏ** 6–12 hạt bay chậm khỏi đầu vũ khí, đúng màu chất liệu.
- **Còn thấy ở 90 px:** đốm sao rộng 5–7 px, vẽ lại ở cỡ thật chứ không thu nhỏ. Bản phác ở cỡ này còn là dấu cộng thô, cần tâm đậm và cánh nhạt dần.
- Trắng tinh dưới 15% diện tích hiệu ứng. Không quầng trắng trùm vũ khí. Không đốm nào nằm trên mặt.

| Món | Vệt và đốm | Bụi |
|---|---|---|
| Kiếm | Ánh bạc và băng xanh dọc lưỡi | Vụn băng |
| Đao | Vàng nóng chảy dọc sống đao | Vảy vàng, tàn lửa |
| Trượng | Giọt sương ngọc ở trăng khuyết và viên đá | Hạt châu nhỏ |
| Cung | Ánh ngọc dọc hai cánh cung | Đom đóm |
| Quạt | Xà cừ lướt theo nan quạt | Vảy xà cừ |
| Thương | Tím thủy tinh ở mũi, một tia điện mảnh | Mảnh tím |
| Bút | Ánh sao ở cán và đai vàng | Bụi mực rắc vàng lá từ ngòi |

## Cách làm

1. Lưu vào `b6-ao-vai-29-13/`. Bộ này chưa có tệp nào.
2. Làm Bút trước, đủ thế cầm và lấp lánh. Tự xem đạt rồi mới làm sáu món. Các món độc lập nên lúc đó chia được cho `ve_hinh` theo mục "Chia việc cho subagent" trong AGENTS.md.
3. Mỗi món có `<món>-base`, `-back`, `-weapon`, `-front`, `-b6` khi cần, và thư mục `lap-lanh/<món>/01.png` tới `16.png`.

## Tiêu chí hoàn thành

- [ ] Đặt cạnh ảnh mẫu lật gương: Bút cùng hướng, cùng tay, nắm giữa cán. **Ngòi chỉ về phía mặt nhìn.**
- [ ] Bàn tay cầm Bút đủ năm ngón, là tay trái, ôm vòng cán, sáng từ trên bên trái. Cổ tay liền, không sót bàn tay cũ, không thủng vạt áo.
- [ ] Bảy món dài đúng 1,15 lần bản cũ, sai tối đa 1%. Nét vũ khí không mờ hơn nét người.
- [ ] Không món nào bị cắt ở mép khung, chạm đất, che mặt hay tràn khỏi nắm tay.
- [ ] Ghép các lớp ra đúng `-b6`. Vùng người ngoài tay và vũ khí trùng từng pixel bản 29-12, lệch đúng 120 hàng.
- [ ] Lấp lánh thấy rõ ở 90 px trên cát và đá, đổi chỗ mỗi nhịp, nối vòng không giật.
- [ ] Có: ảnh mẫu lật gương cạnh Bút mới; bảy món cũ và mới cạnh nhau; cận tay 7 lần trên nền sáng và tối; GIF tốc độ thật và chậm ¼ của bảy món ở 90 px và phóng 3 lần; prompt đã dùng.

Xong thì giao Claude kiểm.

## Claude đã kiểm và chưa kiểm

- **Đã kiểm:** vị trí và cỡ bằng bản phác. Hai lỗi ghép vai và cổ tay của Bút cũ đã hết, giữ cách chia lớp đó cho các món khác. Lần trước Claude bỏ sót việc ngòi chỉ ngược hướng nhìn, nay đã thêm vào câu 4 của mục studio.
- **Chưa kiểm:** thở, đi, đánh khi cầm vũ khí; góc khác; bóng; thú cưỡi; trong game. Khi đi, Bút chéo trước hai chân nên phải xem lại chỗ che gối.

## Còn chờ

- Ba hướng đi mới của nam B5 **vẫn chưa được trả lời**, đừng coi là đã duyệt.
- Cung, Quạt trên Bạch Vân Bào và Tử Vân Bào: cỡ cũ không dùng nữa, sẽ mời duyệt lại ở cỡ mới.
- Đổi Bút, cỡ và lấp lánh của B5, V4: đợi chủ dự án duyệt B6.
- [Việc dọn trước khi "merge V4"](263-claude-duyet-hai-ao-va-bon-huong.md#sau-khi-bạn-trả-lời) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b6-but-29-phac-2` và [toàn bộ danh sách bản 268](268-claude-duyet-but-va-hai-ao.md#không-được-ghi-đè). Không tự duyệt. Không commit hay `ship` hình V4 khi chưa có lệnh "merge V4".
