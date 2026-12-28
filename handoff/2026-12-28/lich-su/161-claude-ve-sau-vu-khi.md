# Phase 1D · Vẽ sáu vũ khí còn lại theo mẫu Kiếm · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [ba tư thế bản 7 và Kiếm V4](160-codex-kiem-ba-tu-the-kiem.md): **đạt cả hai**. Lượt này vẽ Đao, Thương, Trượng, Cung, Bút, Quạt theo nét của Kiếm mới. Issue: [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58), thế cầm ở [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74).

## Chia việc

- Sáu món độc lập nên chia cho subagent `ve_hinh`, **mỗi agent một món, tối đa ba agent cùng lúc**: Đao, Thương, Trượng trước; Cung, Bút, Quạt sau. Tài khoản đang chọn còn dưới 20% thì vẽ lần lượt.
- Mỗi agent chỉ ghi vào `assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/<món>/`: ảnh gốc, `<món>.png` đã tách nền ở cỡ gấp 3 khung 360, và `prompt.txt`. Tên thư mục: `dao`, `thuong`, `truong`, `cung`, `but`, `quat`.
- Phiên chính chép `v4-vu-khi-1/cam/` sang `v4-vu-khi-2/cam/`, tự ghép cả sáu món ở đó rồi kiểm. Chép riêng `cam/`, không chép ảnh kiểm cũ.

## Số đo từng món

Tính trên khung 360, hướng phải, đã nhân tỉ lệ. Cột "cũ" Claude đo từ ảnh gốc của game. Bề dày cán tính cả viền.

| Món | Dài cũ → mới | Ngang cũ → mới | Cán chỗ tay nắm | Giữ để nhận ra | Đổi |
|---|---|---|---|---|---|
| [Đao](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/claude-kiem/cu-dao.png) | 159 → 155–162 | chắn 43 → 26–32, lưỡi khoảng 21 → 15–19 | 10–11 | Lưỡi cong một bên sắc, vân mây, chắn vàng đính ngọc lam, đuôi vàng | Sống đao trơn, bỏ răng cưa |
| [Thương](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/claude-kiem/cu-thuong.png) | 267 → 265–269 | mũi 34 → 20–26 | 8–9 | Mũi thép ánh lam, tua đỏ, cán chàm, đuôi vàng | Mũi thon hơn, tua rủ gọn sát cán |
| [Trượng](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/claude-kiem/cu-truong.png) | 268 → 265–269 | đầu 64 → 46–54 | 9–11 | Ngọc lục tròn giữa vành lá vàng, đuôi lục | Cán trơn, ít hoa văn |
| [Cung](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/claude-kiem/cu-cung.png) | 170 → 166–172 | 40 → 36–42 | 9–10, đoạn thẳng dài ít nhất 24 | Hai cánh uốn hình rồng, vàng và lục, đoạn cuốn lam | **Bỏ mũi tên**, dây thẳng mảnh; cánh thon, bỏ gai nhọn |
| [Bút](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/claude-kiem/cu-but.png) | 136 → 132–138 | ngòi 31 → 20–25 | 9,5–11 | Lông trắng đầu nhọn xanh mực, cán đen vàng, chóp ngọc lam | Ngòi thon như giọt nước |
| [Quạt](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/claude-kiem/cu-quat.png) | 80 → giữ | 47 → giữ | giữ chỗ các nan chụm lại | Nan gỗ nâu, mặt giấy ngà hoa lam, tua trắng | Nét mịn. **Giữ đúng hình dáng ngoài**, vì quạt đang che miếng vải ngực vá ở hướng xuống |

**Cách đặt:** giữ tâm tay, góc, lật, tỉ lệ và thứ tự lớp trong [vi-tri.csv](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/cam/vi-tri.csv). Hình mới khác khổ thì chỉ sửa điểm nắm (`pivotX`, `pivotY`) và cỡ, không dời bàn tay, không sửa lớp tay. Chỗ tay nắm phải rơi đúng đoạn như vũ khí cũ, nên khoảng từ tay tới chắn, tới tua, tới ngòi không đổi.

