# Sửa Cung và Quạt, vài chỗ nhỏ ở ba chiêu, màu cổng Bút · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao trước](355-kiem-tuyet-ky-12.md).

| Phần | Kết quả |
|---|---|
| Đao 12, bản không máu | Lưỡi sáng dần và đáy bụi **đạt** hai màn. Chủ dự án đã chọn bản này. Còn một giọt máu rời ở màn dọc |
| Bách Mạch 12 | Nhịp kim và số **đạt**. Màn dọc còn hai chỗ nhỏ |
| Quyền 12, màn dọc | Cánh tay **đạt**, đọc rõ là một cánh tay liền với nắm đấm. Còn một đốm sáng rời. Claude bỏ mức 75–95%: cổ tay 57% nắm đấm nhìn tự nhiên, mức cũ đặt sai. Không cần chủ dự án quyết nữa |
| Quyền 12, màn ngang | **Chưa đạt** một chỗ: bụi ở khung 45 |
| Cung 12 | Ba dáng người **đạt**: cùng mặt, tóc, cỡ, chân đứng yên. Hiệu ứng **chưa đạt** |
| Quạt 12 | Hai dáng người **đạt**, tay nắm đúng chốt. Hiệu ứng **chưa đạt** |
| Cổng Bút mực 2 | Hình vẽ **đạt**, không vẽ lại. Màu **chưa đạt**: quá sáng, viền trắng nhìn như lông thú, trong khi núi là mực đen |

## Thứ tự

