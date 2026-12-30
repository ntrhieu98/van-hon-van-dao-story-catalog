# Sửa V4 lần 2, bốn vai chính và nữ mặc định · 31/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 381](381-kiem-sua-v4.md). Phần lớn lỗi cũ đã hết. Còn lại chủ yếu sửa bằng script; chỉ dòng ghi **Vẽ** mới cần ImageGen. Ảnh chứng cứ ở `assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/` trong workspace.

## Kết quả

| Nhóm | Kết quả |
|---|---|
| Tuyết Lang, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111) | **Đạt.** Dáng áp sát cùng tông xanh băng với các dáng kia. Cùng Thỏ, Hồ là đủ ba loài |
| Nền Huyết Nham Hiệp, [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56) | **Đạt.** Hết dải nhòe, cột cờ, trụ đèn và đỉnh trụ đã nét. Nền cả ba làng đạt |
| Trượng, [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) | **Đạt** hình tĩnh, trừ nhịp thở chung ở mục 1 |
| Hiệu ứng trúng đòn, lên cấp, [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) | **Đạt.** Chỉ còn cột rơi đồ |
| Tuyệt kỹ Bút: lấy đà, vòng đỏ, vết nứt, ổ khóa | **Đạt** |
| Hạ Hầu Liệt | **Đạt,** khoảng 3,35 đầu |
| Tần Mặc, Lạc Thanh Y, Tiêu Chiêu Nguyệt | Nét, áo, chất tu tiên đạt. **Chưa đạt tỉ lệ đầu** |
| Thương, Cung, Quạt, Bút, Quyền, Đao thở | **Chưa đạt,** mỗi hệ một hai chỗ |
| Tuyệt kỹ Bút: cổng mọc, cổng tan, xích rơi | **Chưa đạt, đã sửa một lần** |
| Lớp che và đường đi ba làng | **Chưa đạt** |

## Việc cần làm, theo thứ tự

Lưu vào thư mục mới ghi trong từng mục. Mục 1 làm xong phần script chung rồi mới chia `ve_hinh`.

### 1. A2 · [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62)

Lưu ở `b7-<hệ>-3/`, cùng cấp với `b7-<hệ>-2/`. Tọa độ theo `frame-*.png` 660 × 560.

| Hệ | Khung | Lỗi | Sửa |
|---|---|---|---|
| Chung | 0, 15, 16, 1, 2 | Đỉnh đầu nhấp nhô 26–33 px, khoảng 6–7% chiều cao người, nhìn như nhún gối. Mẫu B7 đã duyệt chỉ dời đầu 15 px trên thân lớn hơn | Script: giảm còn tối đa 3%, khung 2 về 0 không nhảy |
| Thương | 12 | Tay trước nắm sát lưỡi, che tua. Mũi chỉ vươn hơn khung 11 khoảng 38 px. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/thuong-don.png) | Script: trượt thương theo trục về trước, để tay sau ở chuôi và tay trước ở giữa cán, mũi tới x≈755. Nới khung sang phải, giữ nguyên gốc tọa độ |
| Thương | 0–2, 4–11, 13–16 | Nắm tay trước nằm trên cán, cán chạy dưới nắm đấm. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/fist.png) | Script: lấy góc cán theo đường nối tâm hai nắm tay, rồi dán lớp ngón lên trên. Khung 13 tay cũng phải rời tua |
| Cung | 0–16 | Dây dày 2 px, về 90 px thì mất. Thân tên khung 10, 11 mờ, không thành một mũi tên | Script: dây khoảng 4 px, thân tên đục và liền |
| Quạt | 3 | Vệt đen trên má dưới mắt, cạnh quạt chạm trán. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/quat-3.png) | Script: xóa vệt sót của thân cũ, xoay quạt lên và ra ngoài mặt |
| Quạt | 0–2, 4–10, 14 | Mép quạt lẹm cằm. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/quat-cam.png) | Script: xoay quạt quanh chốt về trước cho thấy trọn cằm, tay vẫn trước ngực |
| Bút | 4, 7, 11 | Mẩu tua vàng lòi rời dưới cổ bút. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/but-tua.png) | Script: xóa mẩu đó, hoặc để thấy cả tua |
| Quyền | 7–9 | Cả hai tay đều ở sau, tay gần đứng im suốt vòng chạy. Cách dùng lại thân B7 là do bản 380 chỉ, không hợp tay không. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/quyen-chay.png) | **Vẽ** ba thân: tay gần gập khuỷu vung ra trước ngực, tay xa ra sau |
| Quyền | 13 | Tay đấm đã co hẳn về thế thủ. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/quyen-don.png) | **Vẽ** thân 13: tay đấm còn duỗi nửa tầm của khung 12 |
| Đao thở | 0, 1 so với 2 | Đao ngắn đi khoảng 10%, nhảy từ trước tóc ra sau tóc, tay nắm đổi chỗ. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/dao-tho.png) | Script: khung 0, 1 lấy cỡ đao, điểm nắm và thứ tự lớp theo khung 2 đã duyệt |

