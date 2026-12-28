# Phase 1C · Sửa vai hướng xuống và vẽ tám bàn tay còn lại · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản thử 4](153-codex-kiem-tay-kiem-ban-4.md): **hai bàn tay cầm Kiếm và Đao đạt, giữ nguyên, không vẽ lại**. Còn hai việc: sửa vai phải ở hướng xuống, và vẽ bốn nhóm tay còn lại. Issue: [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74).

Lưu ở `assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/`. Chép script sang đó rồi mới chạy, vì script tự ghi ảnh.

## Việc 1 · Vai phải hướng xuống, phiên chính tự làm

[So với bản 1B đã duyệt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/claude-kiem/vai-so-1b.png): bên trái là 1B, vai tròn, xuôi. Bên phải là bản 4, đầu tay áo nhô cao hơn vai khoảng 4 px rồi cụt góc cạnh lọn tóc. [Cả ba cánh tay phóng to](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/claude-kiem/vai.png), khung 0 và 4. Lỗi có từ `v4-nam-cam-2/`, các lượt kiểm trước của Claude bỏ sót.

| Cánh tay | Hướng | Lỗi | Sửa |
|---|---|---|---|
| Hạ kiếm, Chống, Trước ngực | Xuống | Đầu tay áo nhô nhọn, cụt góc, có vệt nứt chéo dưới đỉnh vai | Đường vai trùng bản 1B, lệch tối đa 1 px, liền một nét tới tay áo |
| Trước ngực | Xuống | Kẽ nền xanh dọc giữa tay áo và ngực, từ vai xuống nắm tay | Vá bằng vải áo, có nếp gấp ở nách |
| Chống, Trước ngực | Phải | Đường nối vòng vai là chấm trắng đứt đoạn, thấy khi phóng to lớp gốc | Xóa chấm trắng, giữ nếp vải mờ |

Sửa trên lớp tay áo và lớp thân trong thư mục mới, đủ 8 khung. Ghép lại Kiếm và Đao với vai mới, giữ nguyên từng điểm ảnh của lớp `sau` và `ngon` bản 4.

## Việc 2 · Bốn nhóm bàn tay, chia cho subagent

