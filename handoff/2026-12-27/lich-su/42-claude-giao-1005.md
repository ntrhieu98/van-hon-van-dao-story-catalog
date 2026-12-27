# Sửa bốn chiêu, vẽ lại Định Căn và vẽ năm chiêu Quạt · 27/12/2026 lúc 10 giờ 05

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Theo [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25). Làm việc 1, rồi 2, rồi 3. Hết hạn mức giữa chừng thì giao Claude phần đã xong và ghi rõ phần còn lại. Tên thư mục hình tính từ `assets/imagegen/hieu-ung/ban-thu/`, chỉ có trên máy. Đếm khung từ 0.

## Claude đã kiểm 12 bản thử

- **Đạt, giữ nguyên:** `sa-bao-tram-4`, `xuyen-huyet-3`, `thanh-vu-3`, `son-hoanh-2`, `son-bang-2`, `linh-tien-1`, `truy-hon-tien-1`. Đao và Trượng đã đủ năm chiêu đạt như Kiếm. Tổng cộng 20 trên 40 chiêu.
- **Chưa đạt:** `that-thu-quy-nhat-2`, `xuyen-van-than-tien-1`, `van-tien-te-phat-1`, `phong-hanh-thuat-1` sửa bằng script. `dinh-can-2` vẽ lại. [Ảnh các lỗi](../../../assets/imagegen/hieu-ung/ban-thu/loi-1000.png), theo thứ tự: Thất Thủ khung 3 và 6, Xuyên Vân khung 3, Vạn Tiễn khung 4, Phong Hành khung 6, Định Căn khung 4.
- Kiểm trên ảnh tĩnh, nền tuyết và nền đêm. Chưa xem GIF chạy liên tục, chưa thử trong game.
- Chấp nhận các vết nhỏ chỉ thấy khi phóng 10 lần, như chỗ nối ở lưỡi dưới của Sa Bạo Trảm khung 5. Không sửa thêm.

## Việc 1: bốn chiêu sửa bằng script

Giữ `gen.png`, không vẽ lại. Cách sửa của ba chiêu đầu đã thử trong `thu-sua-41.py`, chạy từ gốc repo.

| Lưu vào | Lỗi và cách sửa |
|---|---|
| `that-thu-quy-nhat-3` | Khung 6–7: ruột mảnh đá trong suốt, thành hình thoi hồng rỗng trên tuyết. Tách kiểu đặc: [cột 1 và 3 là bản 2, cột 2 và 4 là cách mới](../../../assets/imagegen/hieu-ung/ban-thu/thu-sua-41-that-thu.png). Còn phải làm: vài mảnh nhỏ bị khuyết, hạ ngưỡng sáng hoặc nhập đa giác cho mảnh đó, rồi thêm lại sao. Khung 3 và mép trên bên phải khung 4: mặt nạ bên phải là bản lật của bên trái, nhưng hình gốc không đối xứng, nên lộ mảng nâu đen ngoài thuẫn. Nhập đa giác riêng cho các thuẫn bên phải theo hình gốc. |
| `xuyen-van-than-tien-2` | Lớp làm mờ xóa mất nửa dưới vòng mây và để lại sao xám. Bỏ hẳn lớp đó. Để vòng không che mặt, chỉ ép phần nằm dưới mũi tên còn 50% chiều cao: [kết quả thử](../../../assets/imagegen/hieu-ung/ban-thu/thu-sua-41-xuyen-van.png). Chỉ được che phần tóc trên đỉnh đầu. |
| `van-tien-te-phat-2` | Đuôi lông xanh sẫm bị hàm tách nền ăn mất, tên nhìn như cây cọ. Nâng sáng phần xanh tối trước khi tách: [kết quả thử](../../../assets/imagegen/hieu-ung/ban-thu/thu-sua-41-van-tien.png). Giữ cách căn mặt đất và mũi tên thứ tư ở khung 3 của `export.py`, ảnh thử chưa có hai phần này. Khung 5: nghiêng mỗi mũi tên 2–3 độ quanh điểm cắm, xen kẽ trái phải, để thấy tên rung so với khung 4. |
| `phong-hanh-thuat-2` | Khung 6–7: xóa ngang một hàng nên bốn mảnh dưới cùng bị cắt phẳng đáy. Bỏ trọn mọi mảnh chạm đường cắt thay vì cắt ngang mảnh. Giữ sáu khung kia. |