Prompt cho bốn thân Quyền. Ảnh 1 là `b7-quyen-2/body-12.png`, khóa thân và áo. Ảnh 2 là dáng tương ứng, `b7-quyen-2/frame-7.png`, `-8`, `-9` hoặc `-13`.

```text
Image 1 = the exact robe, body size, line and shading to keep. Image 2 = the pose to correct.
Draw one headless full body of the same young man, three-quarter view facing SCREEN RIGHT, transparent background. Neck ends cleanly at the collar. No head, hair, weapon, ground, shadow or effect.
RUN 7, 8, 9: keep the legs of image 2. The near arm (viewer side) swings FORWARD: elbow bent about 90 degrees, loose fist in front of the chest. The far arm swings BACK behind the torso, elbow bent. The two arms are clearly opposite.
RECOVER 13: keep the stance of image 2. The punching arm is still HALF extended toward screen right at shoulder height, elbow slightly bent, full sleeve and shoulder guard visible. The other fist stays at the waist.
Same boots, sash, jade and tassel as image 1. Clean dark indigo outline, two or three soft shading steps, warm light from upper left.
```

- [ ] Thương 12 vươn xa nhất, thấy trọn tua và lưỡi. Phóng to thấy cán đi qua lòng cả hai tay.
- [ ] Chạy Quyền: hai tay ngược nhau ở cả sáu khung.
- [ ] GIF thở, chạy, đòn ở tốc độ thật và ¼, hai hướng, trên nền map.

### 2. Tuyệt kỹ Bút · [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Sửa trong bản chép của [`dong.py`](../../../assets/imagegen/hieu-ung/ban-thu/31-tuyet-ky-18/but/dong.py), lưu ở `31-tuyet-ky-19/but/`. Không cần vẽ. Số khung đếm từ 0. Ảnh: [ngang](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/but-ngang.png), [dọc](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/but-doc.png).

| Khung | Lỗi | Sửa |
|---|---|---|
| 13–17 | Mái cổng hiện giữa trời trước khi có núi hoặc đất đỡ, rõ nhất ở bốn cổng trên màn dọc | Núi mọc xong trước. Cổng trên trồi từ sau sống núi, cổng dưới trồi từ khe nứt có bụi ngay chân cổng |
| 37–40 | Núi hạ trước, tám mái cổng treo lại rồi mờ đi | Cổng vỡ thành mảng và rơi, hoặc hạ cùng núi. Cổng mất trước hoặc cùng lúc với núi |
| 38–43 | Đầu trên của xích đứng yên giữa trời rồi mờ tại chỗ, chỉ xích dưới rơi | Cổng mất thì đầu xích rơi có gia tốc xuống ngang chân boss, nằm 2–3 khung rồi mới tan. Đủ tám xích |
| 37–40 | Người quay lại thế lấy đà sau khi đánh, nhìn như sắp ra chiêu nữa | Đi thẳng từ thế đánh về thế thủ |
| Màn dọc | Người che gần hết cổng dưới bên trái, nên chỉ đếm được bảy cổng | Dời hai cổng dưới lên ngang chân boss, sát hai mép |

