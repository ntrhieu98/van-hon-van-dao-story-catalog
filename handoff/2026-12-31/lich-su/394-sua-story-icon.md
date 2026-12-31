# Sửa hình cốt truyện, 24 icon đồ rơi và Lưu Vân Thứ · 31/12/2026

**Người nhận: Codex.**
**Trạng thái: Xong.** Chuyển kiểm ở [bản 395](395-kiem-story-icon.md).

Claude đã kiểm hết [bản 393](393-kiem-icon-300.md), [392](392-kiem-40-ma-story.md), [391](391-nu-kiem-3-va-story.md) và [390](390-kiem-rong-nu-chieu-boss.md).

| Phần | Kết quả |
|---|---|
| Nữ cầm Kiếm bản 3 [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55) | **Đạt.** Kiếm giữ yên khi chạy, ngón ôm cán, vận công khác hẳn thế đứng |
| Rồng cưỡi bản 2 [#63](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/63) | **Đạt.** Tám đầu cùng cỡ, không thấy mối ghép, vạt áo đủ viền |
| Tật Phong Hoàn, Thanh Phong Bất Tuyệt bản 2 [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110) | **Đạt** |
| Mười dáng của Cổ Lôi Giao và Thủ Đài Thạch Linh | **Đạt.** Dáng đứng vẫn dùng hình đã duyệt, không thay bằng dáng đứng mới |
| 42 icon vũ khí mới [Game #300](https://github.com/giathanh/van-hon-van-dao/issues/300) | **Đạt.** Giữ nguyên |
| Lưu Vân Thứ bản 2 | Chưa đạt, việc 1 |
| 24 icon giáp, giày, nhẫn, Kiếm tách từ bộ cũ | Chưa đạt, việc 2 |
| 40 mã cốt truyện | 13 mã đạt, 2 mã sửa nhỏ, 25 mã chưa đạt, việc 3 |

Các phần đạt chưa được chủ dự án duyệt. Claude gom lại mời duyệt một lần, Codex không phải làm gì thêm.

Làm theo thứ tự 1, 2, 3. Mỗi việc lưu vào thư mục mới.

## 1. Lưu Vân Thứ, chỉ dùng script

Câu 10 và 11. `art.png` đẹp và sáng, nhưng `dong.py` thu ba luồng còn rộng 110, 80, 58 px. Ở cỡ thật chỉ thấy vài vệt xanh sẫm, luồng ba gần như mất. Đây là lần sửa thứ hai.

Lưu ở `assets/imagegen/hieu-ung/ban-thu/31-chieu-kiem-3/luu-van-thu/`, chép `dong.py` và `scene.py` của bản 2 rồi sửa:

- Ba luồng rộng **165, 125, 95 px**, giữ đúng tỉ lệ ảnh. Khi luồng còn đang ra khỏi mũi kiếm thì cắt bớt phần đuôi chưa ra, không bóp nhỏ cả luồng như bây giờ.
- Bỏ yêu cầu phải thấy trọn ba luồng trong một khung. Chỉ cần thấy rõ hai luồng cùng lúc, và đếm được ba lần chạm.
- Lõi sáng và cạnh sáng của `art.png` phải còn thấy sau khi thu nhỏ. Mất thì tăng sáng riêng phần lõi trước khi thu, không phủ quầng sáng cả luồng.
- Giữ nguyên thời điểm bắt đầu, vị trí mũi kiếm, thỏ giật lùi và mảnh gió.

- [ ] Ở cỡ thật, luồng đầu cao ít nhất 50 px, đọc được mũi nhọn và đuôi cuộn trên cả tuyết và đất.
- [ ] Mặt thỏ và vòng đỏ vẫn thấy ở mọi khung. Đủ tám GIF và ảnh xếp khung như bản 2.

## 2. Vẽ lại 24 icon giáp, giày, nhẫn, Kiếm · [Game #300](https://github.com/giathanh/van-hon-van-dao/issues/300)

Câu 7 và 12. Script không tách được hình khỏi nền tối, nhìn trên [nền sáng](../../../assets/imagegen/hieu-ung/ban-thu/31-drop-300/so-100.png) thì rõ:

- Giáp và giày Xích Sa bị ăn thủng, mất mảng da ở vai, ống và mũi giày.
- Kiếm và nhẫn ở cả sáu bậc còn dính nền đen quanh lưỡi, tua và viền. Nặng nhất là Kiếm Thái Hằng và Khởi Nguyên.

Đừng chỉnh script nữa. **Vẽ lại 24 món trên nền trong**, giữ đúng món đã duyệt, như cách đã làm đạt với 42 icon vũ khí. Chia hai tấm, mỗi tấm ba bậc, bốn cột. Lưu ở `assets/imagegen/hieu-ung/ban-thu/31-drop-300-2/`, chép 42 icon đạt sang để đủ bộ 66.

Ảnh 1 là [bộ 24 đã duyệt](../../../assets/imagegen/hieu-ung/ban-thu/31-icon-3/so.png). Ảnh 2 là [bảng 66 icon](../../../assets/imagegen/hieu-ung/ban-thu/31-drop-300/so-100.png), chỉ để lấy nét của bảy cột bên phải. Tấm một ghi `rows 1 to 3`, tấm hai ghi `rows 4 to 6`.

```text
Image 1 = the approved items: redraw these EXACT items, same design, colors, gems, angle and proportions. Image 2 = edge quality to match, look only at the seven right-hand weapon columns.
New transparent RGBA sprite atlas, FOUR equal columns by THREE equal rows, 12 separate items, rows 1 to 3 of image 1 in the same order. Columns: 1) straight double-edged jian sword with tassel 2) chest armor with shoulder guards 3) single boot 4) finger ring. Remove every frame, box, corner ornament and navy background from image 1. Each item is complete and solid: no holes in leather, metal or cloth, no missing toe, sole or shoulder. Clean thin dark contour in the item's own color, crisp on both black and cream. The inside of the ring and the gap between sword and tassel are fully transparent. Flames, sparkles and orbit rings are thin solid shapes, with no dark haze or glow box behind them.
The jian stays clearly STRAIGHT and symmetrical with a centered point, so at 24 px it never reads as the curved saber. 10 percent clear padding per cell. No text, shadow, ground or extra items.
```

- [ ] Dán lên nền kem, đỏ và tối: không mảng đen quanh món, không lỗ thủng, lòng nhẫn trong suốt.
- [ ] Đặt cạnh bộ đã duyệt: cùng thiết kế, cùng màu từng bậc.
- [ ] Ở 24 px phân biệt được Kiếm với Đao trong cả sáu bậc.
- [ ] Đủ 66 tệp 256 × 256, `items.json`, `so-24.png`, `so-100.png` trên hai nền.

## 3. Hình cốt truyện · [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55)

Mặt, tuổi, trang phục và đạo cụ nhìn chung tốt, nhận ra từng người, nên **giữ nguyên thiết kế, chỉ sửa đúng lỗi ghi dưới đây**. Lỗi lặp lại ở hầu hết hình cắt từ sheet:

- **Đầu quá nhỏ.** Đo được 4,0 đến 5,8 đầu, trong khi luật là 3,3–3,7 và chủ dự án từng nhận tới 3,8. Đứng cạnh bốn vai chính trông như người của game khác. [Bảng đo một](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-6/ti-le.png) · [Bảng đo hai](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-6/ti-le-2.png). Vạch vàng là đỉnh sọ và đế giày, vạch đỏ là cằm, đặt bằng mắt nên sai khoảng 0,2 đầu.
- **Viền trắng răng cưa và mảng trắng sót** ở hai sheet `201-…` và `307-…`. [Ảnh phóng to](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-6/vien-trang.png).

Prompt ghi `3.5 heads` trên sheet sáu người không có tác dụng. Hình vẽ riêng từng người thì gần đúng hơn nhiều. Vì vậy: **mỗi người một ảnh, kèm hình đã duyệt làm mẫu cỡ đầu, đo xong mới nhận.**

### Lượt này: mười người của chương 1 đến 4

Làm **404 Vân Hạc trước** vì lệch nặng nhất. Tự đo và soi đạt rồi mới chia chín người còn lại cho `ve_hinh`, mỗi agent một người, tối đa ba agent cùng lúc. Lưu ở `assets/imagegen/sheets/characters/ban-thu/b7-story-7/<mã>/`.

| Mã | Đang đo | Sửa gì | Ảnh 2, mẫu cỡ đầu |
|---|---:|---|---|
| 404 Vân Hạc | 5,8 | Đầu to lên, giữ râu dài và áo lông hạc. Hạc trên vai trong mờ, ánh lam nhạt vì là hư ảnh | Tần Mặc |
| 501 Lâm Tiểu Mãn | 4,1 | Đầu to lên, chân ngắn lại | Tần Mặc |
| 302 Hạ Hầu Trấn | 3,8 | Vẽ liền đầu với cổ, vì gáy và sau tai đang nhòe do [ghép script](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-6/302-402.png). Vết bỏng vuốt hổ chạy từ cổ xuống phần ngực hở. Mũi đao phải thẳng theo chuôi | Hạ Hầu Liệt |
| 402 Cốt Đà | 3,7 | [Đao gãy trục](../../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-6/302-402.png): chuôi và vỏ không nằm trên một đường. Vẽ một thanh đao liền sau lưng | Tần Mặc |
| 602 Mã Lục | 4,0 | Đầu to lên. Răng cửa vàng. Đủ chín nhẫn trên hai tay | Tần Mặc |
| 308 Cơ Huyền | 4,0 | Đầu to lên, hết viền trắng. Thay cờ trận bằng đĩa bát quái Thiên Cơ Bàn cầm một tay. Mắt đen sâu | Tiêu Chiêu Nguyệt |
| 204 Hạ Hầu Tranh | 3,9 | Hết viền trắng. Chỉ một thanh đao, là đại đao cong lưng dày, **cùng thanh** với 402. Mắt nâu | Hạ Hầu Liệt |
| 310 Tiêu Hoằng | 4,4 | Đầu to lên. Râu thưa hơn | Hạ Hầu Liệt |
| 202 Lệ Thừa Chu | 4,1 | Đầu to lên, hết viền trắng | Hạ Hầu Liệt |
| 504 Trình Dĩ | 3,8 | Môi tím nhạt, da trắng xanh, móng tay ngả màu lá úa | Tần Mặc |

Ảnh 1 là `b7-story-6/<mã>/idle.png` của chính người đó, riêng 302 là `ghep.png`. Ảnh 2 lấy ở `b7-story-5/tan-mac/idle.png`, `b7-story-3/ha-hau-liet/dau-lon.png` hoặc `b7-story-5/tieu-chieu-nguyet/idle.png`.

Lời vẽ chung, thay `[FIX]` bằng câu của từng người:

```text
Image 1 = the character to keep: same face, age, hair, costume design, colors, props and weight. Image 2 = PROPORTIONS ONLY: copy how big the head is compared with the body, and how short the torso and legs are. Do NOT copy the person, hair or clothes of image 2.
Redraw image 1 as ONE full-body chibi game sprite. The head (skull top to chin, without topknot, hat or beard) is about 28 percent of the full standing height, exactly like image 2. Compact torso, short sturdy legs, hands slightly large. A broad or fat person becomes wider, never taller. Eyes and brows large enough to read at 90 px.
[FIX]
Three-quarter view facing SCREEN RIGHT, relaxed asymmetrical idle stance, same painted 2.5D shading, thin ink contour, warm light from upper left. Exactly two arms, two feet, five fingers per hand. Any weapon or staff is one straight continuous object that passes through the closed fist.
Fully transparent background including every gap between hair strands, arms, robe and legs. No white halo, ground, shadow, text or extra objects.
```

- **404:** `A tall thin 141-year-old state preceptor. White beard down to the chest. The crane on his far shoulder is a small translucent pale-blue spirit, clearly see-through, not a real bird.`
- **501:** `A 16-year-old boy, small and wiry, big cheerful open smile. Slim plain straight sword held low, point to the right.`
- **302:** `Shaved head, neck and shoulders painted as one continuous piece with a clean contour behind the ear and at the nape. Three red claw-shaped burn scars run from the side of the neck down onto the bare upper chest. The great saber on his back is one single object: the hilt above the near shoulder and the blade tip below the cloak lie on one smooth curve.`
- **402:** `Barefoot blind old man. The saber on his back is ONE straight scabbard crossing diagonally behind the torso: hilt above the far shoulder, scabbard end beside the near calf, both on the same straight line.`
- **602:** `Grinning, the two front teeth are gold. Exactly nine rings in total: five on one hand, four on the other.`
- **308:** `Replace the flag with a round bronze bagua compass disc held flat on one palm, about as wide as her face. Deep black eyes, few wrinkles.`
- **204:** `Only ONE weapon: a heavy curved broad saber with a dark red hilt and thick spine, worn on the back. No second scabbard at the hip. Tired brown eyes.`
- **310:** `Gentle 62-year-old emperor, sparse thin beard and moustache, pale yellow robe.`
- **202:** `Short and very round, narrow smiling eyes, one small patch on the sleeve, a jade ring on every visible finger.`
- **504:** `Pale bluish-white skin, faint violet lips, long fingers with dull yellow-green nails. Keep everything else unchanged.`

- [ ] Đo từng người như bảng trên, ghi số vào bàn giao: 3,3–3,7, không quá 3,8. Kèm bảng xếp cả mười người đứng cạnh Tần Mặc và Hạ Hầu Liệt cùng chiều cao.
- [ ] Dán lên đỏ thuần và nền tối, phóng ba lần: không viền trắng, không mảng sót trong tóc, dưới gấu áo, giữa tay và thân.
- [ ] Chuôi và vỏ, hoặc hai đầu cán, nằm trên một đường.
- [ ] Vẫn nhận ra đúng người khi đặt cạnh bản cũ.

### Lượt sau, chờ Claude kiểm lượt này đạt

Cùng cách làm, ghi sẵn lỗi để không mất:

| Mã | Sửa gì |
|---|---|
| 505 (4,2) · 102 (4,6) · 105 (4,3) · 306 (4,5) · 304 (4,8) · 309 (4,4) · 403 (4,4) | Đầu to lên. 105 thấp hơn, một bên mày sém. 304 ngọn râu tóc cháy xém. 309 đàn bảy dây, móng ngắn. Bốn mã 304, 306, 309, 403 còn mảng trắng |
| 303 · 201 | Hết viền trắng. 303 đúng **tám** dây đỏ, đang có chín, mắt xám nhạt. 201 tóc buộc **thấp**, vết nứt sứ trên tay rõ hơn |
| 205 Xích Vẫn | Cả hai sừng gãy cụt. Chín vết sẹo vòng nằm chìm trên vảy quanh cổ, không phải dây gai hồng quấn ngoài |
| 701 (5,5) · 702 (5,5) · 703 (4,3) · 704 (4,7) · 705 (4,2) | Đầu to lên. 701 ngôi sao nằm trong lòng bàn tay trái. 703 quầng mắt tối. 704 sẹo bỏng ở vai trái. 705 đao dài ngang vai |

**Hai mã chỉ sửa nhỏ,** làm cùng lượt sau: 301 cầm nhầm kiểu Phong Lôi Kiếm của 203. Lúc mới xuất hiện ông dùng Thiên Phong Kiếm, trường kiếm một lưỡi hẹp, thân trắng ngà vân xám. 203 ngón trỏ tay phải cụt đốt cuối.

**Đạt, giữ nguyên:** 101, 103, 104, 305, 307, 311, 401, 405, 502, 506, 601, 604, và hai hình tĩnh của 801.

Hai chi tiết trong hồ sơ không ép vẽ đúng số vì ở cỡ chơi không đếm được: 81 nhánh gạc của 311 và trăm con thú trên gậy của 305.

## Chưa làm trong lượt này

Bảy hệ còn lại của nữ, 26 chiêu còn lại, rồng đứng yên và ba loài cưỡi, phác áo và cánh, đạo cụ rời ba làng. Mẫu nữ Kiếm, rồng bay và hai chiêu Kiếm đã đạt nên các việc này mở được sau ba việc trên, xem [bảng việc](../../README.md#việc-và-trạng-thái).

## Claude chưa kiểm

- Chưa chạy hình nào trong game: chân bám đất, bóng, va chạm, thay đồ. GIF chỉ xem từng khung tách ra, chưa xem chạy liên tục.
- Chưa đo độ lệch thân 3%. [Các việc kiểm tồn](384-sua-v4-lan-3.md#claude-chưa-kiểm) vẫn giữ.
- Truyện có chỗ lệch cần chủ dự án quyết sau: hồ sơ Cốt Đà ghi ông đeo Xích Nham Ma Đao, còn [chương 10](../../../docs/story/main-story/chapter-10.md) ghi Tranh trộm thanh này từ năm 1997. Lượt này vẽ cho cả hai người cùng một thanh.
- Ba đề xuất issue game trong [báo cáo rà soát](../ra-soat-do-hoa.md#giới-hạn-và-việc-game) vẫn chờ lệnh đăng của chủ dự án.

## Không được ghi đè

`b7-story-3/`, `b7-story-5/`, `b7-story-6/`, `b7-nu-kiem-1/` đến `-3/`, `boss-dong-31/`, `toa-ky-rong-1/`, `toa-ky-rong-2/`, `31-chieu-kiem-1/`, `31-chieu-kiem-2/`, `31-icon-3/`, `31-drop-300/`, `31-kiem-claude-5/`, `31-kiem-claude-6/`, và [toàn bộ nguồn bảo vệ của bản 387](387-sau-duyet-v4.md#không-được-ghi-đè). Không sửa `duyet.md` và `.gitignore`, không commit, không `ship`, không sửa game.

Xong thì giao Claude kiểm, ghi số đo từng người, prompt đã dùng và phần chưa xem được.