Bốn phần độc lập, mỗi `ve_hinh` một nhóm, tối đa ba agent cùng lúc, theo [luật chia việc](../../../AGENTS.md#chia-việc-cho-subagent). Thư mục con: `can/` (Thương, Trượng), `cung/`, `but/`, `quat/`. Phiên chính ghép chung sau cùng.

**Hình mẫu:**

1. [Hình hướng dẫn](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/claude-kiem/huong-dan-nhom.png), dựng bằng [script](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/claude-kiem/huong-dan-nhom.py). Vàng là vùng nắm tay, đỏ là phía ngón cái và ngón trỏ, cam là trục cẳng tay.
2. [Bàn tay Kiếm đã đạt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/claude-kiem/tay-12x.png): mẫu cho nét, màu da, độ sạch và cách cổ tay chui vào tay áo.
3. [Tay Đạo Ảnh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/claude-kiem/tay-dao-anh.png): hình 2 là mẫu cầm cán dài.

**Vị trí khung 0,** trên khung 360. Góc theo kim đồng hồ từ thẳng đứng. Hướng trái lật gương hướng phải.

| Vũ khí | Tâm nắm tay phải · xuống | Góc phải · xuống | Lật phải · xuống | Điểm nắm trên vũ khí | Tỉ lệ |
|---|---|---|---|---|---:|
| Thương | (228, 174) · (118, 176) | 5 · 0 | 0 · 1 | (0,5; 0,47) | 1,05 |
| Trượng | (228, 174) · (118, 176) | 7 · 0 | 0 · 1 | (0,53; 0,47) | 1,08 |
| Cung | (228, 174) · (118, 176) | 14 · −4 | 1 · 0 | (0,3; 0,5) | 1 |
| Bút | (203, 150) · (166, 157) | 28 · −40 | 0 · 1 | (0,5; 0,62) | 0,9 |
| Quạt | (203, 150) · (166, 157) | 14 · 62 | 1 · 0 | (0,8; 0,58) | 0,9 |

Được chỉnh góc tối đa 6 độ và điểm nắm tối đa 0,03 để tay khít cán, ghi số cuối vào `vi-tri.csv`.

**Bàn tay phải thế nào.** Ở cả hai hướng ngón cái và ngón trỏ ở phía trên.

| Nhóm | Hướng phải | Hướng xuống |
|---|---|---|
| Thương, Trượng | Thấy mu bàn tay. Cán chạy sau mu bàn tay, bốn ngón vòng qua phía trước cán rồi khuất. Cán ló ra cả trên và dưới nắm tay | Thấy bốn ngón xếp chồng, vòng qua trước cán; đốt ngón cái khép lên ngón trỏ. Đoạn cán dưới nằm **trước** tay áo |
| Cung | Như trên, nắm đúng đoạn cuốn xanh ở giữa cung. Mũi tên và dây không cắt qua ngón | Như bên trái. Dây nằm phía thân người, không chạm ngón |
| Bút | Nắm lỏng như cầm bút lớn: ngón cái và trỏ kẹp cán ở phía ngòi, ngón giữa đỡ, hai ngón cuối cong nhẹ. Không siết đấm | Thấy mu bàn tay quay ra ngoài, cán đi giữa tay và ngực, ló ra cả hai đầu |
| Quạt | Gốc quạt nằm trong lòng tay. Ngón trỏ duỗi dọc nan phía người xem, ba ngón ôm gốc, ngón cái ở mặt sau, chỉ ló đầu ngón. Tua rủ tự do | Như bên trái, nan xòe lên trên trước ngực, không chạm cằm |

**Cách làm,** giống Kiếm: ghép sẵn thân, tay áo và vũ khí làm ảnh 1, không vẽ tay rỗng. Lấy từ ảnh vẽ đúng bàn tay và cổ tay. Tách lớp theo thứ tự `body>tay>sau>weapon>ngon`. Đường tách đi theo nét viền ngón, không cắt ngang ngón. Khử nền trước khi thu nhỏ. Khớp màu da theo trung vị tay Kiếm.

Lớp `sau` của Kiếm hướng phải có mảnh ngón cái cắt cụt, hiện được chuôi dày che kín. Cán Thương và Bút mảnh hơn nên ở đây phải vẽ trọn phần ngón nằm sau cán.

```text
Image 1 = locked character with the weapon already in place. Image 2 = grip guide: the yellow box is the zone the hand fills, the red edge is the thumb and index side, the orange line is the forearm. Image 3 = approved hand of the same character holding a sword: match its skin color, line weight and wrist.
Repaint ONLY his right hand and wrist so the hand truly holds the weapon in image 1.
[GRIP: copy ONE line below]
The wrist is one continuous shape with the hand and goes straight into the opening of the sleeve: no seam, no step. Pale warm peach skin like the face, not orange. Thin soft dark-brown outline. Thin soft contact shadow where the fingers touch the weapon.
Exactly one right hand with four fingers and one thumb; the left arm stays behind the back. Do not move, resize or redraw the weapon, sleeve, robe, body, face or hair. Same canvas and light. Not an empty fist beside a weapon, no weapon glued behind the hand.
Uniform solid #FF00FF background.

pole, right: vertical pole. We see the back of the hand; four fingers wrap around the front of the pole and disappear behind it; thumb side up; the pole leaves the hand above and below.
pole, down: vertical pole. We see four stacked fingers wrapped around the front of the pole, thumb closing over the index finger at the top; the pole leaves the hand above and below, in front of the sleeve.
bow, right: the hand closes on the blue wrapped grip in the middle of the bow, back of the hand toward us, thumb side up; the arrow and the string do not cross the fingers.
bow, down: four stacked fingers wrapped around the blue wrapped grip, thumb at the top; the string stays on the body side and touches no finger.
brush, right: a large writing brush, bristles up. Relaxed scholar's hold: thumb and index finger pinch the shaft on the bristle side, middle finger supports it, ring and little finger curl loosely. Not a clenched fist.
brush, down: the same relaxed hold in front of the chest, back of the hand toward us, the shaft passes between hand and chest and shows on both sides.
fan, right: an open folding fan held by its base. The base sits in the palm, index finger extended along the rib that faces us, three fingers around the base, thumb behind with only its tip visible; the tassel hangs free.
fan, down: the same hold in front of the chest, ribs spreading up from the hand, back of the hand toward us.
```

## Nhịp thở

Giữ cách dịch của [v4-nam-cam-2](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/cam/vi-tri.csv) cho từng cánh tay. Chuôi Thương và Trượng đứng yên trên đất, tay trượt theo cán như bản đó. Hai lớp bàn tay dịch cùng nhau.

## Tiêu chí hoàn thành

- [ ] Vai phải hướng xuống trùng bản 1B, lệch tối đa 1 px ở cả 8 khung và ba cánh tay. Không còn góc nhọn, kẽ nền hay chấm trắng.
- [ ] Phóng 6 lần, năm món × hai hướng: thấy vũ khí đi vào và đi ra khỏi tay, đủ ngón hoặc ngón khuất đúng chỗ. Không cắt phẳng, răng cưa, kẽ nền, viền hồng.
- [ ] Trục nắm tay lệch cán tối đa 10 độ với Thương, Trượng và Cung.
- [ ] Trung vị màu da lệch tay Kiếm bản 4 tối đa 5 mỗi kênh. Nét tay không đậm hơn nét tay áo.
- [ ] Thương và Trượng dùng chung bàn tay mà vẫn khít cả hai độ dày cán.
- [ ] Bảy món × ba hướng × 8 khung là 168 khung: vũ khí lệch tay tối đa 1 px, đáy không quá y 318, không che mặt, trái là ảnh lật của phải, [đo nét màu](../do-net-mau.py) `ok`.
- [ ] Kèm ảnh phóng to 6 lần cạnh bản 2, một ảnh 8 khung bàn tay cho mỗi nhóm và hướng, ảnh vai cạnh 1B, GIF quay người thường và chậm ¼ của bảy món, `vi-tri.csv`, prompt đã dùng.

## Studio game review bản thử 4, Kiếm và Đao

| Câu | Kết quả |
|---|---|
| 1, 3. Sống động, chuyển động | Tay, vũ khí dịch cùng nhau ở 8 khung. Xem 12 khung rời của GIF quay người: đổi hướng không lệch cỡ, vũ khí luôn ở trong tay. Claude chưa xem được GIF phát liên tục |
| 2. Dáng | **Chưa đạt** ở hướng xuống vì vai nhô nhọn. Hướng phải, trái đạt |
| 4. Trang bị | Đạt: cán xuyên qua nắm tay ở cả hai hướng, cùng kiểu nắm với Đạo Ảnh hình 1 và 4 |
| 5. Thú cưỡi | Không áp dụng |
| 6. Đồng bộ | Đạt phần tay: màu da khớp, nét mảnh, hết viền hồng. Vũ khí nét pixel cũ vẫn để Phase 10 |
| 7. Nổi bật | Đạt: ở cỡ trong game nhận ra ngay Kiếm, Đao, tách khỏi nền sect |

Claude đo lại bằng [script](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/claude-kiem/do.py): 48 khung giữ nguyên phần trên y 145, 16 khung trái là ảnh lật của phải, điểm thấp nhất y 314. Số đo màu da và khe tới chắn lấy theo log của Codex. Chưa chạy trong game.

## Tiếp theo

- Xong thì giao **Claude** kiểm cả bảy món. Đạt thì Claude mời chủ dự án duyệt Phase 1C.
- Khi 1C được duyệt, Claude xin chủ dự án cho sửa [game #319](https://github.com/giathanh/van-hon-van-dao/issues/319), vì issue đó còn ghi thế cầm và thứ tự lớp cũ.
- Chủ dự án chưa trả lời có vẽ lại vũ khí sớm hơn Phase 10 không, nên vẫn dùng vũ khí cũ. Phase 2 vẫn đóng, việc khác giữ theo [bảng trạng thái](../../README.md) và [kế hoạch](../phase-v4.md).

## Không được ghi đè

`v4-nam-cam-3/`, `v4-nam-cam-4/` và [các tệp trong bản 150](150-claude-tay-kiem.md#không-được-ghi-đè). Chưa thay bộ đang dùng hay `ship` hình khi chưa có lệnh "merge V4".