- [ ] Dừng ở bất kỳ khung nào, cổng và xích đều có chỗ tựa hoặc đang rơi.
- [ ] Đếm đủ tám cổng ở cả hai màn.

### 3. Bốn vai chính và nữ mặc định · [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55)

Tỉ lệ đo từ đỉnh sọ tới cằm, bỏ đuôi tóc, sai số khoảng 0,1: Mặc 4,2, Thanh Y 4,3, Chiêu Nguyệt 4,3, nữ mặc định bản 7 là 4,0, Liệt 3,35, nam B7 3,6. [Luật](../../../AGENTS.md#cách-vẽ-nhân-vật-và-trang-bị) là 3,3–3,7. Đứng cạnh Liệt và B7, ba người trông đầu nhỏ, mặt khó đọc ở 90 px. [Ảnh so](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/ti-le-dau.png).

**Vẽ,** lưu ở `b7-story-5/<người>/` và `b7-nu-8/`. Liệt giữ nguyên `b7-story-3/ha-hau-liet/dau-lon.png`.

| Người | Ảnh gốc | Chỉnh, ngoài cỡ đầu |
|---|---|---|
| Tần Mặc | `b7-story-3/tan-mac/idle.png` | Không |
| Lạc Thanh Y | `b7-story-4/lac-thanh-y/idle.png` | Hai nữ đang chung một gương mặt. Theo hồ sơ: mắt nâu nhạt, nhìn thẳng, nghiêm. Cổ tay phải quấn vải thay vòng bạc |
| Tiêu Chiêu Nguyệt | `b7-story-4/tieu-chieu-nguyet/idle.png` | Theo hồ sơ: mắt to màu nâu, nốt ruồi nhỏ dưới mắt phải đang thiếu, nhỏ nhắn |
| Nữ mặc định | `b7-nu-7/source.png` | Lấy mặt và áo bản 7 vì nữ tính hơn bản 6, giữ giày trắng |

```text
Image 1 = the character to keep EXACTLY: same outfit, hair, ornaments, weapon, pose, colors, line and finish. Image 2 = b7-story-3/ha-hau-liet/dau-lon.png, reference for head-to-body proportion ONLY.
Redraw image 1 with the skull and face about 20 percent larger [13 percent for the default heroine], so the full figure from crown (excluding ponytail or bun) to soles is 3.6 times the crown-to-chin height. Keep shoulders, torso, legs, hands and weapon at their current size. Neck and hair join naturally, no pasted look. Facing SCREEN RIGHT, three-quarter view, both eyes visible, whole boots, hair, ribbons and weapon inside a 5 percent margin.
LAC THANH Y: light brown eyes, slightly narrower and level, straight calm brows, unsmiling closed lips, longer oval face. Right wrist wrapped in plain cloth instead of the silver bracer.
TIEU CHIEU NGUYET: large round warm brown eyes, softer rounder cheeks, small gentle smile, one tiny dark beauty mark under her right eye (the eye nearer the viewer). Petite build.
DEFAULT HEROINE: keep the face of image 1, confident half smile.
Transparent background. No ground, shadow, aura, sparks or text.
```

- [ ] Cả bốn và nữ mặc định trong khoảng 3,3–3,7 đầu.
- [ ] Bảng so như `b7-story-4/so.py`, thêm một hàng chỉ có gương mặt đã che tóc và trang sức, phóng từ cỡ 90 px. Ba nữ phân biệt được.
- [ ] Nữ mặc định đạt tỉ lệ rồi mới làm ba khung thở và sáu khung chạy như `b7-nu-6`. **Chưa** nhân ra tám hệ.

### 4. Ba làng · [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56)

Chỉ script, lưu ở `30-lang-net-4/<làng>/`, dùng lại nguyên `scene/map.webp`. Gốc lỗi: lớp che lấy đa giác vẽ cho tranh cũ, nên vừa ôm cả nền trống vừa thiếu cột đèn. Đường đi cũng theo tranh cũ. Tọa độ trên nền 4992 × 2835.

- **Cắt lại lớp che theo nét của tranh mới,** không lấy nền trống. Thêm cột đèn, trụ đá, lan can trước của cầu, sạp, chậu cây. Mỗi vật có đường chân riêng để biết người đứng trước hay sau.
- **Chỉnh đường đi** cho chân nằm giữa mặt đường.

| Làng | Lớp che sai | Đường đi sai |
|---|---|---|
| Kinh, [ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/kinh-z.png) | Cổng tròn (1059, 957). Cột đèn (1842, 1341), (3738, 1341). Trụ đá (3942, 1557) | Xuyên sạp (912, 1245), (975, 1233). Đạp lan can cầu (3522, 1209), (3960, 318) |
| Nham, [ảnh 1](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/nham-z.png), [ảnh 2](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/nham-o0.jpg) | Bia (3084, 1383), (3516, 1383) che cả nền, người chỉ còn tóc. Trụ đèn (2760, 2031), (2268, 2139) | Lọt vào rào quanh bia (3120, 1419) |
| Sơn, [ảnh 1](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/son-z.png), [ảnh 2](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/son-o0.jpg) | Đình (363, 1377), (342, 1365): thân bị cắt thẳng, giày lòi rời | Chạy trên bệ đình (594, 1461) tới (378, 1401). Dẫm nước (3429, 1485) tới (3651, 1542) |

Mốc 10 của Nham (4362, 183): đầu bị cụt vì sát mép trên bản đồ. Dời mốc xuống khoảng 150 px.

- [ ] Clip đi hết các mốc, không khung nào có người bị cắt cạnh thẳng hoặc đứng trên đèn, lan can, sạp, nước.

### 5. Cột rơi đồ · [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58)

`roi-do-1` và `roi-do-2` còn viền hình viên đạn trên nền tối, vì alpha dưới 18 bị cắt cứng. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-2/mat-va-roi-do.png). Script: trừ 18 rồi kéo giãn alpha thay vì cắt, mờ dần một phần tư trên của cột. Lưu ở `31-trung-don-3/`.

