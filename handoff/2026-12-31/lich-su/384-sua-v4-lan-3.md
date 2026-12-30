# Sửa V4 lần 3 · 31/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 383](383-kiem-v4-lan-2.md), trừ câu về Lạc Thanh Y đang chờ chủ dự án. Việc dưới đây không phụ thuộc câu đó. **Không vẽ hay sửa Thanh Y trong lượt này.** Ảnh chứng cứ ở `assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-3/` trong workspace. Dòng ghi **Vẽ** cần ImageGen, còn lại là script.

## Chờ chủ dự án quyết

Lạc Thanh Y sau ba lần vẽ còn khoảng 3,8 đầu, giới hạn là 3,3–3,7. Claude đo lại: đỉnh sọ y≈190, cằm ≈525, đế giày 1467. [Ảnh đo](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-3/do-dau.png), [ảnh so năm người](../../../assets/imagegen/sheets/characters/ban-thu/b7-story-5/so.png). Claude đề xuất **nhận bản này**: phần vượt bằng đúng sai số đo, đứng cạnh bốn người kia không thấy lệch. Chủ dự án trả lời một câu: “Nhận Thanh Y 3,8 đầu” hoặc “Tách đầu Thanh Y để căn lại”. Bản giao Chủ dự án kế tiếp phải nhắc lại câu này nếu chưa có trả lời.

## Kết quả

| Nhóm | Kết quả |
|---|---|
| Đao thở, [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) | **Đạt.** Đao giữ cỡ, điểm nắm và thứ tự lớp, chân lệch không quá 2 px |
| Trượng, [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) | **Đạt.** Đầu nhấp nhô 10 px, khoảng 2,2% |
| Thương, [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) | **Đạt.** Khung 12 vươn xa nhất, thấy trọn tua và lưỡi |
| Cột rơi đồ, [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) | **Đạt.** Kéo sáng bốn lần vẫn không còn viền viên đạn |
| Tần Mặc, Tiêu Chiêu Nguyệt, [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55) | **Đạt,** cùng khoảng 3,6 đầu. Phóng to thì mặt ba nữ khác nhau rõ. Ở 90 px chỉ phân biệt được nhờ tóc và áo |
| Nữ mặc định, [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55) | Dáng đứng, thở, tỉ lệ khoảng 3,7 đầu **đạt.** Chạy **chưa đạt** |
| Tuyệt kỹ Bút, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110) | Thứ tự núi, cổng, xích, thế về và đủ tám cổng **đạt** ở cả hai màn. Còn bụi chân cổng |
| Cung, Quạt, Bút, Quyền, [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) | **Chưa đạt,** xem mục 1 |
| Ba làng, [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56) | Nền đạt. Đường đi và lớp che **chưa đạt lần thứ hai** |

Chân chạy 4/7, 5/8, 6/9 cùng một ủng đi trước: mẫu B7 đã duyệt cũng vậy, không sửa.

## Việc cần làm, theo thứ tự

### 1. A2 · [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58)

Lưu ở `b7-<hệ>-4/`, chỉ bốn hệ dưới đây. Tọa độ theo `frame-*.png` 660 × 560.

| Hệ | Khung | Lỗi | Sửa |
|---|---|---|---|
| Cung, Quạt, Bút, Quyền | 1, 2 | Bàn chân trượt khi đứng thở vì ba khung là ba thân vẽ riêng. Mép ủng trái lệch khung 0: Cung 26 px, Quạt 18, Bút 18. Quyền lệch ủng phải 21 px, nắm đấm trước tụt khoảng 50 px. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-3/chan-tho.png) | Script: khung 1 và 2 dùng lại thân 0 với `rise` 4 và 1, như cách đang làm 15 và 16. Vẫn đủ năm nhịp chủ dự án đã chọn. Đuôi tóc và dải lụa đung đưa nhẹ để không cứng |
| Cung | 10, 11 | Thân tên là vệt sáng mờ, ở 90 px không thấy tên cho tới khung 12. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-3/cung-ten.png) | Script: vẽ hẳn một mũi tên đục, dày khoảng 6 px, viền tối, có đuôi lông và mũi nhọn, nối từ tay kéo tới quá tay cung. Khung 11 đặt lớp tên trên cằm và tóc. Ánh sáng chỉ là lớp phụ quanh tên |
| Quạt | 0–2, 4–11, 14–16 | Mẩu tua xanh cụt thò dưới đáy quạt. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-3/quat-tua.png) | Script: dán tua lên trên mặt quạt cho thấy cả sợi từ chốt, hoặc bỏ hẳn ở các khung này |
| Quyền | 7–9 | Áo vẽ mới ngắn và hẹp hơn 4–6, mất vạt xanh trước, đai và quần đổi màu, nên nháy áo mỗi nửa vòng. Tay gần duỗi gần thẳng, nhìn như đang đấm. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-3/quyen-chay.png) | **Vẽ:** sửa từng thân đã duyệt, chỉ thay tay, không vẽ lại cả áo |

