# Sửa cổ tay Quyền và cổng Bút, rồi làm chuyển động Cung và Quạt · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao trước](353-kiem-cau-7-chieu-11.md).

| Phần | Kết quả |
|---|---|
| Cầu đá 7 | **Đạt.** Hết vết ghép và tua tuyết ở cỡ thật. Phóng 4 lần còn vài viên đá hơi mờ, trong game không thấy. Chờ chủ dự án duyệt |
| Thương 11 | **Đạt** hai màn |
| Bách Mạch 11 | **Đạt** phần hình. Còn kim màn dọc tắt sớm, sửa bằng script |
| Quyền 11 | Màn ngang **đạt**, trừ hai chỗ nhỏ. Màn dọc **chưa đạt:** cổ tay |
| Đao 11 | Cú đáp đất và chân trụ **đạt**. Máu vẫn không đọc ra sau ba lần, chờ chủ dự án quyết |
| Thương thuỷ mặc | **Đạt**, chờ chủ dự án chọn |
| Bút thuỷ mặc | Núi **đạt**. Cổng **chưa đạt**, còn một lượt vẽ |

## Thứ tự

| Nhóm | Việc | Ai làm | Nơi lưu, dưới `assets/imagegen/hieu-ung/ban-thu/` |
|---:|---|---|---|
| 1 | [Quyền](#1-quyền-110), [Đao và Bách Mạch](#2-đao-và-bách-mạch-chỉ-script-110), [cổng Bút](#3-cổng-bút-thuỷ-mặc-110) | `ve_hinh`, mỗi agent một phần, tối đa ba agent cùng lúc | `30-tuyet-ky-12/<chiêu>/`, `30-muc-2/but/` |
| 2 | [Cung và Quạt](#4-chuyển-động-cung-và-quạt-110) | `ve_hinh`, mỗi agent một chiêu | `30-tuyet-ky-12/cung/`, `30-tuyet-ky-12/quat/` |
| 3 | [D: ba làng](../viec-sau-duyet.md#việc-d-vẽ-nét-phần-ngoài-của-bốn-làng-56), [A2](../viec-sau-duyet.md#a2-sáu-hệ-còn-lại), [L](../do-hoa-con-thieu.md#l-hiệu-ứng-trúng-đòn-và-lên-cấp-58), [M](../do-hoa-con-thieu.md#m-icon-còn-thiếu-57-10), [E](../viec-sau-duyet.md#việc-e-nhân-vật-story-bảng-theo-mã) | Như [bản 350](350-sua-dot-1-lan-2.md#thứ-tự) | Như bản 350 |

Xong nhóm 1 và 2 thì giao Claude kiểm. Nhóm 3 còn sức mới làm, làm được phần nào giao phần đó. Cung và Quạt được mở vì phần còn lại của Đao và Quyền không ảnh hưởng tới hai chiêu này.

Tọa độ theo khung GIF, ngang 640 × 360, dọc 270 × 584. Số khung đếm từ 0. Mốc chung: nín 1.250–1.400 ms, đứng hình 90 ms, tổng 2.600 ms.

## 1. Quyền, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Chép từ `30-tuyet-ky-11/quyen/`.

| Câu | Còn sai | Sửa |
|---|---|---|
| 2, 4 | Dọc, khung 21–39: cẳng tay loe ra to gần gấp đôi nắm đấm, nắm đấm treo ở góc phải như dán vào. Góc nhọn của cẳng tay chìa ra ở (33, 300). Khung 23–26 còn một mẩu nhọn ló bên phải nắm đấm, quanh (118, 245) | Script đã sửa một lần chưa được. Dùng ImageGen vẽ **cả cánh tay liền một hình**, xem [prompt](#cánh-tay-dọc-của-thần-tướng) |
| 3 | Dọc, khung 40–42: khung 41 cẳng tay mất nhưng bắp tay kéo dài nhọn xuống dưới bụi, khung 42 mất hết | Cắt cánh tay mới thành ba phần: nắm đấm, cẳng tay, bắp tay. Đường cắt đi theo vết nứt. Mỗi phần nổ thì bụi và đá trùm ít nhất 60% đúng chỗ phần đó vừa đứng |
| 3 | Ngang, khung 45: thân biến mất, đầu còn lơ lửng một mình trong 50 ms | Ngực và đầu nổ **cùng một khung**, thêm một cụm bụi lớn sau lưng người |
| 7 | Ngang, khung 9: đốm cam mờ ở (142, 310) trước khi đất nứt | Bỏ đốm đó |

### Cánh tay dọc của thần tướng

Lưu `quyen/tay-doc.png`. Ảnh 1 là [`than-tuong.png`](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-11/quyen/than-tuong.png), ảnh 2 là [`nam-dam-phai.png`](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-11/quyen/nam-dam-phai.png):

```text
Image 1 = the stone giant: keep its amber rock material, glowing cracks, facet size, outline and light direction. Image 2 = its fist: keep the same design.
Draw ONLY one giant stone arm punching diagonally DOWN and to the RIGHT, as one connected piece: upper arm at the top left, a clear elbow, forearm, wrist, closed fist at the lower right, knuckles leading.
Correct arm anatomy: the forearm tapers toward the wrist, the wrist is slightly narrower than the fist, and the fist sits centered on the end of the forearm along the same axis. The fist is the largest and closest part.
No spikes, points or armor flaring out near the wrist. The top end of the upper arm is cut off by the canvas edge; everything else has a wide margin.
Isolated arm, fully transparent background. No head, torso, other arm, person, ground, dust, sparks or text.
```

- [ ] Tô đen cánh tay ở khung 24 và 30: đọc ra vai, khuỷu, cổ tay, nắm đấm. Bề ngang cổ tay bằng 75–95% nắm đấm.
- [ ] Khung chạm 1.480 ms vẫn chạm ngực boss, không che mặt người, mặt boss và vòng đỏ.

## 2. Đao và Bách Mạch, chỉ script, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

- **Đao, bản không máu.** Chép từ `30-tuyet-ky-11/dao/`, bỏ ba dải máu. Cả lưỡi sáng thêm ba nấc ở 2.050, 2.170 và 2.290 ms, nhìn ra được ở cỡ thật, sáng nhất ở 2.300 ms. Đây là bản để chủ dự án so với bản 11, chưa thay bản 11.
- **Đao, câu 8.** Khung 28–31, hai màn: đáy bụi là một đường ngang thẳng. Cho 6 px dưới cùng tan dần, mép dưới gợn 2–3 px.
- **Bách Mạch, câu 10.** Dọc, khung 34–37: kim của hai người đứng dưới tắt khi còn cách vai 50–80 px. Cho kim bay tới vai rồi mới tan, đúng lúc số hiện. Cặp kim của cô gái đang lệch phải khoảng 30 px, đưa về vai. Màn ngang giữ nguyên.

## 3. Cổng Bút thuỷ mặc, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Chép từ `30-muc-1/but/`. Câu 6, 11: cổng là một khối tím bóng, chân nhỏ giọt, trông như sáp chảy. Núi phía sau lại đúng là mực đen loang, nên hai thứ không cùng một bức tranh. Đây là lượt vẽ thứ hai và cũng là lượt cuối của cổng. Núi, người, boss, khóa, xích, vệt mực và vị trí tám cổng giữ nguyên từng byte.

Lưu `cong-goc-2.png`. Ảnh 1 là [`nui-goc-2.png`](../../../assets/imagegen/hieu-ung/ban-thu/30-muc-1/but/nui-goc-2.png), ảnh 2 là [`cong-dong-v9.png`](../../../assets/imagegen/hieu-ung/ban-thu/30-muc-1/but/cong-dong-v9.png):

```text
Image 1 = the ink to match exactly: black ink wash, gray dilution, dry-brush streaks, empty paper areas. Image 2 = shape and camera angle only: tall gate, curved roof, closed double door. Ignore its material and carving.
Paint this gate in the same black ink as image 1, as if painted in ten seconds with one wide brush: one thick stroke for each pillar, three sweeping roof strokes with flicked-up ends, one flat dark wash for the doors with a thin pale gap between them, two small ring handles.
Mostly near-black and gray. Violet appears only as a thin tint inside the diluted areas, never as the main color. Matte ink: no gloss, no glow, no wax, no fur, no crystal, no 3D shading.
At the base the ink spreads sideways and fades out like wet paper. No long vertical drips.
Isolated, fully transparent background, wide margin. No mountain, ground, chain, lock, person, seal, circle or text.
```

- [ ] Nộp lại tám ảnh và `so.jpg`: bản 9, bản mực 1, bản mực 2 cạnh nhau.
- [ ] Cổng và núi nhìn như cùng một người vẽ. Thu còn 640 × 360 vẫn đếm được tám cổng, cổng vẫn tách khỏi nền tối.

## 4. Chuyển động Cung và Quạt, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Chép lớp hình từ `30-tuyet-ky-9/cung/` và `30-tuyet-ky-9/quat/`. Khung đỉnh trùng bố cục [ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/tam-dinh.jpg) và [dọc](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/tam-dinh-doc.jpg). Theo [tiêu chí P2](../viec-sau-duyet.md#p2-chuyển-động) và [luật dàn dựng](332-tuyet-ky-wow.md#luật-dàn-dựng-chung).

| Mốc | Cung: Xuyên Vân Thần Tiễn | Quạt: Vọng Nguyệt |
|---|---|---|
| 0–450 ms | Nền tối dần. Người nâng cung, tay sau chạm dây | Nền tối dần. Người mở quạt trước ngực |
| 450–1.250 ms | Hai cánh cung lớn mọc từ tay nắm ra hai đầu. Dây lùi dần về sau cùng nhịp tay người kéo tới má, cánh cung cong thêm | Mặt hồ lan từ chân người ra hai bên. Trăng nhô từ dưới mặt nước lên tới chỗ đỉnh. Bảy dây buông từng sợi, cách nhau 60 ms, chạm bóng trăng |
| 1.250–1.400 ms | Nín: dây căng nhất, tên nằm yên | Nín: bảy dây căng, nước phẳng lặng |
| 1.400–1.900 ms | Người mở ngón, dây bật thẳng. Tên bay hết màn trong 100 ms. **1.600 ms** đường tên mới nổ, boss giật, đứng hình 90 ms | Người khép quạt. Bảy dây đứt cùng một khung. Sóng chạy sát mặt nước, tới boss lúc **1.600 ms**, boss giật, đứng hình 90 ms |
| 1.900–2.600 ms | Cung tan thành lông lửa rơi. Rãnh gió trên đất ở lại | Cánh hoa bay lên, hồ rút về chân người, trăng chìm xuống nước |

**Hình phải vẽ thêm bằng ImageGen,** ảnh 1 là `nguoi.png` của chiêu đó. Mỗi dáng là một thân liền, đầu lấy từ `nguoi.png`:

- Cung: dáng nâng cung chưa kéo, và dáng vừa buông: tay trước vẫn giữ giữa cung, tay sau mở ngón cạnh má, dây thẳng.
- Quạt: dáng vừa khép quạt, tay nắm đúng chốt, quạt khép chỉ về phía boss.

```text
Image 1 = the exact character: keep the same face, hair, robe, colors, body proportions, line style, light and three-quarter view facing right.
Redraw the same person in one new pose: <POSE>.
Both hands and all fingers clearly visible, feet in the same place as image 1. One whole connected body, not separate parts.
Isolated character, fully transparent background, wide margin. No effects, glow, ground, shadow or text.
```

**Bài học từ bốn chiêu trước, áp dụng ngay từ bản đầu:**

- Đổi dáng thì đổi trong một khung, chân trụ giữ nguyên chỗ. Không mờ chồng hai dáng hay hai hình.
- Vật lớn đi vào phải nối với mép màn hình hoặc với gốc của nó. Không vết cắt thẳng, không hình cứng trượt cả khối.
- Một vật đi tối đa 45 px và xoay tối đa 12° mỗi khung, trừ tên và cú đánh. Cỡ người lệch tối đa 3%.
- Tan thì vỡ hoặc rút tại chỗ, có vụn hoặc bọt nước che chỗ vừa mất.
- Thứ nhỏ phải khác màu nền sau nó. Dây của Quạt cần viền sáng ngọc khi nằm trên trăng.
- `cung.png` đang có sẵn dây. Xóa dây khỏi hình, vẽ dây bằng hai đoạn thẳng từ hai đầu cánh tới điểm kéo. Cánh trên và cánh dưới chỉ xoay quanh tay nắm, tối đa 6°.
- Quạt không dùng `bong-trang.png`, vì đó là vệt ngoằn ngoèo. Bóng trăng làm như [bản 338](338-sua-tuyet-ky-v5.md).

### Tiêu chí

Áp dụng cho nhóm 1 và 2:

- [ ] Mỗi chiêu nộp GIF ngang tốc độ thật, ngang chậm ¼, dọc tốc độ thật, năm nhịp hai hướng, `khung.csv` và prompt đã dùng.
- [ ] Quyền, Đao, Bách Mạch nộp `sua.jpg`: các khung nêu trên, bản 11 ở trên và bản 12 ở dưới.
- [ ] Cung và Quạt nộp ảnh khung đỉnh cạnh ảnh đã duyệt hướng, hai màn.
- [ ] Xem từng cặp khung liền nhau, ghi lỗi còn thấy vào bản giao.
- [ ] Các phần đã đạt không đổi. Mặt người, mặt boss, vòng đỏ và thanh chiêu không bị che.

## Chủ dự án quyết

Không chặn việc của Codex. Trả lời được bằng một câu, ví dụ "thở mới, duyệt map, Thương mực, Đao bỏ máu".

1. **Nhịp thở nam B7:** trái là bản cũ, phải là bản mới. [GIF](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhip-1/tho-180-0-1.gif). Claude đề xuất bản mới.
2. **Map mẫu Cầu đá:** [toàn cảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-7/toan.jpg) · [GIF chạy qua cầu](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-7/di.gif). Claude đề xuất duyệt để vẽ tiếp bãi săn. Duyệt xong, Claude mới xin sửa tọa độ ở [game #388](https://github.com/giathanh/van-hon-van-dao/issues/388).
3. **Thương, tia sáng hay nét mực:** [bản cũ và bản mực cạnh nhau](../../../assets/imagegen/hieu-ung/ban-thu/30-muc-1/thuong/so.jpg). Claude đề xuất nét mực: rồng nổi hơn và hết chùm tia giống các chiêu khác. Bút chờ cổng vẽ lại rồi mới hỏi.
4. **Máu chảy về lưỡi đao:** đã sửa ba lần, máu đỏ trên trăng đỏ vẫn chìm. [Bản hiện tại](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-11/dao/dao-ngang.gif). Claude đề xuất bỏ máu, chỉ để lưỡi đao sáng dần. Codex đang làm bản đó để so.

## Claude đã kiểm gì

- Map: toàn cảnh, 20 khung GIF qua cầu, chỗ ghép phóng 4 lần. So toàn cảnh với bản 6 chỉ khác trong vùng được sửa.
- Bốn tuyệt kỹ: hai subagent xem bảng khung của tám GIF. Phiên chính mở lại phần lớn các bảng, phóng to cổ tay Quyền, máu và bụi của Đao, mõm rồng, kim và đốm sáng của Bách Mạch.
- Thuỷ mặc: ảnh so của cả hai chiêu, ngang và dọc, cỡ 640 × 360.
- Chấp nhận, không sửa: Thương dọc khung 10–11, hàm trên và hàm dưới ló vào thành hai mẩu trong 100 ms. Đỉnh sen Bách Mạch chạm mép trên, đúng bố cục ảnh tĩnh đã đạt.
- **Chưa kiểm:** GIF chạy liên tục ở tốc độ thật và chậm ¼, vì chỉ xem được từng khung. Hướng trái khi chuyển động, chạy trong game, câu 9 thay đồ, clip `di.mp4` của làng.

## Không được ghi đè

`30-map-mau-7/`, `30-tuyet-ky-11/`, `30-muc-1/` và [danh sách bản 352](352-sua-dot-1-lan-3.md#không-được-ghi-đè). Chưa có lệnh "merge V4": không thay bộ đang dùng, không ship hình, không ghi duyệt. Các việc chờ khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
