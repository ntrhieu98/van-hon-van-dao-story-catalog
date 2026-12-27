# Sửa bảy chiêu Đao, Trượng, Quyền và vẽ năm chiêu Cung · 27/12/2026 lúc 09 giờ 45

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Theo [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25). Làm việc 1, rồi 2, rồi 3. Hết hạn mức giữa chừng thì giao Claude phần đã xong và ghi rõ phần còn lại. Tên thư mục hình tính từ `assets/imagegen/hieu-ung/ban-thu/`, chỉ có trên máy.

## Claude đã kiểm 11 bản thử

- **Đạt, giữ nguyên:** `thanh-phong-bat-tuyet-4`, `hoi-xuan-lien-cham-2`, `bach-mach-quy-nguyen-2`, `nham-tiet-1`. Bộ Kiếm đã đủ năm chiêu đạt.
- **Chưa đạt:** `sa-bao-tram-3`, `xuyen-huyet-2`, `that-thu-quy-nhat-1` sửa bằng script ở việc 1. `thanh-vu-2`, `son-hoanh-1`, `son-bang-1`, `dinh-can-1` vẽ lại ở việc 2. [Ảnh các lỗi trên nền tuyết](../../../assets/imagegen/hieu-ung/ban-thu/loi-0945.png).
- Kiểm trên ảnh tĩnh, nền tuyết và nền đêm. Chưa xem GIF chạy liên tục, chưa thử trong game.
- **Số đo xám của Trượng và Thanh Phong không dùng được:** `export()` trong `review38.py` đổi điểm xám sang xanh trước khi lưu, nên đo lại luôn ra 0 dù gai còn đó. Bỏ dòng đổi màu này. Nhìn ảnh phóng 3 lần mới kết luận.

## Việc 1: ba chiêu sửa bằng script

| Lưu vào | Lỗi và cách sửa |
|---|---|
| `sa-bao-tram-4` | Khung 2 và 5: đổi màu làm vùng quanh sao dưới thành quầng nâu đen. Đừng đổi màu nữa: xóa hẳn ngọn sao cũ, lấp bằng cát soi gương từ bên trái và nối lại mép lưỡi đao. Claude đã thử, [cột 1 và 3 là bản 3, cột 2 và 4 là cách mới](../../../assets/imagegen/hieu-ung/ban-thu/sa-bao-lap-cat.png), script `sa-bao-lap-cat.py`. Còn phải làm mịn: đường nối dọc ở mép phải vùng lấp, và vài điểm lẻ trên mép lưỡi ở khung 5. Lấy sáu khung kia từ `sa-bao-tram-2`. |
| `xuyen-huyet-3` | Khung 3 và 5 còn sao cũ thành gai xám, tâm khoảng (134, 96) và (147, 83). Xóa gai trong bán kính 11 px. Khung 3 giữ điểm sáng tròn ở (134, 98). Khung 5 vẽ lại cung vòng bị khuyết, tâm (134, 98), bán kính khoảng 15 px, cùng nét và màu với phần còn lại. Khung 1–2: nửa mũi châm đậm hơn một bậc để thấy trên tuyết. Không đặt sao ngay điểm đâm. |
| `that-thu-quy-nhat-2` | Hình gốc rất đẹp, giữ `gen.png`. `cut()` coi đá tối là ánh sáng nên lòng thuẫn thành mảng hồng loang trên tuyết, và mặt nạ elip khoét mất góc thuẫn. Tách kiểu đặc: [xem kết quả thử](../../../assets/imagegen/hieu-ung/ban-thu/that-thu-tach-dac.png), script `that-thu-tach-dac.py`. Còn phải làm: mép giữa các thuẫn còn lởm chởm, nên nhập mặt nạ đa giác cạnh thẳng cho từng thuẫn ở khung 0–5. Bên trong đa giác đục hoàn toàn, ngoài đa giác chỉ giữ tia văng của khung 5. Không khoét elip, vì hình gốc đã chừa lòng giữa. Đá màu mật ong, không đen như Huyết Nham của Đao. |

## Việc 2: vẽ lại bốn chiêu

