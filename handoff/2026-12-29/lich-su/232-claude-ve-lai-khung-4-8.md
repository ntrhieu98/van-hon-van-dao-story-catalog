# Vẽ lại khung 4, 8 nam B5 đi phải và mở Tử Vân Bào B6 · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 231](231-codex-kiem-goc-b6-va-buoc-b5.md). **Góc Kiếm, Đao của B6 đạt. Sáu khung đi vẽ lại đạt.** Khung 4 và 8 cũ chưa đạt khi đặt cạnh sáu khung mới, nên chưa đưa chủ dự án. Chủ dự án chưa duyệt hình nào ở đây. Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91).

## Kết quả kiểm

| Câu studio | B6 Bạch Vân Bào, góc ¾, ảnh tĩnh | Nam B5 đi phải |
|---|---|---|
| 2. Dáng | Đạt | Đạt |
| 3. Chuyển động | Chưa kiểm | Nhịp tay chân đạt. **Chưa đạt ở khung 4 và 8:** tua, ống tay trong và tà áo đổi đột ngột, xem Việc 1 |
| 4. Trang bị | **Đạt.** Đo lại Kiếm 31,9°, Đao 30,8°, cùng thế với B5. Chiều dài và cách nắm giữ nguyên | Không áp dụng |
| 6. Đồng bộ | Đạt | Sáu khung mới đạt mão, trâm, khóa giày. **Khung 4** xanh ngọc đậm hơn, da cam hơn |
| 7. Nổi bật | Đạt ở 90 px trên cát và đá | Đạt |
| 8. Tiếp đất | Chưa có bóng | Chân trụ lệch dưới 3 px ở cỡ 90 px, đạt. Chưa có bóng |
| 9. Thay đồ | Đạt: tám thân giống hệt nhau. Năm thế ngoài Kiếm, Đao, Bút chỉ đổi mép đai | Chưa kiểm |
| 12. Sắc nét | Đạt ở 90 px. Còn vết vá nhỏ, xem Việc 2 | Khung 1, 2, 3, 5, 6, 7 đạt. **Khung 4 và 8 răng cưa** quanh cả người |
| 1, 5, 10, 11 | Chưa kiểm hoặc không áp dụng | Chưa kiểm hoặc không áp dụng |

Claude xem từng khung và ảnh tách từ GIF trên map, chưa xem phát liên tục hay trong game. Lượt trước Claude ghi khung 4 và 8 mượt hơn, vì lúc đó chỉ so với sáu khung cũ xấu hơn.

## Việc 1 · Vẽ lại khung 4 và 8 của nam B5 đi phải

Ảnh chứng cứ: [khung 3, 4, 7, 8 phóng 3 lần](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/claude-kiem/khung-3-4-7-8.png) · [đi trên map, tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/claude-kiem/di-tren-map-3x-that.gif) · [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/claude-kiem/di-tren-map-3x-cham.gif) · [cỡ trong game](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/claude-kiem/di-tren-map-90-that.gif).

| Khung | Cần sửa |
|---|---|
| 4 | Mất hẳn hạt ngọc và **tua vàng**, trong khi bảy khung kia đều có, nên tua chớp tắt mỗi vòng đi. Hạt ngọc khuất sau bàn tay được, tua phải lộ dưới bàn tay, khoảng x 266–286, y 230–262. Khóa giày vẽ liền, thay cho khóa dán |
| 8 | Mất **ống tay trong màu trắng** ở cổ tay gần. Tà áo dài hơn: đáy viền xanh ở y 350, bảy khung kia ở 329–338. Đưa về khoảng 334 |
| Cả hai | Răng cưa quanh người. Ảnh lớn trong `b5-nam-di-29-3` vẫn mượt, lỗi sinh ra ở bước lọc mặt nạ của `cut.py` |

Làm đúng cách đã đạt với sáu khung kia: ImageGen vẽ nguyên người ở cỡ lớn, thu một lần bằng [fit.py](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/fit.py), giữ alpha. Không lọc hay co mặt nạ, không dán khóa giày.