## Việc 2: vẽ lại `dinh-can-3`

192 px, 600 ms, nền trong suốt, không dùng `cut()`. Dán `nham-tiet-1/gen.png` để giữ chất đá.

Bản 2 nhìn như con nhện: sáu chân cong mọc từ một nút ở giữa, thêm hai nhánh chĩa lên. Nét núi vẽ bằng script thẳng như biểu đồ, đó là lỗi trong yêu cầu của Claude. Bản này rễ **bò sát đất quanh một vòng trống**, không có nút giữa, không cong lên thành chân. Núi do ImageGen vẽ.

- `Effect`: `exactly six thick roots of honey amber stone creeping outward along the ground, seen from a three-quarter view above, like the buttress roots of an old banyan. They start from a low broken collar of raised rock that surrounds an empty oval, 25% of the cell wide, where an unseen person stands. The roots do not meet in the centre: there is no hub, no knot, no crossing. Two roots run left, two run right, one comes forward to the lower left, one forward to the lower right. Each root is as thick as a tree trunk at the collar, winds in a lazy S along the ground, tapers, splits into two short toes and sinks into cracked earth. They lie flat and heavy; nothing arches up, no daylight shows under them, no branch points upward. Cell 1: the ground cracks in a ring around the empty oval; cell 2: the broken collar pushes up, six stumps; cell 3: the roots reach half length; cell 4: full length, the tips dig in, rubble jumps up; cell 5: the roots thicken and press down, wide cracks open between them; cell 6: gold light runs along the veins from the tips to the collar, the collar rises a little like a low wall; cell 7: the roots break into angular pieces lying where they were; cell 8: five or six chips. Everything stays in the lower 35% of the cell. The space above stays completely empty. Never a spider, crab, wings, feathers, petals or a fan. No tree, no leaves, no mountain`
- `Direction`: `outward along the ground`

Vẽ riêng một ảnh núi `nui.png`, nền trong suốt:

`One wide low mountain ridge with exactly three peaks, the middle one highest, painted with dry brush strokes of pale gold and honey amber, in the manner of an ink-wash landscape. Only the ridge line and a few slanting texture strokes below each peak are painted; the inside of the mountains and the lower part stay fully transparent. The strokes change from thick to thin, break up at the ends and have a darker amber edge. Hand-painted, not geometric, no straight ruler lines, no zigzag, no lightning. Fully transparent background, no ground, no sky, no text`

Script đặt núi sau lưng nhân vật, rộng khoảng 75% ô, đỉnh giữa ở khoảng 15% chiều cao ô, cách đầu nhân vật ít nhất 6 px. Khung 3 hiện từ chân lên tới nửa núi, khung 4–5 hiện đủ, khung 6 chỉ còn vài nét cọ rời. Không làm mờ cả hình.

Đây là lần sửa thứ ba của chiêu này. Vẫn chưa giống rễ thì đừng vẽ thêm, giao Claude để hỏi chủ dự án.

## Việc 3: năm chiêu Quạt

Theo [quy cách và prompt mẫu](../hieu-ung-chieu.md). Hệ mộc. Chiêu của Huyền Âm Các đánh bằng tiếng đàn, nên hình chính là **dây đàn, sóng âm, nước và trăng**, không phải cây quạt. Nền đen, `tint()` với `(.35, .9, .55)`, rồi `cut()`.

- `Sparkle`: `jade-green mother-of-pearl with a sliding sheen of aqua and yellow-green, and fine moonlit ripples. No pink, no purple`. Khi tan: `thin curved flakes of mother-of-pearl flip over, one side bright, the other side deep green, then go out one by one`.
- Thêm vào cuối mỗi prompt: `Every solid part is painted in mid to bright tones; only its thin outline is dark green. No dim teal areas inside the shapes, because dark areas will be removed together with the black background.` Lý do: đuôi tên của Vạn Tiễn bị mất vì vẽ quá tối.
- Dây và viền sóng phải dày ít nhất 2 px ở cỡ thật, có viền xanh đậm để đọc được trên tuyết.