Mỗi chiêu một `ve_hinh`, tối đa ba agent cùng lúc. Theo [quy cách và prompt mẫu](../hieu-ung-chieu.md). Ba chiêu Quyền là vật đặc: xin **nền trong suốt**, không dùng `cut()`, dán `nham-tiet-1/gen.png` để giữ đúng chất đá và mạch vàng. Cả tám khung phải từ một lượt vẽ. Lượt nào sai thì vẽ lại cả sheet, không ghép hai lượt.

**`thanh-vu-3`**, chỉ thay khung 5, các khung khác lấy từ bản 2. Hiện chỉ có hai vệt chụm vào một điểm. Vẽ một ô, dán khung 4 của bản 2 làm mẫu, nền đen, tách và khớp màu như bản 2:

`the same pale jade poison mist one moment later: the three hooked talons have just raked down to the right. Exactly three separate parallel slash trails cross the cell from upper left to lower right, evenly spaced, equally long and equally bright, each a tapering curved cut with a sharp end. They never meet or cross. Torn cloud scrolls hang on the trails and lie low along the ground. No water, no waves, no straight base line`

**`son-hoanh-2`**, 128 px, 400 ms. Bản 1 nhìn như ngọn lửa, đứng yên một chỗ và đáy bị cắt phẳng.

- `Effect`: `one wide low shield of solid honey amber stone, twice as wide as it is tall. Its upper edge is a rugged mountain range with exactly three separate rocky peaks, the middle one highest, with straight angular slopes and two deep valleys between them. Carved ridge lines run down from each peak so it reads as mountains, never as a flame or a crown. The lower edge is a shallow curved shield rim with a gold border. Cell 1: a few amber chips and a short curved streak; cell 2: the shield seen almost edge-on; cell 3: turned halfway to the viewer; cell 4: fully facing the viewer, all three peaks clear; cell 5: the same, leaning forward into the bash, facets lit; cell 6: cracked along its gold veins into three large pieces, one peak on each; cell 7: sharp angular chips; cell 8: four or five small chips. In every cell the shield is centred. No flame, no leaf, no petal`
- `Direction`: `left to right`
- Script dời thuẫn theo chiều ngang để nó quét thật: mép trước ở 35%, 50%, 65%, 80% bề ngang ô tại khung 1–4, khung 5 giữ 82%. Thuẫn rộng khoảng 45% ô.

**`son-bang-2`**, 192 px, 600 ms. Bản 1 có mép trái vách đứng thẳng như bị cắt ở khung 1 và 3, đáy phẳng như thước, và khung 4–5 ghép từ lượt khác nên mất mạng mạch vàng.

- `Effect`: `one tall jagged amber cliff that topples over and becomes a rolling wave of boulders. Both sides of the cliff are broken and irregular, with ledges and notches; no side is a straight vertical line. Rubble of different sizes hides the base, so the lower edge is uneven. The same net of glowing gold veins covers the rock in every cell. Cell 1: small rocks tremble on the ground; cell 2: the cliff stands upright at the left, 50% of the cell high; cell 3: it leans 30 degrees to the right, two wide cracks open; cell 4: it leans 60 degrees and splits into four big slabs with gaps between them; cell 5: the slabs crash down and pile into a wave of angular rock, crest at 60% of the width; cell 6: the wave spreads low to 85%, chips flying up; cell 7: separate angular stones, veins half dark; cell 8: three or four small stones. All rock is angular, no round boulders. No fist, no hand`
- `Direction`: `falling from left to right`

**`dinh-can-2`**, 192 px, 600 ms. Bản 1 nhìn như đôi cánh, khung 3–5 gần như một hình, khung 0–1 gần như không thấy.