- Khung 4: ảnh dáng là [right-4.png](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/right-4.png), ảnh nét là [khung 5 bản lớn](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/5.png).
- Khung 8: ảnh dáng là [right-8.png](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/right-8.png), ảnh nét là [khung 7 bản lớn](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-4/f7/7.png).

Mép trái và mép phải của vùng đặc (alpha từ 128), ô 444 px, sai lệch cho phép 4 px:

| Khung | Tay, y 180–229 | Gối, y 270–309 | Giày, y 370–401 | Sát đất, y 420–429 |
|---|---|---|---|---|
| 4 | 174–295 | 158–304 | 154–275 | 148–210 |
| 8 | 163–307 | 159–304 | 158–275 | 149–211 |

```text
Redraw this exact sprite cleanly at high resolution. Reference one gives the pose: keep the same leg, foot, arm and
hand positions, the same upright posture and head position. Reference two gives the finish: same character, same line
width, same colors, same silver lotus crown, same hairpin with one complete teardrop bead hanging from it, same black
boots with one silver buckle on each foot. True profile facing RIGHT.
[FRAME 4: a jade bead and a golden tassel hang from the belt ring. The near hand may hide the bead, but the golden
tassel is clearly visible just below that hand, beside the black and gold sash.]
[FRAME 8: a white inner cuff shows between the wide sleeve and the near wrist. The robe hem is as short as in
reference two, so more of the trousers shows above the boots.]
Smooth continuous dark outline around the whole figure, smooth trousers and boots, empty space between the two legs,
no stray white patch between robe and trousers. Five anatomically correct fingers on each visible hand.
Transparent background, no white fringe, no jagged edge, no glow, no shadow, no text.
```

Sáu khung còn lại chép nguyên từ `b5-nam-di-29-4`, chỉ xóa điểm gần như trong suốt (alpha dưới 8) nằm rời khỏi người.

## Việc 2 · Ba vết vá của B6

Không ảnh hưởng kết luận góc Kiếm, Đao. Tọa độ trên ảnh 900 × 1120 trong `b6-bay-mon-29-3`. Ảnh chứng cứ: [lót tay phóng 8 lần, Kiếm trên, Đao dưới](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-3/claude-kiem/lot-tay-8x.png).

1. **Kiếm và Đao, đáy lớp lót cạnh cổ tay** (x 350–362, y 548–558): viền thành bậc thang, còn chấm tối rời ở x 362–366, y 525–535. Vẽ lại một nét cong liền từ viền lót bên trái tới mép cổ tay.
2. **Kiếm và Đao, một điểm thủng** ở (398, 523): thấy nền xuyên qua ống tay.
3. **Mép trái đai lưng, cả tám thế** (x 472–474, y 432–460): vệt mờ đã bớt nhiều, viền còn lởm chởm. Vẽ một nét viền liền, đừng chỉ xóa theo ngưỡng alpha.

## Việc 3 · Thử ba thế trên Tử Vân Bào

Góc Kiếm, Đao đã đạt nên mở hai áo còn lại: Tử Vân Bào (người bên phải) và Áo vải (người bên trái) trong [robes.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/robes.png). Hai áo này tay bó có hộ uyển, khác ống tay rộng của Bạch Vân Bào, nên phải thử lại chỗ nối cổ tay.

Lượt này chỉ làm **Tử Vân Bào với Kiếm, Thương, Bút và tay không**, góc ¾. Phiên chính tự làm, chưa chia subagent. Claude kiểm đạt rồi mới giao bốn món còn lại và Áo vải.

- Bàn tay và vũ khí lấy đúng thế đã đạt: [Kiếm](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-3/kiem-b6.png) · [Thương](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-3/thuong-b6.png) · [Bút](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-3/but-b6.png) · [tay không](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-3/tay-khong-b6.png). Giữ vị trí nắm, góc và chiều dài vũ khí.
- Vẽ cả cánh tay từ dưới giáp vai tới đầu ngón, không ghép tay của Bạch Vân Bào vào hộ uyển. Kiếm nghiêng 30–34° ngay từ lúc vẽ, để khỏi phải xoay và vá như lượt này.
- Giáp vai vàng nằm trên tay áo. Thân áo chỗ tay cũ bị bỏ ra phải vẽ liền hạc, mây và viền tà. Bốn thế dùng chung một thân.
- Chuôi kiếm nằm trước hộ uyển và tay áo.