| Chiêu | Lưu vào | Cỡ, thời lượng | Điền vào `Effect` | `Direction` |
|---|---|---|---|---|
| Thường · Loạn Huyền | `loan-huyen-1` | 128 px, 400 ms | `exactly five glowing zither strings stretched side by side from left to right, trembling wildly out of step, so each string is bent into a different wave. They are pinned close together at the left and spread apart to the right. Cell 1: five short bright threads at the left; cell 2: the strings reach 45% of the cell width, almost straight; cell 3: 65%, they start to shake; cell 4: 85%, big waves, each different; cell 5: the strings whip hardest and three crescent sound ripples stand at their right end, one behind another; cell 6: the strings snap back to the left, the ripples open wider and break. The strings never merge into one ribbon. No harp, no zither body, no musical notes` | `left to right` |
| Q · Đoạn Huyền | `doan-huyen-1` | 192 px, 600 ms | `exactly one zither string drawn tight across the cell, which snaps and releases one tall crescent blade of sound. Cell 1: two bright pins of light at the far left and far right, a thin thread between them; cell 2: the full string, tight and straight at mid height; cell 3: the string is pulled back to the left into a sharp V, very bright at the point; cell 4: it snaps, the two broken ends whip apart and curl, a narrow crescent blade appears in the gap; cell 5: the crescent blade stands 70% of the cell high at 65% of the width, thin and sharp, its convex side to the right; cell 6: the blade at 85%, split by a clean dark cut along its middle, the curled string ends far apart. One string, one blade. No bow, no arrow, no hand` | `left to right` |
| W · Khấp Huyết Điệu | `khap-huyet-dieu-1` | 192 px, 600 ms | `three flat rings of sound, one inside another, seen from a three-quarter view above, floating at waist height and weeping blood-red tears. The rings are jade mother-of-pearl with a finely rippled edge; the tears are deep crimson with a bright red heart. Cell 1: one small ring; cell 2: two rings; cell 3: three rings, the largest 75% of the cell wide, red beads swell along its lower front edge; cell 4: exactly seven red teardrops hang from the front edge on thin threads, all of different length; cell 5: the seven drops fall, long and pointed, the rings tilt and ripple; cell 6: the drops hit the ground and open seven small crimson splash crowns, the rings crack. The middle of the rings is empty. Red is used only for the tears and splashes. No eyes, no face, no butterflies` | `spreading outward, tears falling down` |
| E · Lưu Thủy | `luu-thuy-1` | 192 px, 600 ms | `one clear ribbon of flowing water that winds around an unseen standing person, carrying exactly eight round glowing pearls of sound. The water has visible flow lines, small wave crests and drops. Cell 1: a short stream at ground level at the left; cell 2: it runs along the ground in front to the right; cell 3: it turns behind and climbs to 35% of the cell height; cell 4: one and a half turns, up to 55%, four pearls ride on it; cell 5: two full turns, up to 70%, all eight pearls visible and evenly spaced; cell 6: the ribbon tightens and shines, the pearls moved a quarter turn further. The part of the ribbon that passes behind the person is thinner and broken, the part in front stays below 25% of the cell height. Keep an empty upright oval, 25% of the cell wide and 45% high, in the middle. Pearls are plain round beads, never musical notes. No fish, no dragon, no tornado` | `turning around the body and upward` |
| R · Vọng Nguyệt | `vong-nguyet-1` | 256 px, 1000 ms | `a slender jade crescent moon that rises above a round sheet of still water, and rings of sound that spread over the water. The moon is a true thin crescent lying on its back with both tips pointing up, 35% of the cell wide, with carved mother-of-pearl clouds on it. The water is a wide flat ellipse, 80% of the cell wide and 22% high, its centre at 68% of the cell height, seen at an angle. Cell 1: a thin line of light on the ground; cell 2: the water opens to half width, the tips of the moon appear in the upper part; cell 3: the full water, the whole moon stands in the upper 30% of the cell; cell 4: the moon is brightest, its long broken reflection lies on the water, one ring of sound; cell 5: three rings of sound run outward over the water, their crests rise like low petals at the outer edge; cell 6: the rings reach the edge and throw up a thin crown of spray at the far left and far right, the moon cracks into plates. The middle of the cell between the moon and the water stays empty, so a person standing there is visible. The moon is never full, never red, never cut in two. No tree, no palace, no rabbit` | `the moon rises, the rings spread outward` |

