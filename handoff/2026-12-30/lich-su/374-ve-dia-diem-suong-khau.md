# Vẽ 29 địa điểm và hai cổng Sương Khẩu · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Nền 40 ô **đạt**, không phải vẽ lại ô nào. Việc tiếp là lượt hai của [G2](../viec-sau-duyet.md#g2-phần-còn-lại), [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111): vẽ hình rời rồi đặt lên nền. [Toàn cảnh nền](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/toan.jpg) · người đứng thử ở [vòng 1](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/vong-1-v2.jpg), [vòng 2](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/vong-2-v2.jpg), [vòng 3](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/vong-3-v2.jpg).

## Việc cần làm

Lưu mọi thứ trong `assets/imagegen/hieu-ung/ban-thu/30-map-san-3/`, không dùng `30-map-san-1/` vì đã có bản thử cũ.

1. **Vẽ hai hình khó trước:** Cầu gỗ hẹp (7) và Trại thợ săn (0). Đặt lên nền, tự soát theo "Xong khi", đạt rồi mới vẽ tiếp.
2. **Chia 27 địa điểm và hai cổng còn lại** cho tối đa ba `ve_hinh`, mỗi agent một thư mục con. Phiên chính chọn và ghép.
3. **Ghép lên nền** theo cách của [`ghep.py`](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-7/ghep.py), trên bản chép trong thư mục mới, mở rộng ra 8192×5120. Bảy địa điểm đã duyệt lấy nguyên hình, cỡ và vị trí từ `30-map-mau-7/`. Cây, đá và đồ nhỏ dùng lại hình trong `roi/`.

### Cách vẽ

