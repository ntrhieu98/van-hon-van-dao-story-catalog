# Xóa vết ghép ở cầu, sửa bốn tuyệt kỹ, rồi thử thuỷ mặc · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao trước](351-kiem-dot-1-ban-10.md). Sa Hạt đạt. Map và bốn tuyệt kỹ còn vài chỗ, mỗi chỗ ghi rõ khung và cách sửa bên dưới.

| Phần | Đã đạt, giữ nguyên | Chưa đạt |
|---|---|---|
| Cầu đá 6 | Đường ra cầu thông, người không xuyên lan can, lớp che đúng, năm cọc | Vết ghép dọc và mép tuyết mới, xem [việc 1](#1-vết-ghép-ở-đầu-cầu-111) |
| Sa Hạt 8 | **Đạt cả hình.** Viền càng liền, cỡ trong game sạch | |
| Đao 10 | **Đường ngang ở chân trời đã hết, cả hai màn.** Lửa không lặp mẫu | Máu quay về đao, nhịp đáp đất |
| Quyền 10 | Mặt thần tướng, khung chạm, lớp đất | Thế co tay ngang, chỗ nối sang cú đấm, lúc sụp |
| Thương 10 | **Màn ngang đạt.** Cỡ người và cỡ đầu rồng ổn định | Màn dọc: đường rồng vào, người bị cắt mép trái |
| Bách Mạch 10 | Bố cục 1.600 ms, mặt ba người, số hồi máu lệch nhịp, sen tan thành đốm sáng | Gốc rễ màn dọc bị cắt phẳng, ánh ngọc và kim đứng yên |

## Thứ tự

| Nhóm | Việc | Ai làm | Nơi lưu, dưới `assets/imagegen/hieu-ung/ban-thu/` |
|---:|---|---|---|
| 1 | [Vết ghép ở đầu cầu](#1-vết-ghép-ở-đầu-cầu-111) | Phiên chính | `30-map-mau-7/` |
| 2 | [Đao, Quyền, Thương, Bách Mạch](#2-bốn-tuyệt-kỹ-110) | `ve_hinh`, mỗi agent một chiêu, tối đa ba agent cùng lúc | `30-tuyet-ky-11/<chiêu>/` |
| 3 | [Q: hai ảnh tĩnh thuỷ mặc](../viec-sau-duyet.md#việc-q-thử-nét-thuỷ-mặc-trên-bút-và-thương-110) | `ve_hinh` | `30-muc-1/` |
| 4 | [D: ba làng](../viec-sau-duyet.md#việc-d-vẽ-nét-phần-ngoài-của-bốn-làng-56), [A2](../viec-sau-duyet.md#a2-sáu-hệ-còn-lại), [L](../do-hoa-con-thieu.md#l-hiệu-ứng-trúng-đòn-và-lên-cấp-58), [M](../do-hoa-con-thieu.md#m-icon-còn-thiếu-57-10), [E](../viec-sau-duyet.md#việc-e-nhân-vật-story-bảng-theo-mã) | Như [bản 350](350-sua-dot-1-lan-2.md#thứ-tự) | Như bản 350 |

Xong nhóm 1 và 2 thì giao Claude kiểm. Nhóm 3 và 4 còn sức mới làm, làm được phần nào giao phần đó. Cung và Quạt vẫn chờ Đao, Quyền, Thương đạt. Bút động chờ chủ dự án chọn ở việc Q.

## 1. Vết ghép ở đầu cầu, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

Câu 8. Chép từ `30-map-mau-6/`. Nhìn ở cỡ thật trong [toàn cảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-6/toan.jpg) vẫn thấy ba chỗ:

- Một đường dọc thẳng ở x khoảng 1845, y 960–1170: đá cuội bị cắt đôi, hai bên khác độ sáng. Hiện rõ trong GIF khung 43–46.
- Một vệt nhòe dọc ở x khoảng 1960, y 1020–1110.
- Mép tuyết mới, y khoảng 960–1020, chảy thành tua dọc như băng nhỏ giọt. Các mép tuyết khác trong map là cụm bông tròn.

Script ghép hai mảng đã không liền, nên lần này **dùng ImageGen** sửa đúng vùng đó. Cắt ô vuông x 1600–2300, y 750–1450 từ nền chưa có cầu, cây và quái, rồi dùng làm ảnh 1:

```text
Image 1 = the exact map tile to repair. Keep camera, scale, colors, light direction and every stone outside the repair area unchanged.
Repair only the center: remove the straight vertical seams and smeared streaks in the brown cobbled road, so the road reads as one continuous hand-painted surface with whole, uncut stones that follow the same direction as the road around them.
Repaint the lower edge of the blue-white snow patch under the dark rock: soft rounded snow clumps, the same as the snow edges elsewhere in the image. No icicles, no vertical drips.
No new objects, no plants, no footprints, no people, no bridge, no text.
```

Chỉ lấy vùng x 1800–2130, y 930–1220, mép trộn gợn theo khe đá, không trộn theo đường thẳng.

- [ ] Cắt 800 × 500 quanh (1960, 1050) ở cỡ thật: không thấy đường thẳng, vệt nhòe hay viên đá bị cắt đôi. Nộp bản 6 và bản 7 cạnh nhau, thêm ảnh phóng 4 lần.
- [ ] Ngoài vùng trên, nền giống bản 6 từng điểm ảnh. Cầu, cọc, cây, quái và tuyến đường giữ nguyên.
- [ ] Nộp lại `toan.jpg` và `di.gif`.

## 2. Bốn tuyệt kỹ, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Chép từ `30-tuyet-ky-10/<chiêu>/`. Giữ mốc nín 1.250–1.400 ms, đứng hình 90 ms, tổng 2.600 ms. Bách Mạch không đứng hình. Tọa độ theo khung GIF, ngang 640 × 360, dọc 270 × 584. Số khung đếm từ 0.

### Đao

| Câu | Còn sai | Sửa |
|---|---|---|
| 10 | Khung 32–37: máu là một sợi dây đỏ đều nét. Ngang thì quấn vòng quanh cổ tay, dọc thì vắt qua cánh tay. Không dải nào tới lưỡi đao | Bỏ dải vẽ bằng script. Vẽ ba dải theo [prompt máu](#prompt-máu-của-đao), đặt **sau** người và trước trăng |
| 10 | | Ngang: từ mép khe trăng trái quanh (400, 140) cong chữ S xuống giữa lưỡi quanh (368, 236). Dọc: từ đáy trăng quanh (128, 300) xuống khe trống giữa người và boss, tới giữa lưỡi quanh (155, 435) |
| 10, 11 | | Ba dải lệch nhau 70 ms. Mỗi dải tới lưỡi thì chìm vào trong 60 ms và cả lưỡi sáng thêm một nấc rõ rệt. Khung 2.300 ms lưỡi sáng nhất, không còn dải nào |
| 3 | Khung 24–30, dọc rõ nhất: người đã ở thế khuỵu gối mà vẫn trượt xuống khoảng 60 px | Rơi nhanh dần và chạm đất trong 100 ms sau lúc đứng hình, có bụi ở chân. Sau đó chân đứng yên |
| 3 | Khung 37 sang 38: bật sang thế đứng và đổi chỗ | Giữ nguyên điểm chân trụ khi đổi dáng |

#### Prompt máu của Đao

Lưu `dao/mau.png`. Ảnh 1 là [`trang-goc.png`](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-10/dao/trang-goc.png):

```text
Image 1 = color, line and light reference only: deep crimson with thin bright orange-red veins. Do not draw the moon.
Draw exactly 3 separate streams of flowing blood pulled through the air by magic, wide empty gaps between them, each flowing from LEFT (tail) to RIGHT (head).
Each stream has one lazy S-curve, a heavy swollen teardrop head, a body that swells and pinches unevenly, and a tail that breaks into two or three thin threads and a few stretched droplets. Dark crimson body, one thin bright highlight along the upper edge.
The three streams differ in length and curve. Liquid, not rope, not ribbon, not tube, not a needle.
Isolated, fully transparent background, wide margin, nothing cropped. No moon, blade, person, ground, circle, sparkles or text.
```

Chỉ xoay, lật và đổi cỡ đều hai chiều, không uốn bằng script. Đầu dày 6–8 px trong khung GIF.

Đây là lần sửa thứ ba của máu. Lần này vẫn chưa đọc ra máu thì dừng và ghi rõ, Claude sẽ hỏi chủ dự án có bỏ hẳn máu, chỉ cho lưỡi đao sáng dần không.

### Quyền

| Câu | Còn sai | Sửa |
|---|---|---|
| 2, 7 | Ngang, khung 20–25: [`tay-co.png`](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-10/quyen/tay-co.png) vẽ đẹp, nhưng khuỷu nằm sau lưng người và chìm vào ngực cùng màu. Chỉ còn đọc ra nắm đấm | Giữ hình. Dời tay sang phải khoảng 40 px để khuỷu lộ hẳn ở bên phải người. Giới hạn cũ x ≤ 320 đổi thành **x ≤ 365**. Phần ngực ngay sau tay tối đi 35–40% để tách lớp |
| 3 | Ngang, khung 26: tay co và tay duỗi mờ chồng lên nhau, thấy hai nắm đấm | Không làm mờ chéo. Một khung chỉ có một cánh tay: tay co lùi 8 px, khung sau là tay duỗi kèm vệt đá kéo theo hướng đấm |
| 8 | Dọc, khung 18–37: đầu nhọn của cẳng tay chìa ra bên phải nắm đấm, nắm đấm như dán đè lên | Giấu đầu nhọn sau cổ tay, cẳng tay thu vào đúng bề ngang cổ tay |
| 3 | Khung 38–47, hai màn: từng khối lớn tụt xuống đất gần như không xoay, đầu và thân chìm nguyên hình. Vài ô vuông sẫm đứng yên giữa trời | **Đổi cách làm, không trượt khối nữa.** Xem dưới |
| 7 | Ngang, khung 8: một mảnh cam hiện trước khi đất nứt. Khung 48: còn một khối trôi một mình | Bỏ hai mảnh đó |

Cách vỡ mới: vẽ một bảng đá vụn và bụi. Từ 1.900 ms, vết nứt sáng lan từ nắm đấm về đầu trong 150 ms. Sau đó từng khối **nổ tại chỗ**: một khung chớp ở đường nứt, khung kế tiếp khối biến mất, thay bằng ba đến bốn viên đá vụn và một cụm bụi trùm đúng chỗ đó. Thứ tự: nắm đấm, cẳng tay, vai phải, vai trái, tay trái, ngực, đầu, cách nhau 40–60 ms. Đá vụn rơi nhanh dần, mỗi viên xoay 40–120°, nảy nhẹ một lần rồi mờ đi. Màn dọc chỉ có nắm đấm, cẳng tay và bắp tay.

Lưu `quyen/da-vun.png`. Ảnh 1 là [`than-tuong.png`](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-10/quyen/than-tuong.png):

```text
Image 1 = material, color, facet size, outline and light direction to match: amber rock with thin glowing cracks. Do not draw the giant.
Draw a sheet of separate objects with wide empty gaps between them:
Row 1: 5 large broken rock chunks, each a different irregular angular shape. Row 2: 7 small shards. Row 3: 3 puffs of warm brown dust, each a rounded billowing clump with a soft broken edge, clearly different in shape.
The rocks show fresh broken faces with a fading orange glow inside the cracks. No recognizable hand, face or armor part.
Isolated objects, fully transparent background, nothing cropped or touching. No ground, person, circle, sparkles or text.
```

### Thương, chỉ màn dọc

| Câu | Còn sai | Sửa |
|---|---|---|
| 3 | Khung 14–21: đầu rồng dựng đứng giữa người và boss, rồi trong hai khung 19–21 thân dưới biến mất, đầu xoay khoảng 90° | **Bỏ đoạn vòng từ dưới lên.** Rồng vào từ **mép trên bên trái**: 450 ms mõm ló ra quanh (0, 110), đầu hơi ngẩng, rồi trườn theo một cung xuống đúng tư thế khung 25. Góc đầu đổi tối đa 12° mỗi khung, đi tối đa 45 px mỗi khung |
| 3 | Khung 20–25 chỉ thấy đầu và bờm | Cổ hoặc thân luôn nối đầu rồng với mép màn hình |
| 7 | Khung 0–25 và 36–48: mép trái cắt mất tóc, lưng và vạt áo của người | Tóc và lưng nằm trọn trong màn hình ở mọi khung, vạt áo được mất tối đa 8 px. Lúc chạm chỉ lao tới 12–18 px |
| 7 | Khung 33–34: hàm dưới ló ra bên dưới boss, giống mảnh rời | Rồng lướt qua **trên** đầu boss, hoặc mờ hết trước khi hàm xuống tới vòng đỏ |

Lần này không vẽ hình mới. Màn ngang chép nguyên GIF bản 10.

### Bách Mạch

| Câu | Còn sai | Sửa |
|---|---|---|
| 6 | Dọc, khung 12–25: hai rễ bị cắt phẳng ở y khoảng 346, hở khỏi sen, treo giữa không trung | Do dòng `fx.paste((0,0,0,0),...)` trong [`chuyen-dong.py`](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-10/truong/chuyen-dong.py) xóa một ô chữ nhật khi vòng của người giữa chưa hiện. Bỏ việc xóa, cho vòng vẽ đè lên rễ |
| 10, 11 | Hai màn, 1.400–1.900 ms: gần như không có gì chuyển động ngoài số và vòng | Một đốm sáng trắng ngọc dài 25–35 px chạy trong gân rễ từ tim sen tới vòng từng người, 250 ms mỗi người, lệch nhau 100 ms. Đốm tới nơi thì vòng bừng và số mới hiện |
| 10 | Kim đứng yên từ lúc sen nở tới lúc tan | Kim lơ lửng quanh sen lúc nín. Từ 1.400 ms bay thành từng cặp tới vai từng người cùng nhịp đốm sáng, chạm thì tan. Sau 1.900 ms không còn kim nào |

Đồng đội hạ người rồi đứng lên theo bản 350 là đủ, không cần dáng mới. Ánh sáng không phủ lên mặt.

### Tiêu chí

- [ ] Mỗi chiêu nộp GIF ngang tốc độ thật, ngang chậm ¼, dọc tốc độ thật, năm nhịp hai hướng, `khung.csv` và prompt đã dùng.
- [ ] Mỗi chiêu nộp `sua.jpg`: đúng các khung nêu trong bảng, bản 10 ở trên, bản 11 ở dưới, đủ hai màn.
- [ ] Xem từng cặp khung liền nhau: không hình nào nhảy chỗ, mất hẳn hoặc mờ chồng hai dáng.
- [ ] Các phần ghi đã đạt ở bảng đầu không đổi.

## Chủ dự án quyết

Không chặn việc của Codex. Vẫn chờ chọn [nhịp thở nam B7](350-sua-dot-1-lan-2.md#chủ-dự-án-quyết), trả lời được bằng một câu, ví dụ "thở mới". Map Cầu đá chưa mời duyệt cho tới khi bản 7 sạch vết ghép. Duyệt xong, Claude mới xin sửa tọa độ ở [game #388](https://github.com/giathanh/van-hon-van-dao/issues/388).

## Claude đã kiểm gì

- Map: toàn cảnh, 20 khung GIF qua cầu, phóng 3–4 lần đầu cầu và chỗ ghép.
- Sa Hạt: bản 6, 7, 8 phóng 5 lần và ở cao 160 px. So với bản 7 đổi 36 điểm ảnh, đều ở đầu chân và viền càng.
- Bốn tuyệt kỹ: hai subagent xem bảng khung của tám GIF. Phiên chính mở lại gần hết các bảng và phóng to những chỗ nêu trên.
- **Chưa kiểm:** xem GIF chạy liên tục ở tốc độ thật và chậm ¼, vì chỉ xem được từng khung. Chưa kiểm chạy trong game, câu 9 thay đồ, clip `di.mp4` của làng, hướng trái của bốn chiêu khi chuyển động.

## Không được ghi đè

`30-map-mau-6/`, `30-tuyet-ky-10/`, `chibi-30-8/` và [danh sách bản 350](350-sua-dot-1-lan-2.md#không-được-ghi-đè). Chưa có lệnh "merge V4": không thay bộ đang dùng, không ship hình, không ghi duyệt. Các việc chờ khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
