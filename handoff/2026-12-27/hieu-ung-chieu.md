# Yêu cầu vẽ hiệu ứng cho 40 chiêu · 27/12/2026

Chủ dự án muốn hiệu ứng ra chiêu đặc sắc, bắt mắt, đúng chất phim hoạt hình tiên hiệp. Bản này ghi kết quả kiểm và yêu cầu vẽ. Theo dõi ở [catalog #25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25).

Ảnh so sánh, chỉ có trên máy vì có hình chưa duyệt: [Kiếm, Đao, Trượng, Quyền](../../assets/imagegen/hieu-ung/so-sanh-1.png) · [Cung, Quạt, Thương, Bút](../../assets/imagegen/hieu-ung/so-sanh-2.png) · [cả kho hiện có](../../assets/imagegen/hieu-ung/kho-hien-co.png).

## Kết quả kiểm: chưa đạt

1. **Hình không kể đúng chiêu.** 32 chiêu tấn công thì chỉ khoảng 6 chiêu có hình gần đúng mô tả trong truyện. Ví dụ: Huyết Nguyệt Đương Không (trăng máu) ra thiên thạch, Xuyên Vân Thần Tiễn (mũi tên xuyên mây) ra phượng hoàng lửa, Thanh Vụ (sương độc) ra hoa sen có dấu cộng hồi máu.
2. **Mỗi chiêu chỉ là một ảnh đứng yên**, phóng to 1,22 lần rồi mờ đi trong 0,4–0,7 giây. Không có tụ lực, bung ra và tan dần.
3. **Tám chiêu E giống hệt nhau**: cùng một cột sáng xanh lá, dù là gió của Kiếm hay nham thạch của Đao.
4. **Màu lệch hệ.** Vòng sáng theo màu hệ, còn hình nổ thì không: Kiếm hệ băng ra vàng và tím, Cung hệ mộc ra xanh dương và đỏ lửa.
5. **Chiêu cuối không nổi bật.** Từ Nguyên Anh, hình nổ của chiêu R chỉ khoảng 128–141 px, nhỏ hơn chiêu W (khoảng 152 px).
6. **Bộ V3 chưa dùng thay được.** Nét mảnh và thoáng hơn, nhưng giữ mã mà đổi nội dung: Phong Hồi từ kiếm thành đôi cánh, Sa Bạo Trảm từ lửa thành lốc xanh, Vạn Tiễn Tề Phát mất mũi tên, Bán Nguyệt mất hình bán nguyệt, Linh Tiễn thành khói độc. V3 cũng vẫn là ảnh đứng yên.

Kiểm bằng cách đọc code game ở nhánh `main` và xem từng hình. Chưa quay cảnh ra chiêu trong game thật.

## Phong cách

- Một chiêu có **một hình chính** nhận ra được khi chỉ nhìn bóng đen của nó. Không vẽ ngôi sao nổ hay vòng xoáy chung chung.
- **Lấp lánh, không lóe rồi mờ.** Chủ dự án yêu cầu ngày 27/12/2026: "phải làm lấp lánh kiểu nổi bật, tạo sự khác biệt, không phải làm sáng lòe lên và mờ đi". Cụ thể:
  - Ánh lấp lánh là các đốm sáng nhỏ, sắc nét, nằm trên hình chính và mảnh bay quanh. Mỗi khung có đốm khác nhau bật và tắt, nên nhìn như đá quý xoay dưới nắng.
  - Một vệt bóng sáng chạy dọc theo hình chính từ khung 2 tới khung 5.
  - Vùng trắng tinh chiếm dưới khoảng 15% hình. Phần còn lại phải thấy màu, vân và chi tiết. Không quầng trắng trùm cả hình.
  - Hình chính tan bằng cách **vỡ thành mảnh lấp lánh** rồi tắt từng mảnh. Không giảm độ đậm của cả hình cùng lúc.
  - Đốm sáng phải còn thấy ở cỡ dùng thật: rộng ít nhất 7 px ở khung 128, 9 px ở khung 192 và 256. Thu nhỏ mà mất thì vẽ lại bằng script ở cỡ thật.
- Mỗi vũ khí lấp lánh bằng một chất liệu riêng, xem [bảng chất liệu](#chất-liệu-lấp-lánh).
- Nét bút lông có đầu đậm đuôi khô, lõi sáng mảnh, thân màu hệ, mép tối cùng tông. Có mây, tàn lửa hoặc cánh hoa bay theo hướng lực. Không viền tím đen dày kiểu nhãn dán.
- Chỉ hai màu chính mỗi hệ: băng xanh lam và trắng, hỏa đỏ cam và vàng nhạt, lôi tím và trắng tím, mộc xanh ngọc và vàng xanh. Ngoại lệ ghi trong bảng.
- Không chép nhân vật, chiêu thức hay khung hình của phim có sẵn.

## Chất liệu lấp lánh

| Vũ khí | Chất liệu | Khi tan |
|---|---|---|
| Kiếm | Băng tinh có mặt cắt, ánh bạc chạy dọc lưỡi | Vụn băng xoay, lóe từng mặt |
| Đao | Vàng nóng chảy và vảy tàn lửa ánh kim | Vảy vàng cháy dở rơi xuống |
| Trượng | Giọt sương ngọc trong suốt | Sương vỡ thành hạt châu nhỏ |
| Quyền | Đá hổ phách có mạch vàng | Đá nứt, mạch vàng tắt dần từ ngoài vào |
| Cung | Lông vũ ánh ngọc và đom đóm | Đom đóm tản ra theo gió |
| Quạt | Xà cừ đổi màu theo góc và gợn trăng | Cánh xà cừ lật sáng rồi lật tối |
| Thương | Thủy tinh tím có tia điện nhỏ | Mảnh thủy tinh nối nhau bằng tia điện |
| Bút | Mực đen rắc bụi sao và vàng lá | Vàng lá bong ra, bụi sao tắt từng hạt |

## Khổ hình

Mỗi chiêu một sheet 4 cột × 2 hàng, 8 khung liên tục, cùng tâm và cùng điểm chạm đất:

| Khung | Pha | Nhìn thấy |
|---|---|---|
| 0–1 | Tụ | Linh khí gom về tâm, hình chính mới lộ một phần |
| 2–3 | Ra đòn | Hình chính lao tới hoặc bung ra, có vệt chuyển động |
| 4–5 | Chạm | Hình chính rõ và nhiều chi tiết nhất, nhiều đốm lấp lánh nhất, không trắng xóa |
| 6–7 | Tan | Vỡ thành mảnh lấp lánh bay theo hướng lực. Khung 7 chỉ còn vài đốm vẫn sắc nét, không phải bản mờ của khung 6 |

- Khung thành phẩm: chiêu thường 128 px, Q/W/E 192 px, R 256 px, WebP nền trong. Cả năm chiêu của một vũ khí phải xếp vừa một atlas 2048×1024.
- Chiêu thường phải gọn, vì đánh 0,45 giây một lần và không được che quái. Chiêu R phải **cao hoặc rộng nhưng rỗng ở giữa**, để còn thấy nhân vật và vùng cảnh báo của boss.
- Không có chữ, người, hay hình bị khung cắt ngang.
- Khung 1–5 phải khác nhau rõ khi lật từng khung. Prompt nên tả vị trí hình chính ở từng khung.
- Rìa bán trong suốt mang màu hệ, không xám: nhìn trên nền tuyết phải sạch. Vật nhỏ như bóng kiếm có nét đậm cùng tông để còn đọc được trên tuyết.

Prompt mẫu, thay phần trong ngoặc. Từ 09 giờ 28 ngày 27/12, prompt không xin sao trắng nữa: sao ImageGen vẽ có rìa xám, tách nền xong thành gai bẩn trên tuyết. Script thêm sao ở cỡ thật, và chạy `tint()` trước `cut()` trong [`tach-nen.py`](tach-nen.py).

Phần tối nằm trong hình cũng bị tách mất theo nền đen, như đuôi lông của Vạn Tiễn Tề Phát bản 1. Hình vẽ trên nền đen thì xin thân hình ở tông vừa tới sáng, chỉ viền mới đậm.

Cần chừa chỗ cho nhân vật thì tách lớp rồi thu nhỏ đều hoặc dời cả lớp. Không co kéo theo hàng hay cột: cách đó làm gãy nét ở Lưu Thủy và Vọng Nguyệt bản 1. Prompt có vùng trống thì thêm `Do not draw guide lines, ovals or frames for the empty area.` Hình có hai màu thì viền tối theo màu của từng phần.

Hình là vật đặc như đá hay thuẫn thì đổi câu nền cuối prompt thành `Fully transparent background` và không dùng `cut()`: hàm này coi phần tối là ánh sáng yếu, nên lòng đá thành mảng loang trên tuyết.

Nét mực của Bút cũng là phần tối, nên cả bộ Bút dùng nền trong suốt. Mực cần mép tím nhạt nằm trong hình để thấy được trên nền đêm. Lông vũ có khe nhỏ thì lấp khe ở cỡ gốc rồi mới thu nhỏ; thu nhỏ trước rồi viền thì đuôi tên xù như bông cải.

```text
Create ONE original sprite sheet of a single xianxia sword-and-sorcery spell effect, hand-painted donghua animation look: 4 columns x 2 rows, 8 equal cells, read left to right, top to bottom, one continuous animation.
Effect: [HÌNH CHÍNH, tả bằng tiếng Anh]. Direction of force: [HƯỚNG].
Cells 1-2: energy gathers toward the centre, the main shape only partly visible. Cells 3-4: the shape surges out with motion streaks. Cells 5-6: impact, the shape at its clearest and richest in detail. Cells 7-8: it shatters into glittering fragments that scatter along the force; the last cell keeps only a few crisp glints, not a faded copy.
Sparkle: the effect is made of [CHẤT LIỆU, tả bằng tiếng Anh]. Small faceted highlights in the element colour sit on the shape and its fragments, at different places in every cell, so they twinkle when played. Do not paint white four-point stars, lens flares or white-hot spots: crisp glints are added later by script. A bright highlight travels along the shape from cell 3 to cell 6.
Do not make it flash: no white-out, no large glow or bloom, no overall brightening then fading. Pure white covers less than 15% of the effect; colour and texture stay visible in every cell.
Every cell from 2 to 6 must show a clearly different moment: the leading edge, the angle or the opening visibly changes each time, never the same drawing with moved glints.
Same centre, ground point and scale in all 8 cells. Every cell keeps an empty 10% margin and nothing crosses into another cell.
Style: tapering ink-brush strokes, thin bright core, [MÀU HỆ] body, darker rim of the same hue, a few drifting particles that follow the force. One bold readable silhouette. No thick outline, no sticker look, no generic starburst.
Uniform pure black #000000 background. No characters, hands, faces, text, letters, numbers, frames or UI.
```

## Hình cần vẽ

"Giữ ý" là hình hiện tại đã gần đúng, chỉ cần vẽ lại thành 8 khung.

| Vũ khí · hệ | Chiêu | Hiện tại | Hình chính cần vẽ |
|---|---|---|---|
| **Kiếm** · băng | Thường · Lưu Vân Thứ | Bông tuyết | Ba vệt đâm mảnh như mây trôi nối đuôi nhau, vệt sau dài hơn |
| | Q · Phong Hồi | Kiếm vàng đứng giữa lông vũ | Một vệt kiếm quang xuyên ngang mục tiêu, gió khép lại phía sau |
| | W · Tật Phong Hoàn | Mưa sao tím | Vòng kiếm khí dẹt xoay quanh tâm rồi nở rộng |
| | E · Thanh Phong Bất Tuyệt | Cột xanh lá chung | Năm dải gió mỏng mang bóng kiếm lượn quanh thân |
| | R · Thập Tam Kiếm Ảnh | Vòng kiếm vàng, đứng yên | Đúng 13 bóng kiếm xanh trắng dựng thành vòng, đồng loạt đâm vào tâm, nở thành hoa kiếm |
| **Đao** · hỏa | Thường · Bán Nguyệt | Vệt lửa bán nguyệt | Giữ ý |
| | Q · Cuồng Lang Đột | Đống lửa | Đầu sói lửa nhe nanh lao tới, tan thành tàn lửa |
| | W · Sa Bạo Trảm | Lốc lửa | Giữ ý, thêm cát đỏ và các lưỡi đao trong vòng xoáy |
| | E · Huyết Nham Luyện Thể | Cột xanh lá chung | Vỏ nham thạch nứt đỏ khép quanh thân |
| | R · Huyết Nguyệt Đương Không | Thiên thạch | Trăng máu lớn hiện trên cao, một nhát chém dọc bổ đôi trăng xuống đất |
| **Trượng** · băng | Thường · Lạc Diệp | Sóng nước | Ba cây châm băng xòe hình quạt, kéo theo lá |
| | Q · Xuyên Huyệt | Tinh thể băng | Một châm dài đâm vào điểm sáng, vòng huyệt khóa lại |
| | W · Thanh Vụ | Hoa sen có dấu cộng hồi máu | Sương xanh ngọc bò thấp trên mặt đất, cuộn thành móng vuốt |
| | E · Hồi Xuân Liên Châm | Cột xanh lá chung | Các châm nối nhau bằng chỉ sáng thành đóa hoa |
| | R · Bách Mạch Quy Nguyên | Rồng nước | Kinh mạch sáng tỏa ra như rễ cây, rút về tâm, từng đầu châm nổ |
| **Quyền** · hỏa | Thường · Sơn Hoành | Mặt trời | Tấm thuẫn khí hình dãy núi quét ngang |
| | Q · Nham Tiết | Đá nóng phun | Một hàng gai đá nhô lên nối tiếp nhau |
| | W · Sơn Băng | Gai đá | Vách núi đổ sụp thành sóng đá |
| | E · Định Căn | Cột xanh lá chung | Rễ đá vàng cắm xuống đất, bóng núi mờ sau lưng |
| | R · Thất Thủ Quy Nhất | Bàn tay, ống áo bị cắt cụt | Bảy tấm thuẫn khí chồng lớp khép thành một rồi bung ra |
| **Cung** · mộc | Thường · Linh Tiễn | Lốc lá | Một mũi tên linh khí cắm tới, gió xoắn quanh thân tên |
| | Q · Truy Hồn Tiễn | Ba con ma xanh | Mũi tên bay vòng, đuôi là dải hồn ảnh |
| | W · Vạn Tiễn Tề Phát | Mưa tên xanh dương | Giữ ý, đổi sang xanh ngọc, tên cắm xuống đất |
| | E · Phong Hành Thuật | Cột xanh lá chung | Gió cuộn dưới chân, lông vũ bay ngược lên |
| | R · Xuyên Vân Thần Tiễn | Phượng hoàng lửa | Một mũi tên lớn khoét thủng vòng mây, mây bị hút theo |
| **Quạt** · mộc | Thường · Loạn Huyền | Xoáy tuyết | Nhiều dây đàn sáng rung loạn, sóng âm chồng nhau |
| | Q · Đoạn Huyền | Hoa đào | Một dây đàn căng ngang rồi đứt, nhát âm cắt đôi không khí |
| | W · Khấp Huyết Điệu | Bướm xanh dương | Vòng sóng âm nhỏ giọt lệ đỏ. Được dùng đỏ làm màu thứ hai |
| | E · Lưu Thủy | Cột xanh lá chung | Dải nước mang nốt sáng chảy vòng quanh thân |
| | R · Vọng Nguyệt | Lốc xanh lá | Trăng khuyết ngọc trên mặt nước, sóng âm lan thành vòng |
| **Thương** · lôi | Thường · Phá Giáp Thứ | Mưa sao, trùng với W của Kiếm | Mũi thương sét đâm thẳng, mảnh giáp văng |
| | Q · Hồi Mã Thương | Tia sét biểu tượng | Vệt thương vòng ngược hình móc câu, thoáng bóng bờm ngựa |
| | W · Tuyết Lạc Liên Thứ | Trận pháp ba cột sét | Năm vệt đâm liên tiếp giữa hoa tuyết rơi |
| | E · Thiết Bích Trận | Cột xanh lá chung | Ba tấm khiên sét khóa vào nhau |
| | R · Phá Quân Nhất Kích | Rồng xanh | Giữ ý rồng, cho quấn quanh mũi thương lao xuyên ngang |
| **Bút** · lôi | Thường · Tinh La | Vệt cào đen | Bảy điểm sao nối bằng nét mực thành chòm |
| | Q · Thiên La Võng | Trận tròn | Lưới tơ sáng chụp từ trên xuống rồi thắt lại |
| | W · Tử Môn | Thiên hà | Cổng mực đen hé mở, khí tím tràn ra đất |
| | E · Hưu Môn | Cột xanh lá chung | Cổng sáng mở, mưa ánh sáng nhẹ |
| | R · Bát Môn Kim Tỏa | Hố đen | Tám cổng dựng thành vòng, xích vàng phóng ra khóa vào tâm. Được dùng vàng làm màu thứ hai |

Truyện chưa tả cả năm chiêu của Cung, Lưu Thủy, Vọng Nguyệt và Huyết Nham Luyện Thể. Hình của các chiêu này là đề xuất theo tên chiêu.

## Lượt đầu: chỉ ba mẫu

Kết quả ngày 27/12/2026: chủ dự án [đã duyệt](../duyet.md) Thập Tam Kiếm Ảnh và Huyết Nguyệt Đương Không, Lưu Vân Thứ cần thêm lấp lánh. Hai mẫu đã duyệt là chuẩn cho các chiêu còn lại.

Vẽ **Lưu Vân Thứ**, **Thập Tam Kiếm Ảnh** và **Huyết Nguyệt Đương Không**: một chiêu nhỏ, hai chiêu lớn khác hệ. Chủ dự án chốt phong cách trên ba mẫu này rồi mới vẽ 37 chiêu còn lại, từng vũ khí một.

Lưu vào `assets/imagegen/hieu-ung/ban-thu/TÊN-CHIÊU-1/`: `gen.png`, tám khung đã tách nền, `prompt.txt`, một GIF không thêm hiệu ứng mờ dần, chạy ở tốc độ thật (chiêu thường 0,4 giây, chiêu R khoảng 1 giây) và `tren-nen.png` gồm khung 4 đặt trên nền sáng, nền tuyết và nền đêm ở cỡ dùng thật, có nhân vật đứng cạnh. Không ghi đè `world-v3/`, Muse hay hình đang dùng.

- [ ] Che tên đi vẫn đoán được chiêu.
- [ ] Xem GIF thấy lấp lánh: đốm sáng đổi chỗ ở mỗi khung, vệt bóng chạy dọc hình.
- [ ] Không lóe trắng rồi mờ: vùng trắng dưới khoảng 15% ở mọi khung, khung 6–7 là mảnh vỡ sắc nét chứ không phải ảnh cũ nhạt đi.
- [ ] Chất liệu của Kiếm và Đao khác nhau rõ khi đặt cạnh nhau.
- [ ] Đủ bốn pha, tâm không nhảy giữa các khung, không khung nào bị cắt mép.
- [ ] Đúng màu hệ, nhìn rõ trên cả ba nền, không còn viền đen của nền cũ.
- [ ] Chiêu R rỗng ở giữa, nhân vật đứng trong vẫn thấy rõ.
- [ ] Đúng 13 kiếm ở Thập Tam Kiếm Ảnh.