- `Effect`: `exactly six gnarled roots made of honey amber stone, three to the left and three to the right, growing out from the feet of an unseen standing person. Each root is thick and knotted near the feet, arches up a little like a bent knee, then dives steeply and its pointed end is buried in the ground inside a small mound of cracked earth and rubble. Each root has a different length and bend, with one or two short side rootlets. They look like banyan roots, never like feathers, wings, petals or a fan. Cell 1: the ground cracks in six short lines; cell 2: six thick root stumps push out near the feet; cell 3: the roots reach half length, tips still in the air; cell 4: full length, the tips stab into the ground, rubble jumps up; cell 5: the roots tighten and sink lower, wide cracks around each tip; cell 6: gold light runs along the roots from the tips to the centre; cell 7: the roots break into angular pieces; cell 8: five or six chips. The roots stay in the lower 35% of the cell. The space above stays completely empty. No tree, no leaves, no mountain`
- `Direction`: `outward and down into the ground`
- Script vẽ bóng núi phía sau, không xin ImageGen: một nét vàng ba đỉnh rộng 2 px, alpha khoảng 170, nét tối cùng tông 1 px bên dưới để thấy trên tuyết. Khung 3 hiện nửa trái, khung 4–5 hiện đủ, khung 6 đứt thành bốn đoạn.

## Việc 3: năm chiêu Cung

Hệ mộc, xanh ngọc và vàng xanh. Môn phái dùng tên linh khí và gió, nên hình nhẹ, nhanh, thuôn dài. Nền đen, `tint()` với `(.35, .9, .55)`, rồi `cut()`.

- `Sparkle`: `glossy feathers with a jade sheen and tiny yellow-green fireflies; the light slides along the feather barbs`. Khi tan: `the feathers break into single barbs and the fireflies scatter with the wind`.
- Mũi tên phải đọc được ở cỡ thật: thân dày ít nhất 3 px, đầu tên và đuôi lông rõ, có viền xanh đậm.

| Chiêu | Lưu vào | Cỡ, thời lượng | Điền vào `Effect` | `Direction` |
|---|---|---|---|---|
| Thường · Linh Tiễn | `linh-tien-1` | 128 px, 400 ms | `exactly one spirit arrow of solid jade light with a sharp leaf-shaped head and three feathers at the tail, flying horizontally, a single ribbon of wind twisting around its shaft like a spring. Cell 1: wind gathers at the left; cell 2: the arrow head at 35% of the cell width; cell 3: at 55%; cell 4: at 75%, the whole arrow visible; cell 5: the head strikes at 85%, a small ring of wind opens around it; cell 6: the shaft splits lengthwise. One arrow only` | `left to right` |
| Q · Truy Hồn Tiễn | `truy-hon-tien-1` | 192 px, 600 ms | `exactly one jade arrow that flies along one big curved loop and turns back to strike, pulling a long ribbon of pale ghostly afterimages of itself. Cell 1: the arrow appears at the lower left; cell 2: it climbs along the left side; cell 3: at the top of the loop, pointing right; cell 4: it dives along the right side; cell 5: it turns back inside the loop, pointing left at the centre; cell 6: it strikes the centre, the ribbon tightens into a knot. The arrow is always the brightest thing; the ribbon is thinner and more transparent. No ghosts with faces, no skulls` | `around the loop clockwise, then into the centre` |
| W · Vạn Tiễn Tề Phát | `van-tien-te-phat-1` | 192 px, 600 ms | `a volley of jade arrows raining down steeply from the upper left and sticking in the ground. Cell 1: small points of light high up; cell 2: three arrows falling in the upper half; cell 3: six arrows falling, the first near the ground; cell 4: three arrows stuck in the ground, four still falling; cell 5: exactly nine arrows stuck in the ground at slightly different angles, spread over a wide flat oval, with small rings of wind at their feet; cell 6: the nine arrows shake and crack with light. All arrows are parallel while falling. Keep gaps between them so each can be counted` | `down and slightly right` |
| E · Phong Hành Thuật | `phong-hanh-thuat-1` | 192 px, 600 ms | `a flat coil of jade wind turning around the feet of an unseen standing person, with exactly six long feathers lifted by it. Cell 1: two short wind strokes at ground level; cell 2: half of the coil; cell 3: the full coil, feathers lie on it; cell 4: the feathers rise to 30% of the cell height at the left and right sides; cell 5: to 55%; cell 6: to 75%, tips pointing up, a small pair of wind strokes at the feet like wings on the ankles. The coil stays in the lower 25% of the cell. Keep an empty upright oval, 25% of the cell wide and 45% high, in the middle. No column of light, no tornado` | `turning around the feet and upward` |
| R · Xuyên Vân Thần Tiễn | `xuyen-van-than-tien-1` | 256 px, 1000 ms | `one great jade arrow, 60% of the cell long, that pierces a ring of clouds and drags the clouds along with it. The arrow flies horizontally in the upper third of the cell. The ring of painted cloud scrolls stands at 60% of the width and is seen at an angle as a tall narrow oval. Cell 1: cloud scrolls gather into the ring; cell 2: the closed ring, the arrow head enters at the left; cell 3: the arrow reaches the ring, the clouds bulge to the right; cell 4: the head breaks through, a clean round hole opens; cell 5: half of the arrow is through, the clouds are pulled into long streaks around the shaft; cell 6: the head at 90%, the ring is torn into trailing spirals. The lower half of the cell holds only thin wisps, so a person standing there stays visible. One arrow, no bird, no phoenix, no dragon` | `left to right` |

