# Hạ góc Kiếm, Đao của B6 và vẽ lại sáu khung nam B5 đi phải · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án đã chọn "Theo Claude" cho [hai điểm cần chốt](229-claude-chot-tay-va-buoc.md): hạ Kiếm, Đao về góc B5 và vẽ lại sáu khung đi còn răng cưa. Đây là chọn cách sửa, **chưa phải duyệt B5, B6 hay "merge V4"**. Issue: [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91), [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54).

Cách nắm cả bảy món, viền tà áo và nhịp đi đã đạt, giữ nguyên.

## Việc 1 · Hạ Kiếm và Đao

Mẫu góc: [B5 trên, B6 dưới](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-2/claude-kiem/b5-tren-b6-duoi.png). Lưỡi đang lệch khoảng 50° so với phương thẳng đứng, cần **30–34°**.

- **Không vẽ lại bàn tay.** Tách nắm tay cùng cổ tay khỏi ống tay áo, rồi xoay chung với vũ khí 16–20° quanh cổ tay, tâm khoảng (372, 530) trên ảnh 900 × 1120, mũi kiếm đi xuống. Claude đã thử thô: lưỡi về đúng góc và nắm tay vẫn tự nhiên.
- Xoay xong thì lớp lót xanh bên trái cổ tay bị hở. Vá liền lớp lót, và cho cổ tay chui dưới mép ống tay, không lộ đường cắt.
- Chuôi nằm trước lớp lót và mép ống tay, như Đao B5. Xoay từ ảnh vũ khí gốc trong [b6-bay-mon-29](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29/kiem-weapon.png), tránh xoay chồng hai lần làm nhòe.

## Việc 2 · Ba vết nhỏ của B6

Tọa độ trên ảnh 900 × 1120 trong `b6-bay-mon-29-2`:

1. **Bút, dưới ngón út** (x 285, y 455): thiếu một đoạn nét viền tối.
2. **Bút, mép trái lớp lót ống tay** (x 298–303, y 465–490): răng cưa, thiếu viền.
3. **Mép trái đai lưng, cả tám thế** (x 468–473, y 430–480): còn vệt mờ, độ đặc khoảng 16–55 trên 255. Xóa vệt, giữ nét viền đai.

## Việc 3 · Vẽ lại khung 1, 2, 3, 5, 6, 7 của nam B5 đi phải

Ảnh chứng cứ: [viền khung 5, 1 cạnh khung 4, 8](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-3/claude-kiem/vien-5-1-so-4-8.png) · [dải tám khung](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-3/dark.png).

Làm như khung 4 và 8 lượt trước: ImageGen vẽ nguyên người ở cỡ lớn, thu về ô 444 px, căn theo mốc dưới. **Không sửa viền bằng script lọc hoặc co mặt nạ nữa**, vì cách đó đã hỏng ba lần. Ảnh vào cho mỗi khung là chính khung đó trong `b5-nam-di-29-3`, để lấy dáng, và khung 8, để lấy nét, màu, trâm và giày.

Vẽ xong khung 5 trước, vì khung này răng cưa nặng. Đạt rồi mới chia năm khung còn lại cho `ve_hinh`, tối đa ba agent cùng lúc.

Mép trái và mép phải của vùng đặc (alpha từ 128), ô 444 px. Sai lệch cho phép 4 px:

| Khung | Tay, y 180–229 | Gối, y 270–309 | Giày, y 370–401 | Sát đất, y 420–429 |
|---|---|---|---|---|
| 1 | 152–323 | 134–292 | 127–350 | 149–315 |
| 2 | 163–301 | 151–280 | 135–271 | 238–300 |
| 3 | 177–285 | 161–290 | 197–249 | 194–256 |
| 5 | 161–323 | 151–292 | 114–351 | 139–315 |
| 6 | 165–299 | 152–283 | 143–278 | 243–309 |
| 7 | 173–283 | 166–290 | 190–244 | 205–266 |

Đồng bộ cả tám khung: đầu, mão và mặt cùng cỡ, cùng chỗ; giọt trâm nguyên vẹn như khung 8; cả hai giày có khóa bạc. **Khung 4 đang thiếu khóa giày**, chỉ thêm khóa, không vẽ lại.

```text
Redraw this exact sprite cleanly at high resolution. Reference one gives the pose: keep the same leg, foot, arm and
hand positions, the same robe swing, the same upright posture and head position. Reference two gives the finish: same
character, same line width, same colors, same silver lotus crown, same hairpin with one complete teardrop bead hanging
from it, same black boots with one silver buckle on each foot. True profile facing RIGHT.
Smooth continuous dark outline around the whole figure, smooth trousers and boots, empty space between the two legs,
no stray white patch between robe and trousers. Five anatomically correct fingers on each visible hand.
Transparent background, no white fringe, no jagged edge, no glow, no shadow, no text.
```

## Tiêu chí hoàn thành

- [ ] Kiếm và Đao lệch 30–34° so với phương thẳng đứng. Đặt cạnh B5 thấy cùng một thế, cổ tay không gãy, lớp lót liền trên nền sáng và tối.
- [ ] Ba vết ở Việc 2 đã hết. Thương, Trượng, Cung, Quạt chỉ đổi ở mép đai lưng.
- [ ] Sáu khung đi đúng mốc trong bảng, không răng cưa và không chấm trắng khi phóng 3 lần trên nền sáng và tối.
- [ ] Lần lượt lật tám khung: mão, giọt trâm, khóa giày, cỡ đầu và màu áo không đổi.
- [ ] Có ảnh cận tay, ảnh cạnh B5, ảnh 90 px trên cát và đá, GIF tốc độ thật và chậm ¼, kèm prompt đã dùng.

Lưu vào thư mục mới `ban-thu/b6-bay-mon-29-3/` và `ban-thu/b5-nam-di-29-4/`. Không kịp hết thì giao theo thứ tự Việc 1, 2, 3 và ghi phần còn dở.

## Còn chờ và chưa kiểm

- Bảy món trên hai áo còn lại của B6: chờ Claude kiểm Việc 1 đạt.
- Ba hướng đi còn lại: chờ chủ dự án duyệt dáng B5.
- B6 chưa kiểm thở, đi, đánh, góc khác, bóng, thú cưỡi, giao diện và trong game. Nam đi chưa có bóng, chưa kiểm trong game.
- Các mục chờ kiểm chung, phase bị chặn và việc chờ duyệt giữ ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), kể cả [ba đề xuất game chưa đăng](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng).

## Không được ghi đè

`b6-trang-bi-29`, `b6-tay-29`, `b6-bay-mon-29`, `b6-bay-mon-29-2`, `b5-nam-di-29`, `b5-nam-di-29-2`, `b5-nam-di-29-3`, mọi bản thử B5, các bộ V4, catalog và bộ đang dùng. Không commit hay `ship` hình.