Vẽ Loạn Huyền trước, tự xem trên tuyết và nền đêm. Đếm được năm dây ở cỡ thật rồi mới chia bốn chiêu còn lại, mỗi chiêu một `ve_hinh`, tối đa ba agent cùng lúc.

## Quy tắc chung

- Hình chính cách mép ô ít nhất 8%. Mặt đất cùng một hàng trong cả tám khung. Cả tám khung từ một lượt vẽ.
- Khung 6–7 là mảnh rời sắc nét, không phải hình cũ mờ đi.
- Hình che nhân vật thì dời hoặc ép lại phần đó. Không phủ lớp làm mờ lên hình.
- Dọn mảnh thừa thì xóa trọn mảnh, không xóa theo hàng hay cột.
- Sao thêm bằng script nằm trên thân hình chính, không lơ lửng, không che điểm va chạm, không chồng nhau, và cộng vào sau cùng.

## Đạt khi

- [ ] Phóng 3 lần trên tuyết: không mảnh rỗng ruột, mảng tối ngoài hình, sao xám, đáy cắt phẳng hay phần bị xóa mờ.
- [ ] Vạn Tiễn: mọi mũi tên đang cắm đều có đuôi lông đầy đủ. Khung 4 và 5 khác nhau khi lật qua lại.
- [ ] Che tên vẫn thấy Định Căn là rễ bám đất, không phải nhện hay cánh. Núi nhìn như nét cọ.
- [ ] Đúng số lượng: sáu rễ, năm dây, một dây và một lưỡi âm, bảy giọt lệ, tám hạt châu, một trăng khuyết.
- [ ] Đặt cạnh nhau, Vọng Nguyệt không giống Huyết Nguyệt Đương Không, Lưu Thủy không giống Phong Hành Thuật và Thanh Phong Bất Tuyệt.
- [ ] Định Căn, Xuyên Vân, Lưu Thủy, Vọng Nguyệt phủ lên nhân vật 80 px vẫn rõ mặt và thân.
- [ ] Khung 1–5 khác nhau rõ, vùng trắng dưới 15%, không cắt mép.
- [ ] Mỗi thư mục có tám WebP, `gen.png` hoặc ghi rõ nguồn, `prompt.txt`, `chieu.gif`, `tren-nen.png`, `nen-trang.png`, `tuyet-dem-3x.png` và `kiem-tra.txt`.
- [ ] Dựng lại bảng năm chiêu, atlas 2048×1024 và ảnh W, E, R cho Quyền và Cung. Thêm cho Quạt. Đao và Trượng không đổi.

Xong thì giao Claude kiểm, kèm prompt đã dùng. Không commit.

## Giữ nguyên

- Không ghi đè bản thử cũ, hai chiêu R đã duyệt, bộ nhân vật đã phát hành, Tần Mặc, chân dung còn chờ, Muse hay `world-v3/`.
- Các chiêu đạt từ trước: `luu-van-thu-6`, `phong-hoi-3`, `tat-phong-hoan-2`, `thanh-phong-bat-tuyet-4`, `ban-nguyet-2`, `cuong-lang-dot-2`, `huyet-nham-luyen-the-2`, `lac-diep-1`, `hoi-xuan-lien-cham-2`, `bach-mach-quy-nguyen-2`, `nham-tiet-1`.
- Quạt đạt thì tới Thương, rồi Bút. Chủ dự án duyệt chung khi vẽ xong.
- Các việc chờ khác ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), gồm ánh hồng tím mảnh ở bốn nhân vật.
- Claude giữ hai đề xuất issue game, chờ lệnh đăng: [đặt chân Huyết Nguyệt ở hàng 214/256](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png), và đặt Sơn Băng ở phía trước người đánh vì vách đá che người nếu đặt đúng tâm.
- Các bản thử từ 02 giờ 36 chưa sao lưu.
