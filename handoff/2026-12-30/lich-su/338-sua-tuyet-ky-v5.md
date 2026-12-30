# Sửa tuyệt kỹ V5 và ba mẫu, rồi vẽ tiếp · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Xong.** [Giao kiểm nhóm đầu](339-kiem-v5-ba-mau.md).

Claude đã kiểm [bản giao trước](337-kiem-vfx-v4.md). Ảnh ngang gần xong, chỉ còn năm chỗ. Bản dọc còn sai bố cục ở năm chiêu. Đao, Nữ và Tuyết Lang mỗi mẫu còn vài hình phải vẽ lại, phần còn lại giữ nguyên.

## Thứ tự

| Thứ tự | Việc | Ai làm | Nơi lưu |
|---:|---|---|---|
| 1 | [Sửa tuyệt kỹ](#tuyệt-kỹ-110), chỉ sửa script | Phiên chính | `assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-5/` |
| 1 | [Đao: vẽ lại một dáng](#đao-58-62-99) | `ve_hinh` | `b7-dao-2/` |
| 1 | [Nữ: vẽ lại ba dáng chạy](#nữ-người-chơi-55) | `ve_hinh` | `b7-nu-2/` |
| 1 | [Tuyết Lang: vẽ lại ba dáng](#tuyết-lang-36) | `ve_hinh` | `tuyet-lang-2/` |
| 2 | [G1: mảng map thử quanh Cầu đá](../viec-sau-duyet.md#g1-mảng-thử-30723072-làm-trước) | Phiên chính | `30-map-mau-1/` |
| 3 | [B: năm hình chibi sai và 12 NPC](../viec-sau-duyet.md#việc-b-năm-hình-chibi-sai-và-12-npc-106) | `ve_hinh` | `chibi-30-4/` |
| 3 | [C: icon](../viec-sau-duyet.md#việc-c-icon-57) | `ve_hinh` | `30-icon-2/` |
| 4 | [D: làng Sương Khẩu](../viec-sau-duyet.md#việc-d-vẽ-nét-phần-ngoài-của-bốn-làng-56) | Phiên chính | `30-lang-net-1/suong-khau/` |

Xong phần nào giao phần đó, không đợi đủ. Chép thư mục cũ sang thư mục mới rồi sửa.

## Tuyệt kỹ [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

**Đã đạt, giữ nguyên:** [GIF Kiếm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-4/kiem.gif) (hiệu ứng tới sát bốn mép, thấy rõ cú rơi, boss giật), ảnh ngang của Kiếm, Thương, Bút, và ảnh dọc của Bút.

Tọa độ theo hướng phải, ảnh 1280×720 hoặc 390×844. Hướng trái lật gương. Tên hàm nằm trong [`rong.py`](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-4/rong.py) và [`bang.py`](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-4/bang.py).

### Ảnh ngang

| Chiêu | Còn sai | Sửa |
|---|---|---|
| Đao | Vết chém giữa trăng vẫn là vạch thẳng đều nét ở x 893 | `slash()` đang vẽ hai nét thẳng dày 13 và 6 px. Đổi thành vết chém cong nhẹ, phình 30–40 px ở giữa, nhọn hai đầu, mép không đều. Dùng cho cả bản dọc |
| Trượng | Mảng đất nâu quanh rễ còn mép cứng, như dán lên | Bỏ phần đất nâu, chỉ giữ rễ ngọc. Sửa cả `truong/truoc.png` và `truong/re.png` |
| Quyền | Dưới bả vai trái có mép răng cưa (y 342–370), đỉnh cẳng tay trái bị cắt phẳng (y 404) | Lỗi nằm sẵn trong `vai-trai.png` và `cang-tay-trai.png`. Cắt lại hai mảnh từ `than-tuong-goc.png`; thiếu đá thì vẽ thêm hai mảnh này, không vẽ lại thần tướng |
| Cung | Tên lớn thấp hơn tên trong tay khoảng 21 px | Trục tên không nằm giữa ảnh `ten.png`. Căn theo trục tên, không theo tâm ảnh: ở cỡ 203 px, tâm ảnh khoảng y 374 |
| Quạt | Bóng trăng dưới nước là vệt ngoằn ngoèo, không ra lưỡi liềm | Bỏ `bong-trang.png`. Lật dọc phần trăng của `trang.png` (không lấy dải lụa), ép cao còn 40%, gợn tối đa 3 px, độ đậm 65%. Bảy dây chạm đúng bóng này |

### Ảnh dọc

Đây là **lần sửa thứ ba, cũng là lần cuối**. Không đẹp hơn thì giao kèm lý do, chủ dự án sẽ quyết có giữ bản dọc hay không.

| Chiêu | Còn sai | Sửa |
|---|---|---|
| Kiếm | 12 kiếm nhỏ vây kiếm lớn, boss đứng lệch ngoài. Kiếm nhỏ cuối đè mũi kiếm người và vòng đỏ | Đưa boss về khoảng x 225. Mũi 12 kiếm nằm trên hình bầu dục quanh **chân boss**, để hở cung phía trước, chỗ người đứng. Kiếm sau nhỏ, kiếm hai bên lớn. Kiếm lớn cắm sát trái boss |
| Quyền | Vai đá che cằm thần tướng, ngực gần như mất, trông như cổ thú. Nắm đấm nằm khuất sau boss | Hạ vai để thấy trọn mặt và cằm. Lộ mảng ngực rộng ít nhất 120 px. Nắm đấm lên lớp **trước** boss, chạm mép trái ngực, thấy đủ bốn đốt ngón, không che mặt boss |
| Cung | Tên lớn gần như mất, chỉ ló mũi 30 px | Tên to lên khoảng 130 px, căn trục như bản ngang. Dời boss sang trái khoảng 20 px để mũi tên xuyên ra bên phải. Cánh cung bị mép trái cắt là chấp nhận được |
| Quạt | Bóng trăng bị người và boss che | Kéo mặt hồ xuống sát thanh chiêu. Đặt bóng trăng mới ở khoảng y 660, dưới chân hai người, thấy trọn lưỡi liềm |
| Thương | Đầu rồng chúc xuống, nằm khuất sau boss và cán thương | Bỏ yêu cầu miệng ôm mũi thương ở bản dọc vì không đủ chỗ. Rồng lao chéo 35–45° từ trên trái, **trọn đầu ở lớp trước**, phía trên đầu người, miệng há sát vai trái boss. Mũi thương đánh cùng lúc vào ngực. Không che mặt người và mặt boss |
| Trượng | Hai kim ngoài cùng chạm cánh sen | Đẩy ra khỏi cánh. Sen giữ cỡ hiện tại |
| Đao | Chỉ còn vết chém | Theo bản ngang |

### Đạt khi

- [ ] Hết các lỗi ở hai bảng, ở 1280×720, 844×390 và 390×844, hai hướng. Mặt người, mặt boss, vòng đỏ, thanh chiêu không bị che.
- [ ] Phần đã đạt không đổi. Độ phủ ngang không thấp hơn [số đo V4](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-4/do-phu-v4.txt) quá 3 điểm.
- [ ] Giao `tam-dinh.jpg`, `tam-dinh-doc.jpg`, `so-v4-v5.jpg`, thư mục `co/`, và `kiem-nhe.gif` dưới 10 MB để chủ dự án mở nhanh. GIF hiện tại nặng 31 MB.

Chưa làm chuyển động bảy chiêu kia trước khi chủ dự án chọn hướng.

## Đao [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62), [#99](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/99)

[Bảng dáng](../../../assets/imagegen/sheets/characters/ban-thu/b7-dao-1/bang.png). **Đạt:** cùng một người, tay ôm cán, đao dài như nhau, chạy giữ thế, vác vai, vận công, bóng đen khác đòn Kiếm.

| Dáng | Còn sai | Sửa |
|---|---|---|
| `bo-1` | Hai cánh tay che kín mặt. Ở cỡ 90 px nhìn như mất đầu, đúng lúc lấy đà mạnh nhất | Vẽ lại thân dáng này theo prompt dưới. Đầu B7 đặt trước hai cánh tay |
| `bo-3` | Giày trước trượt khoảng 15 px so với `bo-2` | Script: dời cả khung cho mũi giày trùng `bo-2`, sửa `khung.csv` |

Ảnh 1 `b7-nhan-vat-4/chuan.png`, ảnh 2 `b7-dao-1/khung/bo-1-than.png`, ảnh 3 `mau/khung-xuong/don-dao.png`:

```text
Image 1 = the character and finish to keep. Image 2 = the current pose to correct. Image 3 = motion reference only, not its proportions.
Redraw the neck-down body of this one pose, same scale and same feet as image 2: the strongest two-handed overhead wind-up. Upper arms open to the sides of the head, elbows pointing outward and up, both fists together ABOVE and BEHIND the crown. The whole area where the face goes stays completely empty, no sleeve, forearm or hand in front of it. Back arched, weight on the back leg, front heel lifted. Wide sleeves fall back toward the shoulders.
Facing SCREEN RIGHT. No head, hair, weapon, shadow or text. Transparent background, wide margin.
```

- [ ] Ở 90 px, `bo-1` thấy rõ mặt và hai mắt, đao vẫn quá đầu.
- [ ] GIF liền động tác hai hướng, 1× và ¼×. Chân trụ đứng yên từ `bo-1` đến `bo-3`.

Trong lúc chờ kiểm, được vẽ trước **hình rời Trượng và Bút** theo [prompt ở A2](../viec-sau-duyet.md#a2-sáu-hệ-còn-lại), vì hai món này không phụ thuộc dáng Đao. Thân của sáu hệ vẫn chờ Đao đạt.

## Nữ người chơi [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55)

[Đứng cạnh nam](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-1/xem/so-nam.png) · [Sáu dáng chạy](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-1/xem/chay-180.png). **Đạt:** hình đứng, gương mặt, hoa, nơ, cỡ đầu, cùng nét với nam. Giữ `chay-0` đến `chay-2`.

| Chỗ | Còn sai | Sửa |
|---|---|---|
| `chay-3` đến `chay-5` | Tay phải chỉ vung ra trước ở đúng một khung (3) rồi về sau ngay, nên tay giật. Khung 4 gần trùng khung 1 | Theo cách của nam B7: **tay phải ở gần giữ nguyên cạnh hông** cả sáu khung để sau này cầm vũ khí. Chỉ tay trái vung: ra trước ở 0–2, ra sau lưng ở 3–5 |
| Giày | Ở 90 px giày và tất lẫn vào màu da, nhìn như chân trần | Script: giày trắng lạnh hơn, viền chàm rõ, tất ngả hồng đào. Vẫn là giày trắng |
| GIF chạy | Nhân vật chạy trên mái nhà | Đặt trên mặt đất, cho người **di chuyển ngang** đúng tốc độ bước, để thấy chân có trượt không |

Ảnh 1 `b7-nu-1/chuan.png`, ảnh 2 `b7-nu-1/xem/chay-180.png`, ảnh 3 ghép ba tệp `b7-nhan-vat-4/khung/chay-3-body.png`, `chay-4-body.png`, `chay-5-body.png`:

```text
Image 1 = the woman's costume and finish to keep. Image 2 top row = her approved first half of the run, same scale. Image 3 = the exact limb positions to follow, NOT this man's clothes.
Draw exactly three neck-down bodies in one row, wide gaps, facing SCREEN RIGHT: the second half of the run, matching the three poses of image 3 left to right: contact, down, flight.
In all three the NEAR right arm hangs low beside the hip with a loosely closed fist, same place as in the top row of image 2. The FAR left arm swings BEHIND the back: only its bent elbow, sleeve and fist show behind the waist on screen left. No arm crosses in front of the chest.
The leading leg is the FAR left leg, slightly shaded; the NEAR right leg pushes off behind. The front skirt panel opens so both knees read.
No head, hair, weapon, shadow or text. Transparent background, wide margin.
```

- [ ] Xem sáu khung liền nhau: tay phải gần như đứng yên cạnh hông, tay trái đổi trước sau một lần mỗi vòng.
- [ ] GIF di chuyển ngang, hai hướng, 1× và ¼×: chân trụ bám đất.

## Tuyết Lang [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36)

[Phóng to bảy dáng](../../../assets/imagegen/quai/ban-thu/tuyet-lang-1/soi-khung.jpg). **Đạt:** lấy đà, vồ, gục, chạy duỗi, ba cấp to nhỏ, sừng tinh thể của con tinh anh.

| Dáng | Còn sai | Sửa |
|---|---|---|
| `03-chay-thu` | Hai chân sau vẫn duỗi, gần giống `02`, nên chạy không ra nhịp | Đã sửa hai lượt bằng sheet nhiều dáng. Lần này vẽ **riêng một hình** theo prompt dưới |
| `01-dung`, `06-trung-don` | Còn mảng trắng đục giữa đuôi và lưng, giữa các chân, quanh mõm. Rõ nhất trên nền tối | Nền trắng dính sẵn trong sheet nên tăng ngưỡng tách nền không hết. Vẽ lại từng hình riêng, giữ nguyên dáng, nền trong thật |

Ảnh 1 `tuyet-lang-1/khung/02-chay-duoi.png`:

```text
Image 1 = the exact wolf to keep: head, colors, ice crystals, tail, line and scale. Change ONLY the pose.
One single sprite: the gathered phase of a gallop, facing SCREEN RIGHT. The body is SHORT and rounded like a ball, back arched high, hips tucked under. Both hind legs swing far FORWARD under the belly, hind paws ahead of the hips and close to the front paws. Both front legs fold back under the chest. All four paws meet under the middle of the belly and are off the ground. Nothing extends behind the hips except the tail.
Filled black, it must look clearly shorter and taller than image 1. Four legs, one tail. Real transparent background, crisp edge. No white fringe, haze, glow, ground, shadow or text.
```

Hai hình kia dùng `01-dung.png` hoặc `06-trung-don.png` làm ảnh 1, ảnh trên làm ảnh 2: `Repaint image 1 in exactly the same pose and scale. Image 2 = clean edge and finish reference. Every gap between tail, body and legs is fully transparent. No white fringe, haze, glow, ground, shadow or text.`

- [ ] Tô đen `02` và `03` cạnh nhau: khác hẳn. Thân `03` ngắn hơn `02` ít nhất 20%.
- [ ] Bảy dáng trên nền tối và nền đỏ không còn mảng trắng. Tinh thể cùng số lượng và vị trí.
- [ ] GIF chạy có di chuyển, và GIF đứng → lấy đà → vồ → về đứng, 1× và ¼×.

Lần này `03` vẫn chưa đạt thì Claude giao chủ dự án quyết. Chưa vẽ loài khác.

## Claude đã kiểm gì

- Ba agent `kiem-hinh` xem ảnh trong `co/` ở hai hướng, ba cỡ. Phiên chính tự mở lại các chỗ báo lỗi, tách khung GIF Kiếm lượt 1×, xem ba mẫu ở cỡ gốc và 90 px.
- [Studio review](../../../AGENTS.md#studio-game-review-đồ-họa) chưa đạt: tuyệt kỹ câu 7, 10, 12 ở bản dọc; Đao câu 2; Nữ câu 3, 7; Tuyết Lang câu 3, 12.
- Chưa kiểm: chạy trong game, câu 8 và 9, icon khi hồi chiêu, cảm giác GIF ở tốc độ thật vì chỉ xem từng khung, dung sai thân 3% của Đao.
- [Đội hình](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-4/doi-hinh.jpg): nam, nữ và sói hợp nhau. Dược Sư đầu to hơn, thay bằng NPC mới khi xong B.

## Không được ghi đè

`30-tuyet-ky-1/` đến `30-tuyet-ky-4/`, `b7-dao-1/`, `b7-nu-1/`, `tuyet-lang-1/` và [danh sách bản 334](334-ve-tiep.md#không-được-ghi-đè). Chưa có lệnh "merge V4": không thay bộ đang dùng, không đưa hình lên repo. Các việc chờ khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
