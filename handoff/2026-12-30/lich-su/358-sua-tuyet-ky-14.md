# Sửa ba tuyệt kỹ bản 14, rồi vẽ nền bãi săn · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao trước](357-kiem-tuyet-ky-13.md).

| Phần | Kết quả |
|---|---|
| Quyền 13 | **Đạt** hai màn. Bụi che kín lúc tượng vỡ, đốm rời đã hết |
| Đao 13 | **Đạt** hai màn |
| Bách Mạch 13 | Hình và nhịp **đạt**. Xuất lại GIF: mặt và tay người cầm trượng bị ngả xanh do bảng màu |
| Cổng Bút mực 3 | **Đạt**, đếm đủ tám cổng trên hai nền, hai hướng. Chờ chủ dự án chọn nét |
| Quạt 13 | Hồ, bảy dây, cánh hoa màn ngang **đạt**. Mép cắt trăng và lúc sóng vỡ **chưa đạt** |
| Cung 13 | Nhịp dây, nhịp đổi dáng và lông lửa **đạt**. Đầu cháy của tên và lúc tan **chưa đạt** |
| Thương 13 | Mực sau rồng, hết chùm tia cũ: **đạt**. Lúc rồng tan **chưa đạt** |

## Thứ tự

| Nhóm | Việc | Ai làm | Nơi lưu, dưới `assets/imagegen/hieu-ung/ban-thu/` |
|---:|---|---|---|
| 1 | [Quạt](#1-quạt-110) | Phiên chính. Chỉ vẽ thêm một hình bọt | `30-tuyet-ky-14/quat/` |
| 1 | [Cung](#2-cung-chỉ-script-110), [Thương](#3-thương-chỉ-script-110), [bảng màu GIF](#4-bảng-màu-gif-chỉ-script-110) | Phiên chính, chỉ script | `30-tuyet-ky-14/<chiêu>/` |
| 2 | [G2 lượt 1: nền bãi săn](../viec-sau-duyet.md#g2-phần-còn-lại), [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111) | Phiên chính, vì ô sau cắt từ ô trước | `30-map-san-1/` |
| 3 | D, A2 với nhịp thở mới, L, M, E theo [nhóm 3 của bản 354](354-sua-quyen-ve-cung-quat.md#thứ-tự) | Như bản 354 | Như bản 354 |

Xong nhóm 1 thì giao Claude kiểm. Nhóm 2 và 3 còn sức mới làm, làm được phần nào giao phần đó.

Tọa độ theo khung GIF, ngang 640 × 360, dọc 270 × 584. Số khung đếm từ 0. Chép từ `30-tuyet-ky-13/` rồi sửa bản chép. Giữ nguyên dáng người, bố cục khung đỉnh, nín 1.250–1.400 ms, mốc chạm, đứng hình 90 ms, tổng 2.600 ms và mọi phần đã đạt.

## 1. Quạt, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

| Câu | Còn sai | Sửa |
|---|---|---|
| 8 | Trăng bị cắt thẳng đứng ở chỗ hồ chưa lan tới: ngang khung 14 quanh (263, 205), khung 58 quanh (277, 208); dọc khung 13 quanh (148, 314), khung 61 quanh (117, 408). Dọc khung 12: mẩu trăng ló dưới chân người khi chưa có hồ | Cho hồ đi trước trăng theo [bảng mốc](#mốc-hồ-và-trăng). Trăng chỉ có mặt khi hồ đã phủ hết bề ngang của nó, nên bỏ được điều kiện `has_water` |
| 8 | Trăng bị khấc vuông ở mép nước: ngang khung 20–21 quanh (276–328, 215), khung 48–50; dọc khung 17 quanh (150, 390), khung 53. Nguyên nhân: `surface` lấy điểm nước đầu tiên của từng cột, mà hình hồ có khe hở nên nhảy bậc | Cắt trăng theo **một** đường mặt nước trơn, lệch tối đa 2 px giữa hai cột liền nhau. Tô kín khe hở giữa đường đó và hồ bằng nước lấy từ `ho.png`, rồi đặt một viền bọt dày 2–3 px dọc đường cắt. Khi trăng lên hẳn thì trả lại hồ như bản 13. Bỏ `connected_moon` nếu không còn mảnh rời |
| 3, 10 | Sóng quá nhỏ so với một tuyệt kỹ. Ở 1.690 ms, ngay sau đứng hình, sóng gần như mất hẳn. Nguyên nhân: `elapsed=t-1600` tính cả 90 ms đứng hình | Sóng cao dần từ 20 tới 56 px. Tính lúc vỡ từ 1.690 ms, sóng đổ trong 1.690–1.930 ms |
| 10, 11 | Ngang khung 41–46, dọc 41–44: bọt là vài vạch trắng gãy khúc như que, vì cắt từ `song.png` | Bỏ `foam_bits`. Vẽ `bot.png` theo [prompt](#bọt-sóng). Bọt bung sang hai bên, rộng 40 tới 150 px, cao tối đa 45 px, rồi xẹp xuống mặt hồ trước 2.050 ms. Nằm sau boss, dưới vòng đỏ, không che bóng boss quá nửa |
| 7 | Dọc khung 23–47: ba cánh hoa to chồng nhau quanh (150, 330), dính mép trái boss và gần như đứng yên | Dời khỏi khoảng giữa người và boss, và khỏi vòng đỏ. Không cánh nào chồng nhau |

### Mốc hồ và trăng

Claude tính bằng công thức trong `dong.py`: hồ luôn phủ hết bề ngang trăng, trăng đi tối đa 41 px mỗi khung ở màn ngang và khoảng 44 px ở màn dọc. Chưa dựng thử hình.

| | Ngang | Dọc |
|---|---|---|
| Hồ lan | `smooth((t-420)/380)` | Như ngang |
| Trăng lên | 560–860 ms | 500–880 ms, `ease=.9*phase+.1*smooth(phase)` |
| Trăng lặn | 1.910–2.250 ms | 1.910–2.310 ms, cùng `ease` |
| Hồ rút | `smooth((2560-t)/310)` | Như ngang |

Dây vẫn bắt đầu ở 880 ms, đủ bảy dây ở 1.250 ms.

### Bọt sóng

Lưu `bot.png` và `prompt-bot.txt`. Ảnh 1 là [`song.png`](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-13/quat/song.png):

```text
Image 1 = the water to match exactly: same deep teal, turquoise light, pale foam, line style and brightness.
Draw ONE low, wide splash of a wave that has just broken, seen from the same three-quarter side view. Rounded clumps of white foam in the middle, two water tongues thrown out low to the left and right, and a few round droplets close to them. The top outline is uneven, with three or four soft peaks of different heights.
Width about 3 times the height. The bottom edge is irregular and thins out so it can sit on a lake without a visible seam.
Painted water with clear volume. No straight sticks, scratches, thin parallel lines, rings, arcs, tall column, glow halo, magic circle, moon, person, sky, ground or text.
Isolated, fully transparent background, wide margin.
```

## 2. Cung, chỉ script, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

| Câu | Còn sai | Sửa |
|---|---|---|
| 3 | Ngang khung 22, 24, 25, 26, 28: đầu đang cháy của tên là một đường thẳng đứng, rõ nhất ở lông đuôi quanh (72, 200) và đầu tên quanh (561, 205). Nhìn như tấm ảnh bị kéo rèm. Nguyên nhân: `contour` chỉ lệch khoảng 2 px giữa các hàng | Mép cháy thành 5–7 lưỡi lửa dài ngắn khác nhau, từ 10 tới 28 px. Thân tên ở giữa đi trước, lông và dải gió hai bên theo sau. Phần đã hiện vẫn đậm hoàn toàn. Áp cho cả màn dọc |
| 8, 10 | Ngang khung 52–54: vệt cháy dưới đất thành một dải xám mờ nằm ngang trên nền tuyết | Vệt co từ hai đầu vào giữa trong 1.900–2.200 ms, mất hẳn trước khi nền sáng lại. Không giảm độ đậm cả khối |
| 10 | Ngang khung 51–55, dọc 47–52: cánh cung tan với mép mờ rộng, các sợi nhòe chồng lên nhau | Mép tan rộng tối đa 20 px thay cho 65 px, theo thớ lông |
| 10 | Ngang khung 53–56, quanh (320, 305): hai sợi lông chồng nhau nhìn như con dơi | Hai sợi bất kỳ cách nhau ít nhất 20 px |

## 3. Thương, chỉ script, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

| Câu | Còn sai | Sửa |
|---|---|---|
| 8 | Ngang khung 37–38, quanh (225–285, 140–200): thân rồng bị khoét một quầng nền xám quanh đầu người | Bỏ đoạn "soft pocket" trong `frame()`. Rồng đi sau lưng người như màn dọc, người tách nền nhờ viền tím sẵn có. Luật "gai cách tóc 8 px" chỉ dùng cho khung 26–30 |
| 3 | Ngang khung 38–39: rồng tan thành nhiều dải rời, đáy và đầu dải cắt phẳng: khúc quanh (20–130, 225), (115–150, 160) và khúc trôi cạnh mũi thương (315–390, 180). Dọc khung 39 cũng vậy | Mép tan là chùm sợi cọ thuôn nhọn, dài lệch nhau 30–90 px, chạy theo chiều thân tại đúng chỗ đó, không theo hàng ngang của ảnh nguồn. Sau mỗi khung chỉ giữ phần còn dính với đầu rồng, cộng tối đa sáu giọt mực nhỏ hơn 6 px |
| 3 | Ngang khung 39 sang 40: còn 270 px thân rồng rồi mất sạch trong một khung | Bắt đầu tan từ 1.790 ms. Mỗi khung mép tan đi tối đa 110 px. Khung cuối còn không quá 60 px thân sát mép phải |
| 3 | Ngang khung 33: nét cọ đen sau lưng người thành một đám khói xám rồi mất ở khung 34 | Đứt thành ba tới năm sợi mảnh dần, vẫn đậm màu, mất hẳn ở 1.900 ms |
| 10 | Ngang khung 30–33: gốc của vệt mực là một đốm sáng trắng rời khỏi mũi thương, trôi một mình trong vòng đỏ | Từ 1.590 ms bỏ phần gốc sáng, chỉ để các vệt mực rơi |

Các vệt mực tỏa ra từ mũi thương ở khung 26–27 là hình chủ dự án đã chọn, giữ nguyên.

## 4. Bảng màu GIF, chỉ script, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Sáu script đang dùng `quantize(256, method=2)`, làm da người ngả xanh vàng ở Bách Mạch dọc khung 20–47. Claude đã thử trên một khung: `im.quantize(256, method=0, kmeans=3, dither=0)` giữ đúng màu da và màu trượng.

Dùng cách này khi xuất Quạt, Cung, Thương. Với Bách Mạch, chỉ xuất lại GIF vào `30-tuyet-ky-14/truong/`, không đổi hình. Quyền và Đao không thấy lỗi này, không xuất lại.

## Tiêu chí

- [ ] Quạt, Cung, Thương: GIF ngang và dọc tốc độ thật, ngang chậm ¼, `khung.csv`, và `sua.jpg` với bản 13 ở trên, bản 14 ở dưới, đủ các khung nêu trên.
- [ ] Quạt: phóng 3 lần mọi khung có trăng chạm nước, không còn cạnh thẳng đứng hay bậc vuông nào.
- [ ] Quạt: ở 1.690 và 1.770 ms, che tên chiêu vẫn thấy ngay một con sóng vừa vỡ vào boss.
- [ ] Cung: mép cháy của tên không có đoạn thẳng đứng nào dài hơn 8 px.
- [ ] Thương: không khung nào có mảnh rồng rời dài hơn 12 px, và không thấy nền lọt giữa người và thân rồng.
- [ ] Bách Mạch: màu da ở khung 20, 28, 35, 42 khớp với `nam-nhip-doc.jpg`.
- [ ] Mặt người, mặt boss, vòng đỏ và thanh chiêu không bị che. Các phần đã đạt không đổi.
- [ ] Xem từng cặp khung liền nhau và ghi lỗi còn thấy vào bản giao.

Mép cắt trăng đã sửa một lần ở bản 13, bản 14 là lần hai. Lần ba vẫn chưa đạt thì Claude giao chủ dự án quyết.

## Chờ chủ dự án chọn

**Bút dùng nét nào?** [Ảnh so](../../../assets/imagegen/hieu-ung/ban-thu/30-muc-3/but/so.jpg): cột trái là bản 9 tím, cột phải là bản mực đã sửa màu. Claude đề xuất **bản mực**, vì hợp với cây bút, dáng mái dễ nhận hơn và đi cùng kiểu với Thương. Đổi lại, cổng xám kém rực hơn cổng tím. Chưa chọn thì chưa dựng chuyển động Bút.

## Claude đã kiểm gì

- Tách khung 12 GIF tốc độ thật, xem bảng khung có mốc thời gian. Hai subagent xem đủ các bảng của sáu chiêu. Phiên chính mở lại phần lớn bảng, phóng to các chỗ báo lỗi và chỗ nghi, và đọc script để tìm nguyên nhân.
- Cổng Bút: ảnh so, tám ảnh, hai ảnh ngang cỡ đầy đủ.
- Chấp nhận, không sửa: trăng của Đao mờ dần cả khối lúc cuối, có từ bản 12. Kim Bách Mạch chạm tay áo rồi mất, vì vòng sáng và số hồi máu hiện cùng lúc. Chùm tia vàng của Cung lúc trúng, vì chủ dự án mới bỏ tia ở Thương. Màn dọc của Cung không thấy dây lớn, theo bố cục bản 9.
- **Chưa kiểm:** GIF chạy liên tục ở tốc độ thật và chậm ¼, vì chỉ xem được từng khung. Hướng trái khi chuyển động, chạy trong game, câu 9 thay đồ, clip `di.mp4` của làng.

## Không được ghi đè

`30-tuyet-ky-13/`, `30-muc-3/` và [danh sách bản 356](356-sua-cung-quat-13.md#không-được-ghi-đè). Giữ Cầu đá, hai lối ra và tọa độ đã chốt trong [bản 356](356-sua-cung-quat-13.md#chủ-dự-án-đã-quyết). Chưa có lệnh "merge V4": không thay bộ đang dùng, không ship hình, không ghi duyệt. Các việc chờ khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