## Prompt

Ảnh 1 là [nam đang cầm Kiếm mới](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/cam/frames/0-kiem-0.png). Ảnh 2 là hình cũ của món đó trong bảng trên. Ảnh 3 là [Kiếm mới tách nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/kiem/kiem.png). Thay `{WEAPON}` bằng dòng của từng món.

```text
Image 1 = the character this weapon belongs to: match his line weight, line color, soft cel shading and light direction. Image 2 = the old sprite of the same weapon: keep its identity, not its pixel style. Image 3 = the finished sword of the same set: the new weapon must look painted by the same hand, with the same outline, the same gold and the same level of detail.
Draw ONE xianxia weapon, vertical, exact front view, no hand, no character: {WEAPON}
Smooth clean painted lines, outline thin and dark warm grey like the character's outline, not black. Few clear details that still read when the weapon is small. Light from the upper left. The whole weapon is inside the picture with a margin.
No pixel art, no jagged edges, no thick black outline, no glow, no aura, no text.
Uniform solid #FF00FF background.
```

| Món | `{WEAPON}` |
|---|---|
| Đao | a slender curved single-edged saber (dao), tip up, cutting edge on the right, smooth unbroken spine, icy blue steel with a faint cloud pattern, small compact gold guard about twice the blade width with a blue gem, slim dark wrapped hilt, small curved gold pommel. Total length about 10 times the blade width. |
| Thương | a long spear (qiang), tip up, slim leaf-shaped steel head with an icy blue center and two short barbs, small gold collar, one short red tassel hanging close to the shaft on the right, perfectly straight thin plain indigo shaft, gold foot. Total length about 30 times the shaft thickness. |
| Trượng | a long mage staff, head up, one round green jade orb held by a slim open crescent of gold leaves, short gold collar, perfectly straight plain dark shaft with only two thin gold rings, small green jade foot. Total length about 5.5 times the head width and 27 times the shaft thickness. |
| Cung | a recurve bow at rest with its thin straight string, NO arrow, string on the right, limbs on the left, two slim smooth dragon-shaped limbs in gold and jade green, tips curling to the right, straight plain blue wrapped grip in the exact middle. Total height about 4.3 times the width. |
| Bút | a large calligraphy brush used as a weapon, bristles up, teardrop bristle head, white with an ink-blue pointed tip curving slightly left, small dark blue ferrule, straight slim black shaft with a few gold bands, small blue gem at the bottom end. Total length about 6 times the bristle width. |
| Quạt | a half-open folding fan exactly in the outline, opening angle and tilt of image 2, ribs gathering at the lower right, brown wooden ribs, ivory paper with a simple blue flower pattern, thin brown rim, one short white tassel at the pivot. |

Tỉ lệ lấy từ prompt là chính. Script chỉ kéo dãn riêng từng trục tối đa 15%, quá thì vẽ lại, để viền không dày mỏng lệch nhau. Mỗi món vẽ lại tối đa hai lần.

## Sửa nhỏ ở Kiếm

Hướng phải, đủ 8 khung: cạnh trên nắm tay có một chấm nâu đỏ sát vòng vàng trước chắn, quanh điểm (169, 206) ở khung 0. Đó là mép lớp `sau` ló ra vì chắn mới hẹp hơn. Thấy ở [ảnh phóng 6 lần](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/cam/kiem-right-8.png). Khi ghép Kiếm trong `v4-vu-khi-2/cam/`, xóa phần `sau` ló ra ngoài kiếm ở chỗ đó, không sửa tệp lớp tay gốc. Đao, Bút và Cung phải dùng cùng bàn tay này nên soi cùng chỗ.

## Tiêu chí hoàn thành