Tay chạy Quyền là lần sửa **thứ ba**. Lượt này chưa đạt thì giao chủ dự án quyết, không vẽ lần bốn. Mỗi thân gửi riêng một ảnh. Ảnh 1 là `b7-nhan-vat-4/manh/chay-3.png`, `-4` hoặc `-5`.

```text
Edit image 1. Keep every pixel of the robe, front teal panel, skirt length, belt, tassel, trousers, boots, colors, outline and body size unchanged.
Change ONLY the two arms. Near arm (viewer side): upper arm hangs down and slightly forward, elbow bent about 90 degrees at the waist, forearm angled up, relaxed fist in front of the lower chest, no higher than the collarbone and no farther right than the front knee. This is a relaxed running arm swing, NOT a punch, NOT a straight arm. Far arm: swings back, elbow bent, only the fist and cuff visible behind the waist at left.
Fill the robe area uncovered by the moved sleeve with the same fabric and pattern. Exactly two arms. Headless, transparent background, no hair, weapon, ground or shadow.
```

- [ ] Đo mép ủng ở cả năm nhịp thở: lệch không quá 3 px.
- [ ] Quyền 4–9 xếp một hàng: cùng áo, cùng độ dài vạt. Ở 90 px đọc ra chạy, không ra đấm.
- [ ] Cung 10, 11 thu về 90 px vẫn thấy mũi tên trên nền tuyết và nền đá.

### 2. Nữ mặc định chạy · [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55)

Khung 3–5 váy ngắn, lộ gối. Khung 6–8 váy dài, có lớp hồng, kín gối như dáng đứng. Gấu váy nhảy lên xuống mỗi nửa vòng, ở 90 px vẫn thấy. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-3/nu-vay.png). Đổi tay trước sau đã đúng. **Vẽ** lại ba thân 3–5, lưu ở `b7-nu-9/`, giữ nguyên đầu, tóc, `idle.png` và khung 6–8 của `b7-nu-8/`. Mỗi thân một ảnh: ảnh 1 là `b7-nu-8/manh/chay-3.png`, `-4` hoặc `-5` để khóa áo, ảnh 2 là `chay-0`, `-1` hoặc `-2` để lấy dáng.

```text
Image 1 = the exact dress to keep: long layered peach robe, embroidered outer panels, full pink underskirt reaching the top of the boots, wide sleeves, jade bow, white boots, colors, line and body size. Image 2 = the pose to follow: legs and arms.
Draw ONE headless body, collar to soles, running toward SCREEN RIGHT. Arms and legs exactly as image 2: near arm swings back, far fist forward. The skirt is as LONG and full as in image 1; knees and thighs are fully covered by fabric, no bare skin on the legs.
Transparent background, no head, hair, ground, shadow or text.
```

- [ ] Sáu khung xếp một hàng: gấu váy lệch không quá 3% chiều cao người, không khung nào lộ gối.
- [ ] Chưa nhân ra tám hệ.

### 3. Bụi chân cổng, tuyệt kỹ Bút · [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Bụi vẽ bằng 11 hình tròn đục cùng màu, nhìn như chuỗi hạt tím. Rõ nhất ở màn ngang khung 17–19 và 34–35, màn dọc khung 16–19 và 32–34. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-3/but-bui.png). Script: thay đoạn `draw.ellipse` trong bản chép của [`dong.py`](../../../assets/imagegen/hieu-ung/ban-thu/31-tuyet-ky-19/but/dong.py) bằng cụm bụi mềm: cỡ, độ mờ và màu không đều, mép nhòe, tản ra rồi mờ, che kín chỗ chân cổng cắt đất. Lưu ở `31-tuyet-ky-20/but/`. Không đổi thứ khác.

- [ ] Dừng ở từng khung có bụi, không đếm được hình tròn nào.

### 4. Ba làng · [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56)

Lần hai vẫn sai hàng loạt vì đường đi và lớp che được chấm bằng mắt trên ảnh thu nhỏ 998 px, rồi nhân năm. **Đổi cách làm, không vá từng điểm.** Lưu ở `30-lang-net-5/<làng>/`, giữ nguyên `scene/map.webp`.