Vẽ Linh Tiễn trước, tự xem trên tuyết và nền đêm. Mũi tên đọc rõ rồi mới chia bốn chiêu còn lại.

## Quy tắc chung

- Hình chính cách mép ô ít nhất 8%. Mặt đất cùng một hàng trong cả tám khung.
- Khung 6–7 là mảnh rời sắc nét, không phải hình cũ mờ đi.
- Sao thêm bằng script được nằm trên thân hình chính. Không che đỉnh, mũi nhọn, điểm va chạm, và không để hai sao chồng nhau.

## Đạt khi

- [ ] Phóng 3 lần trên tuyết: không gai xám, quầng tối, mảng hồng loang, mảng elip hay mép cắt thẳng.
- [ ] Thanh Vụ khung 5 có đúng ba vệt cào rời nhau.
- [ ] Che tên vẫn thấy: Sơn Hoành là thuẫn hình núi, Sơn Băng là vách đổ, Định Căn là rễ cắm đất, không phải lửa hay cánh.
- [ ] Đúng số lượng: ba đỉnh, sáu rễ, bảy thuẫn. Linh Tiễn, Truy Hồn và Xuyên Vân một mũi tên. Vạn Tiễn chín mũi tên cắm đất ở khung 4. Phong Hành sáu lông vũ.
- [ ] Định Căn, Thất Thủ, Phong Hành, Xuyên Vân phủ lên nhân vật 80 px vẫn rõ mặt và thân.
- [ ] Khung 1–5 khác nhau rõ, vùng trắng dưới 15%, không cắt mép.
- [ ] Mỗi thư mục có tám WebP, `gen.png` hoặc ghi rõ nguồn, `prompt.txt`, `chieu.gif`, `tren-nen.png`, `nen-trang.png`, `tuyet-dem-3x.png` và `kiem-tra.txt`.
- [ ] Dựng lại bảng năm chiêu, atlas 2048×1024 và ảnh W, E, R cho Đao, Trượng, Quyền. Thêm cho Cung.

Xong thì giao Claude kiểm, kèm prompt đã dùng. Không commit.

## Giữ nguyên

- Không ghi đè bản thử cũ, hai chiêu R đã duyệt, bộ nhân vật đã phát hành, Tần Mặc, chân dung còn chờ, Muse hay `world-v3/`.
- Các chiêu đạt từ trước: `luu-van-thu-6`, `phong-hoi-3`, `tat-phong-hoan-2`, `ban-nguyet-2`, `cuong-lang-dot-2`, `huyet-nham-luyen-the-2`, `lac-diep-1`.
- Quyền và Cung đạt thì tới Quạt, Thương, Bút. Chủ dự án duyệt chung khi vẽ xong.
- Các việc chờ khác ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), gồm ánh hồng tím mảnh ở bốn nhân vật.
- Claude giữ đề xuất issue game [đặt chân Huyết Nguyệt ở hàng 214/256](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png), chờ lệnh đăng.
- Các bản thử từ 02 giờ 36 chưa sao lưu.