- [ ] Sáu món đạt bảng số đo. [Đo nét màu](../do-net-mau.py) riêng từng món: `ok`, viền gần `#554f51` hơn `#261820`.
- [ ] Đặt bảy món cạnh nhau: cùng độ dày viền, cùng màu vàng, cùng độ chi tiết với Kiếm. Không răng cưa, không viền hồng.
- [ ] Phóng 6 lần, đủ 8 khung mỗi hướng: tay ôm khít cán, cán đi vào và đi ra khỏi tay, không chấm lạ quanh nắm tay. Khe hở giữa ngón và cán tối đa 1 px.
- [ ] Cung không còn mũi tên, dây không cắt qua ngón. Đầu Trượng và mũi Thương không che mặt. Quạt không che miệng.
- [ ] Quạt hướng xuống: không lộ miếng vải ngực bị kéo sọc ở cả 8 khung. Lộ thì vá lại vải ngực trong bản sao.
- [ ] Đủ 168 khung, trái là ảnh lật của phải, vũ khí không quá y 318. Kiếm chỉ đổi chỗ chấm nâu đỏ.
- [ ] Ở cỡ trong game nhận ra ngay từng món, trên cỏ và đường đá.

**Kèm khi giao lại Claude:** ảnh bảy món tách nền cạnh nhau; ảnh trước và sau của bảy món hai hướng, "trước" là `v4-nam-cam-7`; ảnh tay phóng 6 lần; ảnh cỡ trong game; GIF quay người thường và chậm ¼; `vi-tri.csv`; prompt đã dùng.

## Studio game review ba tư thế và Kiếm

| Câu | Kết quả |
|---|---|
| 1. Sống động | Đạt trên [8 khung cỡ trong game](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/claude-kiem/co-game.png): nhịp thở giữ như bản đã duyệt |
| 2. Dáng | Đạt. Cung phải, Bút phải, Cung xuống đúng [cột 2 của ảnh ghép thử](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/claude-kiem-6/the-chon.png) |
| 3. Chuyển động | Đạt trên khung rời: tay và vũ khí dịch cùng nhau. Đi, đánh thuộc phase sau |
| 4. Trang bị | Đạt. [Cung xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/claude-kiem/tay-cung-xuong.png) đủ bốn ngón, ngón cái khép trước, cổ tay liền tay áo ở cả 8 khung. [Kiếm phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/claude-kiem/tay-kiem-phai.png) nắm khít, còn chấm nâu đỏ ở mục trên |
| 5. Thú cưỡi | Không áp dụng |
| 6. Đồng bộ | Kiếm đạt: [nét và màu liền với người](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/claude-kiem/nguoi.png), chắn và lưỡi gọn. Lưỡi vẫn rộng hơn kiếm của Đạo Ảnh một chút, nằm trong số đo đã giao. Sáu món kia còn nét cũ, là việc lượt này |
| 7. Nổi bật | Đạt trên cỏ và đường đá |

## Đã kiểm và chưa kiểm

- Claude tự đo bằng [script riêng](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-1/claude-kiem/check.py): 56 khung trái là ảnh lật của phải; mọi khung ngoài phần sửa giống bản 6 và bản 7 từng điểm ảnh; đáy thấp nhất y 317 ở ngưỡng alpha trên 128. Kiếm `ok`, 0% đen, viền `#544d4e`, lưỡi 12,7 px, chắn 28 px, cán 9,3–10 px.
- Góc nắm Cung xuống ước trên ảnh phóng to: hàng ngón nghiêng khoảng 22 độ, trùng góc thân cung. Đây là ước bằng mắt, không phải số đo chính xác.
- **Chưa xem GIF phát liên tục và chưa chạy trong game.** [Game #319](https://github.com/giathanh/van-hon-van-dao/issues/319) chờ #74 đóng, #74 chờ chủ dự án duyệt Phase 1D.

## Tiếp theo

Claude kiểm bảy món. Đạt thì xin chủ dự án duyệt Phase 1D một lần, rồi mới mở [Phase 2](../phase-v4.md#các-phase). Việc khác giữ theo [bảng trạng thái](../../README.md).

## Không được ghi đè

`v4-nam-cam-7/`, `v4-vu-khi-1/`, `v4-nam-cam-6/`, [các tệp trong bản 156](156-claude-sua-cung-but.md#không-được-ghi-đè) và `src/client/trang-suc/` của repo game. Chưa thay bộ đang dùng hay `ship` hình khi chưa có lệnh "merge V4".