| Nhóm | Việc | Ai làm | Nơi lưu, dưới `assets/imagegen/hieu-ung/ban-thu/` |
|---:|---|---|---|
| 1 | [Quạt](#1-quạt-110) | `ve_hinh` | `30-tuyet-ky-13/quat/` |
| 1 | [Cung](#2-cung-110) | `ve_hinh` | `30-tuyet-ky-13/cung/` |
| 1 | [Quyền, Đao, Bách Mạch](#3-quyền-đao-và-bách-mạch-chỉ-script-110) và [màu cổng Bút](#4-màu-cổng-bút-chỉ-script-110) | Phiên chính, chỉ script | `30-tuyet-ky-13/<chiêu>/`, `30-muc-3/but/` |
| 1 | [Thương mực](#5-chuyển-động-thương-mực-110) | Phiên chính, chỉ script | `30-tuyet-ky-13/thuong/` |
| 2 | [G2 lượt 1: nền bãi săn](../viec-sau-duyet.md#g2-phần-còn-lại) | Phiên chính, vì ô sau cắt từ ô trước | `30-map-san-1/` |
| 3 | D, A2, L, M, E theo [nhóm 3 của bản 354](354-sua-quyen-ve-cung-quat.md#thứ-tự) | Như bản 354 | Như bản 354 |

Xong nhóm 1 thì giao Claude kiểm. Nhóm 2 và 3 còn sức mới làm, làm được phần nào giao phần đó.

Tọa độ theo khung GIF, ngang 640 × 360, dọc 270 × 584. Số khung đếm từ 0. Chép từ `30-tuyet-ky-12/` rồi sửa bản chép của `dong.py`. Giữ nguyên các dáng người, bố cục khung đỉnh, nín 1.250–1.400 ms, chạm 1.600 ms, đứng hình 90 ms, tổng 2.600 ms.

## 1. Quạt, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

| Câu | Còn sai | Sửa |
|---|---|---|
| 3, 10 | Ngang khung 20–26, dọc 19–23: dây là vài vạch rời trôi trên mặt nước, đổi hướng nghiêng qua từng khung. Nguyên nhân: dây bắt đầu ở 720 ms khi trăng chưa lên, nên gốc dây nằm dưới nước | Trăng lên xong ở 880 ms rồi mới buông dây. Sợi đầu 880 ms, mỗi sợi cách nhau 40 ms, dài đủ trong 100 ms. Gốc dây luôn dính mép dưới của trăng, góc nghiêng không đổi. Trăng vẫn đi tối đa 45 px mỗi khung, cần thì cho nhô sớm hơn |
| 10, 11 | Ngang khung 32–54, dọc 32–53: sóng là năm cung mảnh đều nhau như biểu tượng wifi, sau khi chạm thì phình lên giữa trời, cao hơn mặt nước | Bỏ `d.arc`. Dùng một ngọn sóng vẽ bằng ImageGen, xem [prompt](#ngọn-sóng). Sóng chạy sát mặt nước từ chân người tới boss, cao dần từ 14 tới 40 px. Chạm boss thì vỡ thành bọt văng ngang và thấp, không che mặt boss và vòng đỏ, rồi lặn xuống hồ. Không phần nào nằm trên trời |
| 8 | Ngang khung 14 và 57–60, dọc 14–18 và 55–60: hồ hiện ra và rút đi thành một cột nước dọc, hai bên nhòe | Hồ lan và rút theo hình bầu dục dẹt quanh chân người, cao bằng khoảng 0,4 bề ngang. Mép rộng tối đa 6 px, gợn không đều, có viền bọt sáng |
| 8 | Ngang khung 18–23 và 52–56: dưới đường nước còn ló một mẩu trăng trắng, tách khỏi thân trăng, quanh (235, 215) | Cắt trăng đúng theo mép trên của mặt nước tại từng cột, kể cả chỗ hồ có khe hở |
| 3 | Khung 13–16: trăng hiện mờ khi hồ chưa lan tới | Trăng chỉ nhô ở chỗ đã có nước, đậm hoàn toàn ngay từ khung đầu |
| 3 | Cánh hoa đứng yên từ lúc hiện tới 1.900 ms. Màn dọc còn xếp thành một hàng ngang ở y ≈ 188 | Rải lại cho màn dọc, độ cao lệch nhau rõ. Trôi nhẹ khoảng 1 px mỗi khung, chỉ dừng lúc nín và lúc đứng hình |

### Ngọn sóng

Lưu `song.png`. Ảnh 1 là [`ho.png`](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quat/ho.png):

```text
Image 1 = the water to match exactly: same deep teal, turquoise light, pale foam, line style and brightness.
Draw ONE low, long wave crest rushing to the RIGHT across a calm lake, seen from the same three-quarter side view. The front on the right is the highest point and curls slightly forward with a bright foam lip; the body falls away in a long smooth slope to the left and ends in thin foam streaks.
Width about 4 times the height. The bottom edge is irregular and thins out so it can sit on top of image 1 without a visible seam.
Painted water with clear shapes. No concentric rings, arcs, thin parallel lines, glow halo, magic circle, moon, person, sky, ground or text.
Isolated, fully transparent background, wide margin.
```

## 2. Cung, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

| Câu | Còn sai | Sửa |
|---|---|---|
| 3 | Ngang: người kéo căng hẳn ở khung 21 (840 ms), còn dây lớn tới khung 26 (1.040 ms) mới hiện, đã căng sẵn. Hai cây cung không cùng nhịp | Cánh cung mọc xong ở 800 ms và dây thẳng hiện ngay lúc đó. Dây lùi từ 840 tới 1.250 ms, chậm dần. Đổi sang dáng kéo căng ở 1.040 ms, khi dây lớn lùi được nửa đường. Không cần vẽ thêm dáng |
| 3 | Ngang khung 23–29, dọc 22–28: tên lớn hiện bằng mờ dần, nhìn xuyên qua thấy nền | Tên cháy ra từ đuôi tới mũi, 850–1.200 ms, theo mép lửa rộng tối đa 8 px. Phần đã hiện phải đậm hoàn toàn |
| 8, 10 | Ngang khung 38–61, dọc 37–60: rãnh gió là một thanh thẳng nhiều sọc, hai đầu cụt, nhìn như cây gậy gỗ nằm ngang chân boss, còn tới khung cuối | Dùng [`ranh.png`](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-3/thuong/ranh.png) của Thương, đổi sang nâu cháy có than cam. Ép dẹt theo mặt đất, hai đầu nhọn dần, nằm dưới bóng và vòng đỏ. Tắt than từ 1.900 ms, mất hẳn trước 2.560 ms |
| 10 | Ngang khung 46–60: mảnh tan là những lá dẹt nâu giống hệt nhau, không ra lông lửa | Vẽ hai sợi lông theo [prompt](#lông-lửa). Ba cỡ 10, 16 và 24 px, xoay lệch nhau, rơi chậm và đung đưa. Gốc sợi sáng, ngọn tắt dần |

Màn dọc không thấy dây lớn vì hai đầu cánh nằm ngoài màn, đúng bố cục bản 9. Không cần sửa.

### Lông lửa

Lưu `long-1.png` và `long-2.png`. Ảnh 1 là [`cung.png`](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/cung/cung.png):

```text
Image 1 = the material to match: burning orange-gold phoenix feathers with dark amber veins and bright edges.
Draw TWO separate single feathers side by side with a wide gap: the left one slightly curved, the right one more curled. Each has a visible central quill, soft split barbs along both sides, a bright yellow root and a dark ember tip with two or three tiny sparks.
They must read as light falling feathers at 16 pixels tall, not leaves, blades or flames.
Isolated, fully transparent background, wide margin. No bow, bird, person, glow halo, ground or text.
```

## 3. Quyền, Đao và Bách Mạch, chỉ script, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

| Chiêu | Còn sai | Sửa |
|---|---|---|
| Quyền ngang, câu 3 | Khung 44–46: ngực và đầu cao gần nửa màn biến mất trong một khung mà chỉ còn vài đám bụi nhỏ, nhìn như bị tắt đi | Lấy cụm bụi của màn dọc phủ sau lưng người, che ít nhất 60% vùng ngực và đầu vừa đứng, quanh (70–290, 20–290). Tan dần tới 2.500 ms |
| Quyền dọc, câu 6 | Mọi khung: một đốm cam rời ở mép trái dưới đuôi tóc, quanh (7, 369) | Bỏ đốm khỏi lớp viền sáng của người |
| Đao dọc, câu 7 | Khung 22–37: một giọt máu rời nằm giữa vòng đỏ dưới boss, quanh (221, 382) | Bỏ giọt đó. Máu nhỏ ở mép trăng là hình đã duyệt hướng, giữ nguyên |
| Bách Mạch dọc, câu 8 | Khung 16–18 và 44–47: đài sen hiện và tan với hai bên thẳng đứng như bị cắt | Mở và khép theo hình cánh sen hoặc bầu dục, không theo cột dọc |
| Bách Mạch dọc, câu 7 | Khung 35: thân kim phải đè qua mắt người cầm trượng | Dời kim ra phía vai, không chạm mặt |

## 4. Màu cổng Bút, chỉ script, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Claude đã thử trong bộ nhớ, không lưu hình: chỉ nén vùng sáng là cổng khớp với núi, vẫn đếm đủ tám cổng ngang trên cả hai nền. Chép `30-muc-2/but/`, chỉ đổi `cong-dong.png`. Với mỗi điểm ảnh, `l` là trung bình ba kênh màu:

```python
new = np.where(l < 60, l * 0.7, 42 + (l - 60) * 0.38)
rgb = np.clip(rgb / np.maximum(l, 1) * new, 0, 255)   # alpha unchanged
```

Nộp lại tám ảnh và `so.jpg` gồm bản 9, mực 2 và mực 3. Đạt thì chủ dự án mới chọn nét cho Bút. Chưa dựng chuyển động Bút.

## 5. Chuyển động Thương mực, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Chép từ `30-tuyet-ky-11/thuong/`. Rồng, người, rãnh đất, nhịp và mốc 1.400 ms giữ nguyên. Hai lớp mực lấy nguyên từ `30-muc-1/thuong/`: `muc-a-goc.png` và `muc-b-lan-2.png`, vị trí theo `ghep.py` ở đó. Không vẽ thêm.

| Mốc | Làm gì |
|---|---|
| 1.400–1.690 ms | Bỏ hẳn lệnh `streaks` ở cả hai màn. Không còn tia thẳng nào |
| 1.400–1.540 ms | Nét cọ khô quét dọc thân rồng từ đuôi tới đầu, luôn nằm **sau** rồng. Vệt mực văng ra từ mũi thương về phía trước, xa nhất lúc đứng hình |
| 1.540–1.900 ms | Vệt mực rơi xuống theo đường cong rồi nhỏ dần. Nét cọ khô đứt thành sợi từ đuôi trở đi |
| 1.840–2.190 ms | Rồng đang tan bằng mờ dần cả khối. Đổi thành tan từ đuôi tới đầu, mép tan là sợi cọ khô lấy từ lớp mực |

- [ ] Khung đỉnh khớp ảnh mực đã chọn, ngang và dọc. Mực không cắt ngang mặt rồng, mặt boss và vòng đỏ.
- [ ] GIF hai màn, bản chậm ¼, `khung.csv`, và `sua.jpg` với bản 11 ở trên, bản 13 ở dưới.

## Tiêu chí

- [ ] Quạt và Cung: GIF ngang tốc độ thật, ngang chậm ¼, dọc tốc độ thật, năm nhịp hai hướng, `khung.csv`, prompt đã dùng, và `sua.jpg` với bản 12 ở trên, bản 13 ở dưới.
- [ ] Quạt: ở mọi khung có dây, cả hai đầu dây đang buông đều đúng chỗ: đầu trên dính trăng, đầu dưới chỉ đi thẳng xuống. Đủ bảy dây ở 1.250 ms trên màn ngang.
- [ ] Quạt: che màu, chỉ nhìn hình sóng vẫn đọc ra nước đang chạy, không phải vòng tròn hay cung tròn.
- [ ] Quyền, Đao, Bách Mạch: GIF hai màn và `sua.jpg` gồm các khung nêu trên, bản 12 ở trên, bản 13 ở dưới.
- [ ] Cung: xếp khung 800, 920, 1.040, 1.160 và 1.250 ms cạnh nhau, thấy dây lớn lùi dần và tay người đổi giữa chừng.
- [ ] Không vật nào hiện hay mất bằng mờ cả khối, trừ bụi, bọt và tàn lửa.
- [ ] Mặt người, mặt boss, vòng đỏ và thanh chiêu không bị che. Các phần đã đạt không đổi.
- [ ] Xem từng cặp khung liền nhau và ghi lỗi còn thấy vào bản giao.

## Chủ dự án đã quyết

Ngày 30/12/2026, chủ dự án trả lời "thở mới, duyệt map, Thương mực, Đao bỏ máu". Đã ghi vào [`duyet.md`](../../duyet.md). Chưa phải lệnh "merge V4".

| Câu | Chọn | Làm gì tiếp |
|---|---|---|
| Nhịp thở nam B7 | [Bản mới](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhip-1/tho-180-0-1.gif) | Áp cho dáng đứng của sáu hệ ở [A2](../viec-sau-duyet.md#a2-sáu-hệ-còn-lại) |
| Map mẫu Cầu đá | [Duyệt](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-7/toan.jpg) | Mở [phần còn lại của bãi săn](../viec-sau-duyet.md#g2-phần-còn-lại) |
| Thương | [Nét mực](../../../assets/imagegen/hieu-ung/ban-thu/30-muc-1/thuong/so.jpg) | [Đưa mực vào chuyển động](#5-chuyển-động-thương-mực-110) |
| Đao | [Bỏ máu](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/dao/dao-ngang.gif) | Bản 12 là bản chính, chỉ còn sửa một giọt ở màn dọc |

Claude đã sửa tọa độ Giếng đóng băng (3540, 2152) và Hang nhỏ (6005, 850) trong [game #388](https://github.com/giathanh/van-hon-van-dao/issues/388) ngày 30/12/2026, khớp với `30-map-mau-7/bo-cuc.json`, và thêm vùng chặn lan can cùng hai lối ra của Cầu đá. Vẽ [G2](../viec-sau-duyet.md#g2-phần-còn-lại) thì giữ nguyên cầu và đường ở hai đầu cầu, vì game chặn theo số đo đó.

## Claude đã kiểm gì

- Năm tuyệt kỹ: tách khung mười GIF tốc độ thật, xem bảng khung có mốc thời gian. Hai subagent xem đủ các bảng. Phiên chính mở lại các đoạn chính, phóng to bụi Đao, các lần đổi dáng của Cung và Quạt, khung 44–46 của Quyền, trăng, hồ và sóng của Quạt.
- Cổng Bút: ảnh so, tám ảnh, phóng to cổng cạnh núi, và thử công thức màu ở trên.
- Chấp nhận, không sửa: Cung lớn mọc giữa màn chứ không từ tay người, và mũi tên lớn ló sau boss trước khi bắn. Đầu cánh sen Bách Mạch ló trên tóc hai người ở màn ngang. Cả ba theo bố cục đỉnh đã duyệt hướng.
- **Chưa kiểm:** GIF chạy liên tục ở tốc độ thật và chậm ¼, vì chỉ xem được từng khung. Hướng trái khi chuyển động, chạy trong game, câu 9 thay đồ, clip `di.mp4` của làng.

## Không được ghi đè

`30-tuyet-ky-12/`, `30-muc-2/`, `30-map-mau-7/` và [danh sách bản 354](354-sua-quyen-ve-cung-quat.md#không-được-ghi-đè). Chưa có lệnh "merge V4": không thay bộ đang dùng, không ship hình, không ghi duyệt. Các việc chờ khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