```text
Transparent PNG sprite parts sheet. Draw FOUR separate isolated RIGHT arms of the purple-robed man on the right of the
first reference, from below the shoulder armor to the fingertips, at equal scale with wide empty gaps. Same fitted
midnight violet sleeve gathered at the elbow, dark forearm bracer with gold trim and gold engraving, same peach skin
and dark contour width.
Copy each hand from the matching reference exactly: same grip, same thumb, same wrist direction.
ARM 1 (second reference): hangs relaxed, back of the hand on the outer left edge, fingers wrapped around the rod.
The rod leaves the web toward the lower left, 32 degrees from vertical, its short other end emerges toward the upper
right in front of the bracer.
ARM 2 (third reference): elbow bent, forearm nearly horizontal toward the viewer's LEFT, fist around a vertical rod.
ARM 3 (fourth reference): elbow bent, forearm raised toward the viewer's LEFT, wrist straight, closed fist, the rod runs
from upper left to lower right and emerges below the little finger.
ARM 4 (fifth reference): hangs relaxed and empty, fingers loose and natural, no rod.
Every rod is plain, straight, round, flat solid magenta #FF00FF, passing THROUGH the closed palm and visible on BOTH
sides of the fist. The bracer ends cleanly at the wrist, with no gap and no cut line.
Five anatomically correct fingers. No weapon, no body, no shoulder armor, no glow, no shadow, no text.
```

## Tiêu chí hoàn thành

- [ ] Khung 4 và 8 đúng mốc, viền mượt như khung 3 và 7 khi phóng 3 lần trên nền sáng và tối.
- [ ] Lật lần lượt tám khung: tua vàng, ống tay trong, giọt trâm, hai khóa giày đều còn. Đáy tà áo nằm trong y 329–338. Màu áo và da không nhảy.
- [ ] Ba vết ở Việc 2 đã hết trên nền sáng và tối, ngoài đó không đổi gì trên Bạch Vân Bào.
- [ ] Tử Vân Bào: cán đi qua lòng tay, ngón ôm vòng, cổ tay liền với hộ uyển, bốn thế cùng một thân, đặt cạnh Bạch Vân Bào thấy cùng thế.
- [ ] Có ảnh cận tay hai nền, ảnh cạnh Bạch Vân Bào, ảnh 90 px trên cát và đá, GIF đi tốc độ thật và chậm ¼, kèm prompt đã dùng.

Lưu vào thư mục mới `ban-thu/b5-nam-di-29-5/`, `ban-thu/b6-bay-mon-29-4/` và `ban-thu/b6-tu-van-bao-29/`. Không kịp hết thì giao theo thứ tự Việc 1, 2, 3 và ghi phần còn dở.

## Còn chờ và chưa kiểm

- Bốn món còn lại trên Tử Vân Bào và cả bảy món trên Áo vải: chờ Claude kiểm Việc 3 đạt.
- Ba hướng đi còn lại: chờ chủ dự án duyệt dáng B5. Claude sẽ đưa chủ dự án xem nam đi phải khi Việc 1 đạt.
- B6 chưa kiểm thở, đi, đánh, góc khác, bóng, thú cưỡi, giao diện và trong game. Nam đi chưa có bóng, chưa kiểm trong game.
- Các mục chờ kiểm chung, phase bị chặn và việc chờ duyệt giữ ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), kể cả [ba đề xuất game chưa đăng](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng).

## Không được ghi đè

`b6-trang-bi-29`, `b6-tay-29`, `b6-bay-mon-29`, `b6-bay-mon-29-2`, `b6-bay-mon-29-3`, `b5-nam-di-29`, `b5-nam-di-29-2`, `b5-nam-di-29-3`, `b5-nam-di-29-4`, mọi bản thử B5, các bộ V4, catalog và bộ đang dùng. Không commit hay `ship` hình.