- Dùng [prompt hình rời đã duyệt](../viec-sau-duyet.md#g1-mảng-thử-30723072-làm-trước), thay `[PROP]` theo bảng dưới. Ảnh 1 là `30-bai-san-2/fields/moc/tuyet-boss.png`. Đặt cạnh `30-map-mau-7/roi/moc1.png` đến `moc5.png` để so nét.
- Vẽ một hình mỗi lần. Tệp `diaN.png`, `N` là số ở bảng; hai cổng là `cong-lang.png`, `cong-tong.png`. Ghi prompt vào `prompt.txt`.
- Cao tính bằng px trên map, người cao 90 px. Vẽ gốc lớn hơn ít nhất hai lần rồi mới thu.
- Dấu + đỏ trong [ảnh vị trí 0–19](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/vi-tri-1.png) và [20–34, hai cổng](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-3/vi-tri-2.png) là tọa độ gốc trên nền thật.

| N | Địa điểm | x, y | Cao | `[PROP]` |
|---|---|---|---|---|
| 0 | Trại thợ săn, vùng an toàn | 4096, 4560 | 340 | `a hunters' camp as an open ring: two hide tents, a drying rack with pelts, a stacked woodpile and a warm campfire, wide empty walkway through the middle` |
| 1 | Miếu cổ | 1500, 3950 | 360 | `a small ancient mountain shrine with a snow-covered curved tile roof, cracked stone steps, a cold bronze incense burner, one collapsed corner` |
| 2 | Xưởng gỗ hoang | 6500, 3950 | 330 | `an abandoned open-sided sawmill shed with a sagging snowy roof, a rusted saw frame and stacked logs` |
| 3 | Cây thông ngàn năm | 3000, 2350 | 480 | `one colossal thousand-year-old pine with a thick twisted trunk, exposed roots, layered snowy branches and faded red prayer ribbons` |
| 4 | Cửa hang Băng Tuyền, bị băng bịt kín | 6900, 720 | 380 | `a tall cliff cave mouth completely sealed by a solid wall of blue-white ice, one thin natural crack, no opening, no light inside` |
| 5 | Hang Lang Vương | 1500, 760 | 360 | `a dark wolf-king den under jagged snowy rock slabs, claw marks on the stone, gnawed bones at the entrance` |
| 7 | Cầu gỗ hẹp | 2300, 1500 | theo bờ | `an old timber plank bridge crossing from the bottom edge to the top edge, rope railings, snow on the posts, two gaps showing missing plank ends at the sides, clear continuous walkway` |
| 8 | Suối nước nóng | 7350, 2900 | 200 | `a small hot spring pool ringed by dark wet stones with melted snow around it, turquoise water, a few thin painted steam curls` |
| 11 | Nghĩa trang tuyết | 620, 2800 | 200 | `a small snowy graveyard: six leaning plain stone markers, a low broken fence, one bare tree` |
| 13 | Mỏ Hàn Thiết | 7600, 1760 | 300 | `a mine entrance in a snowy rock mound with heavy timber props, an ore cart on short rails, dark blue-grey iron ore chunks` |
| 14 | Thác băng | 3000, 900 | 400 | `a frozen waterfall over a dark rock ledge, layered blue-white ice columns, a small ice pool at the foot` |
| 15 | Xe hàng đổ | 2750, 3550 | 170 | `an overturned wooden merchant cart with a broken wheel, spilled crates and cloth sacks half buried in snow` |
| 16 | Đồng Băng Tâm Thảo | 5350, 3600 | 130 | `a patch of about twelve pale ice-blue herbs with crystalline leaves growing in clumps through the snow` |
| 17 | Hồ câu trên băng | 7450, 4600 | 170 | `a small frozen pond with one round fishing hole, a low stool, a fishing rod on a forked stick and a fish basket` |
| 18 | Bia đá nứt | 335, 4784 | 150 | `a cracked upright stone stele on a tortoise base, inscription worn smooth and unreadable` |
| 19 | Rương thợ săn | 2812, 4815 | 80 | `a closed hunter's wooden chest with iron bands and a fur strap` |
| 20 | Lều bỏ hoang | 354, 356 | 170 | `an abandoned torn hide tent, half collapsed, snow piled on one side` |
| 21 | Bụi Băng Tâm Thảo | 1690, 2442 | 75 | `one single clump of pale ice-blue herbs with crystalline leaves` |
| 22 | Xác xe trượt | 5377, 4749 | 120 | `a wrecked wooden snow sled with a snapped runner and trailing ropes` |
| 24 | Đống lửa tàn | 7860, 415 | 60 | `a burnt-out campfire: ring of stones, charred logs, grey ash, no flame` |
| 25 | Cây sét đánh | 881, 1820 | 290 | `a tall dead tree split by lightning, charred black core, broken bare branches with snow` |
| 26 | Tượng đá phủ tuyết | 363, 3788 | 220 | `a weathered stone guardian beast statue on a square plinth, half covered in snow` |
| 28 | Cọc cờ Thương Tông | 6610, 2222 | 230 | `a tall timber banner pole with a plain blue spear-sect banner without symbols, stones piled at the foot` |
| 29 | Tổ Sương Ưng | 7862, 3725 | 250 | `a huge eagle nest of branches and frost on top of a narrow rock pillar, a few large pale feathers, no birds` |
| 30 | Bầy đá đứng | 3603, 3783 | 210 | `a loose circle of seven ancient standing stones of different heights, open centre, snow caps` |
| 31 | Mộ thợ săn | 1851, 4804 | 120 | `a lone hunter's grave: a stone cairn with an old bow and a worn fur hat resting on it` |
| 32 | Bẫy sập | 6418, 4803 | 110 | `a wooden deadfall trap: a heavy log propped on a trigger stick, rope and scattered twigs` |
| 33 | Khúc gỗ khổng lồ | 2298, 324 | 170 | `a gigantic fallen hollow log lying diagonally, snow on top, moss and icicles at the opening` |
| 34 | Vũng băng trong | 6431, 3080 | 100 | `a small irregular puddle of perfectly clear ice with frozen leaves visible inside, flat ground decal` |
| `cong-lang` | Cổng về làng | 4096, 5030 | 330 | `a wide timber village gate with two sturdy posts, a snowy tiled crossbeam and two unlit lanterns, open passage in the middle, blank signboard` |
| `cong-tong` | Cổng sang Thiên Phong Sơn | 5400, 90 | 360 | `a tall austere stone mountain gate with two spear-shaped pillars and a snowy lintel, open passage in the middle, blank signboard` |

### Chỗ dễ lỗi khi đặt

- **Đường phải thông.** Nhiều điểm nằm giữa đường. Hình đứng thì dời ra mép, chừa lối ít nhất 200 px. Trại và hai cổng cho đường đi xuyên qua. Hình dẹt (34, bụi cỏ 16, 21) được nằm sát đường. Ghi mọi tọa độ đã dời; issue game #388 cho phép dời.
- **Cầu gỗ hẹp:** nền chừa sông giữa hai đầu đường ở khoảng y 1350–1590. Cầu phải gối lên cả hai bờ, lòng cầu trùng hai đầu đường và rộng ít nhất sáu người. Tách lan can phía trước thành lớp riêng như `cau-truoc.png`.
- **Mỏ Hàn Thiết và Cây sét đánh** sát hàng đá bờ sông. Đặt phía nam hàng đá, không để chân hình nằm trên băng.
- **Thác băng** đặt tựa vào cụm đá lớn có sẵn ở đó, không để hai cụm đá chồng nhau lệch cỡ.
- **Cổng Thiên Phong Sơn** cao 360 mà điểm ở y 90, nên phần trên sẽ bị cắt. Dời chân cổng xuống khoảng y 400 theo đường.
- **Đá vẽ trong nền:** đo đá của cả 40 ô, ghi `da-nen.json` mới theo tọa độ toàn map. Tệp cũ chỉ có chín mảnh giữa và lấy gốc ở x 3072.
- **24 bãi quái:** chép `bo-cuc.json` sang thư mục mới rồi sửa trên bản chép. Phải dời tâm ba bãi vì đè lên đá: (340, 2006), (1835, 2629), (5447, 4853). Quái thử vẫn dùng hai hình cũ như `ghep.py`, né đá bằng `move`.

### Xong khi

- [ ] Đủ 29 địa điểm và hai cổng, nền trong suốt, không bị cắt, không chữ, không người hay thú.
- [ ] Đặt 31 hình cạnh bảy hình đã duyệt thì cùng nét, màu và hướng sáng từ trên trái. Tô đen vẫn đoán ra từng địa điểm lớn và vừa.
- [ ] Mọi đường và cả hai cầu đi thông, lối hẹp nhất 200 px. Cửa hang Băng Tuyền không có khe nào chui lọt.
- [ ] Không hình nào đứng trên băng sông, đè lên đá trong nền hoặc lơ lửng. Có bóng hoặc đống tuyết ở chân.
- [ ] Có `lop.json`, `bo-cuc.json`, `da-nen.json`, script ghép và danh sách điểm đã dời, gồm tọa độ cũ và mới.
- [ ] Có `toan.jpg` và ảnh 1280×720 có người cao 24% tại: Trại thợ săn, Cầu gỗ hẹp, Cửa hang Băng Tuyền, Hang Lang Vương, Mỏ Hàn Thiết, hai cổng.
- [ ] Có ảnh người đứng trước và sau Miếu cổ, Cây thông ngàn năm, Cầu gỗ hẹp để kiểm lớp che.
- [ ] [Studio review](../../../AGENTS.md#studio-game-review-đồ-họa) câu 6, 7, 8, 11 được trả lời, kèm chỗ còn phân vân.

Chưa hết thì giao phần đã xong và ghi rõ còn hình nào. Lượt sau, khi Claude kiểm đạt, là [ba loài quái G3](../viec-sau-duyet.md#g3-quái-của-map-mẫu), rồi [D, A2 với nhịp thở mới, L, M, E](../lich-su/354-sua-quyen-ve-cung-quat.md#thứ-tự).

## Claude đã kiểm gì

- **Đã sửa bằng script, không vẽ lại:** quầng trắng ở (6290, 4140), tuyết xám ở ngã ba (7090, 3075), vạch ngang mờ ở y 3072, các vết cắt dọc 20–30 px trên đường đất, mảng đất xanh rêu lạc vùng lạnh quanh (6900, 1200). Thay đổi nằm ở `recolour` và `quilt` trong [`nen-map.py`](../nen-map.py), vài dòng `dat` và `giu` ở ô 0-0, 6-1, 6-3, 7-3, và năm hàng điểm ảnh tuyết trong `net4-3.png`.
- **Đã xem ở 100%:** cả map trước khi sửa, trừ phần trong của chín mảnh đã duyệt, rồi gần hết các vùng thay đổi sau khi sửa. Đủ 40 ô 1024×1024. `nen-map.py thu` báo ok, sai khác trung bình 0,96. `30-map-mau-7/` không đổi.
- **Chấp nhận:** đất phía đông hơi đều như lát đá, giống ô 5-2 đã duyệt. Không bãi nào trống trọn 700×500, vì có đá nhỏ hoặc bờ sông như bản mẫu; quái né đá khi đặt.
- **Chưa kiểm:** chạy trong game, lớp che, bóng và chân trụ khi chuyển động, quay trái, bãi có quái thật, [phần còn lại của tuyệt kỹ 16](../lich-su/362-ve-nen-bai-san.md#claude-đã-kiểm-gì). Ảnh trong `30-map-san-2/mep/` là bản trước khi sửa, đừng dùng để đối chiếu.

## Không được ghi đè

- Trong `30-map-san-2/`: `nen/`, `nen-v1/`, `dat/`, mọi `net*.png`, `dat*.txt`, `prompt*.txt` và bản có hậu tố `-v1`, `-v2`, `-v3`. Không chạy lại `noi` cho cả map.
- `30-map-mau-7/` và [danh sách của bản 372](../lich-su/372-ve-nen-25-o.md#không-được-ghi-đè).

Chưa có lệnh "merge V4": không thay bộ đang dùng, không ship hình, không ghi duyệt. [Bút vẫn chờ chủ dự án chọn nét](../lich-su/358-sua-tuyet-ky-14.md#chờ-chủ-dự-án-chọn). Các việc khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