## Claude chưa kiểm

- Chỉ xem khung tách từ GIF và clip, **chưa xem chuyển động chạy liên tục**. Chưa chạy gì trong game: bóng, bám đất, bầy quái, hướng trái, thay đồ.
- Tỉ lệ đầu và biên độ thở đo trên ảnh. Chưa đo độ lệch thân 3% giữa các khung.
- Đường đi làng chỉ soi kỹ mỗi nửa giây.
- Bỏ qua vì ở 90 px không thấy: mép váy xơ ở Trượng 6, Cung 6 và Thương 14, viền sáng quanh nắm tay Trượng.
- [Các việc kiểm tồn](380-sua-tong-v4.md#claude-chưa-kiểm) vẫn giữ.

## Xong thì

Giao Claude kiểm lại, chỉ phần đã sửa, kèm prompt đã dùng. Phần đã đạt, gồm 24 icon, Thương bỏ mực và ba loài quái, chờ gộp **một lần** đưa chủ dự án duyệt. Chưa ghi duyệt, chưa ship. Vẫn chờ như cũ: [rồng, áo và cánh, 29 chiêu](380-sua-tong-v4.md#xong-thì). Nữ tám hệ chờ chủ dự án xem nữ mặc định, các mã nhân vật còn lại chờ chủ dự án xem bốn vai chính.

## Không được ghi đè

Mọi thư mục trong [bản 381](381-kiem-sua-v4.md), `31-kiem-claude/`, `31-kiem-claude-2/`, [danh sách cũ](380-sua-tong-v4.md#không-được-ghi-đè), bộ đã duyệt và bộ đang dùng.
