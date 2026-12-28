# Ba chiêu R mẫu: nổi hơn trên nền, thêm màu nhấn · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Bị chặn.** Chờ Phase 3 và Phase 5 được duyệt.

Chủ dự án đồng ý ngày 29/12/2026: "có, viết prompt 3 chiêu mẫu cho Codex", xếp sau [Phase 3 và 5](../2026-12-28/phase-v4.md). Issue: [#89](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/89).

Vẽ lại **Bách Mạch Quy Nguyên** (Trượng), **Xuyên Vân Thần Tiễn** (Cung) và **Vọng Nguyệt** (Quạt), mỗi chiêu 8 khung. Đây là bản thử: 40 chiêu đang dùng giữ nguyên. Chủ dự án duyệt ba mẫu rồi mới tính tới các chiêu khác.

## Sai ở đâu

Đo khung 3–5 bằng [do-tuong-phan.py](do-tuong-phan.py). "Đậm" là phần trăm khung hình có độ đậm trên 200. Bốn cột nền là phần trăm hình **khác màu rõ** với nền đó.

| Chiêu | Đậm | Tuyết | Cỏ | Cát | Đêm | Nhìn thấy |
|---|---:|---:|---:|---:|---:|---|
| Bách Mạch Quy Nguyên | 3,6 | 18 | 26 | 36 | 33 | Rễ mảnh như tóc, nhạt trên mọi nền |
| Xuyên Vân Thần Tiễn | 4,3 | 80 | **11** | 78 | 75 | Chìm vào cỏ; chỉ dùng một phần ba trên của khung nên không ra dáng tuyệt kỹ |
| Vọng Nguyệt | 11,7 | 81 | **37** | 91 | 88 | Hình đẹp, nhưng mặt nước cùng tông với cỏ và cùng màu với Cung |
| *Mốc đã duyệt: Thập Tam Kiếm Ảnh* | 17,8 | 71 | 88 | 88 | 83 | |
| *Mốc đã duyệt: Huyết Nguyệt Đương Không* | 11,4 | 78 | 80 | 70 | 78 | |

## Màu nhấn

Mỗi chiêu thêm đúng **một** màu nhấn, tối đa khoảng 20% hình. Đây là ngoại lệ mới cho luật hai màu trong [yêu cầu 40 chiêu](../2026-12-27/hieu-ung-chieu.md#phong-cách), chỉ áp dụng cho ba bản thử này.

| Chiêu | Màu hệ | Màu nhấn | Màu nhấn nằm ở |
|---|---|---|---|
| Bách Mạch Quy Nguyên | Ngọc lam | Vàng kim `#F2C14E` | Dòng sáng chạy trong mạch, nhụy hoa |
| Xuyên Vân Thần Tiễn | Lục ngọc | Vàng nắng `#FFD65A` | Lõi mũi tên, vệt sáng dài phía sau |
| Vọng Nguyệt | Lục ngọc nhạt | Hồng sen `#F08CB4` | Đầu ngọn sóng âm hình cánh sen |

## Ảnh đính kèm

| Ảnh | Dùng để | Bách Mạch | Xuyên Vân | Vọng Nguyệt |
|---|---|---|---|---|
| 1 | Ý tưởng và thứ tự khung | [gen.png](../../assets/imagegen/hieu-ung/ban-thu/bach-mach-quy-nguyen-2/gen.png) | [gen.png](../../assets/imagegen/hieu-ung/ban-thu/xuyen-van-than-tien-2/gen.png) | [gen.png](../../assets/imagegen/hieu-ung/ban-thu/vong-nguyet-3/gen.png) |
| 2 | Độ dày, độ đậm của nét | [Thập Tam Kiếm Ảnh, khung 4](../../assets/imagegen/chieu/thap-tam-kiem-anh-4.webp) | như bên | như bên |

## Prompt

Mỗi lượt gửi = **khối chung**, thay `[EFFECT]` và `[MATERIAL]` bằng khối của chiêu.

### Khối chung

```text
Create ONE original sprite sheet of a single xianxia spell effect, hand-painted donghua animation look: 4 columns x 2 rows, 8 equal cells, read left to right, top to bottom, one continuous animation.
Image 1 = the current version: keep its idea and the order of its moments, but repaint it much bolder. Image 2 = an approved effect of the same game: match how thick, solid and saturated its strokes are, not its shape or its blue color.
Effect: [EFFECT]
Material: [MATERIAL]
Solidity: this must read at a glance on snow, green grass, desert sand and night. Every main stroke is thick, opaque paint with three clear tones: a deep rim of its own hue, a saturated body, a thin pale core. The pale core covers no more than 15% of the shape. No hair-thin lines, no pale washes, no translucent veils.
Accent color: use it only where the effect text names it, on about one fifth of the shape at most.
Every cell from 2 to 6 shows a clearly different moment, never the same drawing with moved glints. Cells 7-8: the shape breaks into crisp solid fragments; the last cell keeps only a few of them, not a faded copy.
No white-out, no large glow or bloom, no lens flares, no white four-point stars: glints are added later by script.
Same centre, ground point and scale in all 8 cells. Every cell keeps an empty 10% margin and nothing crosses into another cell. Do not draw guide lines, ovals or frames for empty areas.
Fully transparent background. No characters, hands, faces, text, letters, numbers, ground, frames or UI.
```

### 1 · Bách Mạch Quy Nguyên

`[EFFECT]`

```text
Twelve bold meridian roots spread in a ring, seen from the front, then the life force flows back along them to the centre and blooms. Each root is one thick tapering brush stroke, about 4% of the cell wide at its inner end, with only two or three short side branches, and ends in one acupuncture needle. An empty upright oval in the middle, 28% of the cell wide and 42% high, stays completely clear in every cell so a person standing there is visible.
Cell 1: twelve short root stubs around the oval. Cell 2: the roots grow to half length, curving clockwise. Cell 3: full length, 85% of the cell wide, one jade needle at the end of every root. Cell 4: golden light enters at all twelve needles and fills the outer half of the roots. Cell 5: the gold has run inward and fills the inner half, the needles are pulled halfway in, the roots are at their thickest. Cell 6: twelve large five-petal jade flowers with golden hearts burst open on the ring around the oval, each about 13% of the cell wide. Cell 7: petals and short pieces of root fly outward. Cell 8: seven or eight solid petals and golden beads.
Accent color: warm gold #F2C14E, only for the light running inside the roots, the flower hearts and the beads. Exactly twelve roots and twelve flowers. No dragon, no lightning, no human body, no sun.
```

`[MATERIAL]`

```text
polished translucent jade, saturated teal #1FA9B5 with a deep teal #0B4F63 rim, and dew beads. Clearly teal, never grey, never pastel.
```

### 2 · Xuyên Vân Thần Tiễn

`[EFFECT]`

```text
One great arrow pierces a tall ring of clouds and drags the clouds behind it, leaving a long line of sunlight. The ring is a tall upright oval seen at an angle, 45% of the cell wide and 75% high, centred in the cell, made of thick painted cloud scrolls; the hole inside it is wide and empty so a person standing there is visible. The arrow flies horizontally from left to right at 35% of the cell height, 65% of the cell long, its shaft about 4% of the cell thick, with a large leaf-shaped head and three broad feathers.
Cell 1: separate cloud scrolls curl in from both sides, half of the ring. Cell 2: the ring is closed and turning, the arrow head enters at the left edge. Cell 3: the arrow head touches the ring, the clouds bulge to the right. Cell 4: the head breaks through, the ring splits open at that point, cloud chunks fly right. Cell 5: the arrow is halfway through at its brightest, a straight golden streak runs behind it across the whole width of the drawing, the ring is stretched to the right. Cell 6: the arrow head is at the right margin, the ring is torn into two large spirals trailing it, the golden streak is still whole. Cell 7: the streak breaks into dashes, feathers and cloud scraps drift right. Cell 8: a few solid feathers and golden sparks.
Accent color: sun gold #FFD65A, only for the core of the arrow, its head edge and the streak behind it. Exactly one arrow. No bird, no phoenix, no dragon, no bow.
```

`[MATERIAL]`

```text
jade feathers and carved cloud scrolls. The clouds are pale mint #CFF5DF with a deep blue-green #0E5A4A rim, clearly lighter than grass; the arrow and feathers are emerald #17B378 with the same deep rim. No olive, no yellow-green, no grass green.
```

### 3 · Vọng Nguyệt

`[EFFECT]`

```text
A slender crescent moon rises above a round sheet of still water, and three waves of sound spread over the water like opening lotus petals. The moon is a true thin crescent lying on its back with both tips pointing up, 38% of the cell wide, in the upper 30% of the cell. The water is a wide flat ellipse seen at an angle, 82% of the cell wide and 22% high, its centre at 70% of the cell height. The space between moon and water stays empty so a person standing there is visible.
Cell 1: a thin bright line on the ground. Cell 2: the water opens to half width, the two tips of the moon appear. Cell 3: full water, the whole moon, its broken reflection on the water. Cell 4: the first ring of sound rises in the middle of the water as a low crown of petals. Cell 5: three rings at three distances from the centre, each a crown of separate pointed lotus petals, the outer one tallest at 12% of the cell height. Cell 6: the outer crown reaches the rim and tips outward at the far left and far right, the moon cracks into four plates. Cell 7: petals and moon plates fly outward and up, only two arcs of the water rim remain. Cell 8: a few solid petals and one sliver of moon.
Accent color: lotus pink #F08CB4 with a deep rose #A33A66 rim, only for the upper half of the petals. The moon is never full, never red, never cut in two. The petals never form a closed solid disc. No tree, no palace, no rabbit, no real lotus flower.
```

`[MATERIAL]`

```text
mother-of-pearl and moonlit water. The water is pale aqua jade #A9F0DC with darker teal ripples and a deep teal #0C5C5A rim, clearly lighter and bluer than grass; the moon is ivory jade #F1FBE4 with engraved clouds and a deep teal rim.
```

## Cách làm

1. **Làm Bách Mạch trước**, vì yếu nhất và là cách vẽ mới. Mẫu này đạt số đo rồi mới vẽ hai chiêu còn lại, mỗi chiêu một agent `ve_hinh` hoặc làm lần lượt.
2. Nền trong suốt thật thì **không dùng `cut()`**, vì hàm này coi phần tối là ánh sáng yếu và xóa mất viền đậm. ImageGen không cho nền trong thì xin nền đen `#000000`, rồi tách bằng `tint()` và `cut()` trong [tach-nen.py](../2026-12-27/tach-nen.py). Không dùng nền hồng hay xanh lá: trùng màu cánh sen và ngọc.
3. Cùng một tỉ lệ và một tâm cho cả tám khung. Không co kéo theo hàng hay cột.
4. Script thêm đốm lấp lánh ở cỡ thật sau cùng, rộng ít nhất 9 px, mỗi khung ở chỗ khác.
5. Mỗi prompt vẽ lại tối đa hai lần. Vẫn lỗi thì dừng và ghi rõ, không tăng độ đậm bằng script để qua số đo.

Lưu vào `assets/imagegen/hieu-ung/ban-thu/`: `bach-mach-quy-nguyen-3/`, `xuyen-van-than-tien-3/`, `vong-nguyet-4/`. Mỗi thư mục có `gen.png`, `0.webp` tới `7.webp` cỡ 256×256, `prompt.txt`, `chieu.gif` dài 1 giây và bản chậm ¼.

## Tiêu chí hoàn thành

- [ ] Chạy `uv run handoff/2026-12-29/do-tuong-phan.py THƯ_MỤC/` (có dấu `/` cuối), ghi kết quả cạnh bản cũ:

  | | Bách Mạch | Xuyên Vân | Vọng Nguyệt |
  |---|---:|---:|---:|
  | Đậm (`solid`) | ≥ 9 | ≥ 9 | ≥ 11 |
  | Khác màu nền (`colour`), cả bốn nền | ≥ 65 | ≥ 65 | ≥ 65 |

- [ ] Đúng số lượng: 12 rễ và 12 hoa; một mũi tên ba lông; ba vòng sóng ở khung 4, trăng luôn khuyết. (Khung đếm từ 0, ô prompt đếm từ 1.)
- [ ] Vùng trắng dưới 15% ở mọi khung. Khung 6–7 là mảnh vỡ sắc nét, không phải ảnh nhạt đi.
- [ ] `tren-nen.png`: khung 2, 4, 5 trên tuyết, cỏ, cát và đêm, có nhân vật cao 90 px đứng giữa. Mặt và thân vẫn rõ.
- [ ] `so-sanh.png`: bản cũ ở trên, bản mới ở dưới, đủ tám khung, trên nền cỏ; thêm một hàng **đen trắng**. Che tên vẫn đoán được chiêu.
- [ ] Đặt Xuyên Vân cạnh Vọng Nguyệt: nhìn thoáng qua là thấy hai vũ khí khác nhau.
- [ ] Cánh sen hồng của Vọng Nguyệt không giống vùng đỏ cảnh báo của boss, kể cả khi thu nhỏ.

## Tiếp theo

Codex giao Claude kiểm theo [các câu studio](../../AGENTS.md#studio-game-review-đồ-họa) áp dụng được: 3, 6 và 7. Đạt thì Claude mời chủ dự án duyệt. Duyệt ba mẫu chưa phải lệnh thay bộ đang dùng: thay chiêu nào thì chủ dự án nói rõ chiêu đó.

## Đã kiểm và chưa kiểm

- Đã xem đủ tám khung của ba chiêu cũ trên nền tuyết, cỏ và đêm, và đo năm chiêu trong bảng trên.
- **Chưa thử ba prompt.** Ngưỡng 65% và độ dày nét là mức đề xuất, lấy gần hai mốc đã duyệt; vẽ xong mà mắt thấy đẹp nhưng thiếu số thì báo lại, đừng ép hình.
- Chưa xem ba chiêu trong game. Code phát 8 khung ([game #155](https://github.com/giathanh/van-hon-van-dao/issues/155)) đang làm, chưa vào `main`.

## Không được ghi đè

`assets/imagegen/chieu/`, các bản thử cũ trong `ban-thu/` và mọi thư mục V4. Không commit hình chưa duyệt.