1. **Vẽ vùng đi được trước.** Mở nền ở cỡ thật 4992 × 2835, theo từng ô khoảng 1200 px. Khoanh đa giác mặt đường, quảng trường, mặt cầu và bậc thang vào `scene/di-duoc.png`. Trừ ra sạp, bàn ghế, bồn cây, rào, bia, cọc tập, bệ đình.
2. **Tìm đường bằng máy.** Nối các mốc bằng đường ngắn nhất trong vùng đi được, đã co vào 25 px mỗi bên, rồi làm mượt. Không gõ tay tọa độ đường đi.
3. **Lớp che đủ vật tiền cảnh.** Mọi vật nằm dưới đường đi trên tranh mà cao chạm người đều phải che: mái nhà, tán cây, tre, đèn, lan can trước. Khoanh ở cỡ thật, đường chân lấy ở chân vật.
4. **Tự kiểm trước khi giao.** Script báo số điểm chân nằm ngoài vùng đi được, phải bằng 0. In bảng ảnh mỗi 4 khung và xem hết.

Các chỗ sai để đối chiếu, số khung theo `kiem/di.mp4` của bản 4:

| Làng | Khung và tọa độ chân |
|---|---|
| Kinh, [ảnh 1](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-3/kinh-1.png), [ảnh 2](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-3/kinh-2.png) | Trên bàn đá 562–584 (4170, 1657). Trong bụi 608–620 (4137, 1166). Trên mái và cây 644–656 (4714, 1113). Vướng rào 672 (4688, 704). Đạp mái sạp 288 (387, 1179). Mái trước không che giày 176, 328 (1316, 1335) |
| Nham, [ảnh 1](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-3/nham-1.png), [ảnh 2](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-3/nham-2.png), [ảnh 3](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-3/nham-3.png) | Bậc đá cắt ngang thân 190–192 (3123, 1417). Xuyên rào 216, 248 (3602, 1580). Trên mái 400–420 (1214, 1584), 624–628 (1025, 1015). Trên núi và lan can 524–552 (224, 1038). Trong rào 452, 652 (1649, 1117). Ngoài đường 808, 836 (4830, 505) |
| Nham, [tên mốc](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-3/nham-vong-gac.png) | “Vọng gác đông” dừng giữa đường ở (4735, 300). Đưa mốc tới trước bậc vọng gác, khoảng (4220, 160). Khung hình phải thấy trọn đầu |
| Sơn, [ảnh 1](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-3/son-1.png), [ảnh 2](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-3/son-2.png) | Trên cỏ, đá 128–140 (1957, 1423), 452 (1174, 2551), 632 (4388, 1198), 664 (4633, 846). Trên tán tre 232, 332 (140, 1262). Sát tường đình 348 (543, 1482). Dưới nước 808–812 (3516, 1546). Cây cam trước không che chân 216, 340 (400, 1517) |

Khung 162–164 của Nham bị bia che gần hết là đúng, vì người đang ở sau bia.

- [ ] Không khung nào có chân ngoài vùng đi được, hoặc người bị cắt ngang.
- [ ] Đến đủ mốc, tên mốc khớp chỗ đứng.

## Claude chưa kiểm

- Chỉ xem khung tách từ GIF và clip, **chưa xem chuyển động chạy liên tục**. Clip làng xem mỗi 4 khung. Chưa chạy gì trong game.
- Sáu hệ vũ khí xem khung hướng phải, chưa soi hướng trái. Chưa đo độ lệch thân 3%.
- Bỏ qua vì ở 90 px không thấy: ống tay sau hơi nhòe ở Bút 12, viền xám mỏng ở Quyền và Thương.
- [Các việc kiểm tồn](380-sua-tong-v4.md#claude-chưa-kiểm) vẫn giữ.

## Xong thì

Giao Claude kiểm lại phần đã sửa, kèm prompt đã dùng. Các phần đã đạt, gồm 24 icon, Thương bỏ mực, ba loài quái và các nhóm ở bảng trên, chờ gộp **một lần** đưa chủ dự án duyệt. Chưa ghi duyệt, chưa ship hình. Vẫn chờ như cũ: [rồng, áo và cánh, 29 chiêu](380-sua-tong-v4.md#xong-thì), nữ tám hệ, các mã nhân vật còn lại.

## Không được ghi đè

Mọi thư mục dẫn trong [bản 383](383-kiem-v4-lan-2.md), `31-kiem-claude-3/`, [danh sách bảo vệ](382-sua-v4-lan-2.md#không-được-ghi-đè), bộ đã duyệt và bộ đang dùng.
