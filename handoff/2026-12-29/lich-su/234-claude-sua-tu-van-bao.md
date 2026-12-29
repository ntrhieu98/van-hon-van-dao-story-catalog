# Sửa cách cắt Tử Vân Bào B6 và ghép bốn món còn lại · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 233](233-codex-kiem-tu-van-va-buoc.md). **Nam B5 đi phải đạt đủ tám khung**, đã chuyển sang chờ chủ dự án duyệt. **Ba vết vá Bạch Vân Bào đạt.** **Tử Vân Bào chưa đạt:** dáng và cách cầm đúng, còn lỗi ở bước cắt. Hình vẽ gốc `arms-gen.png` không có lỗi này, nên Việc 1 chỉ sửa script, không vẽ lại. Issue: [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91), [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54).

## Kết quả kiểm

| Câu studio | Nam B5 đi phải | B6 Bạch Vân Bào | B6 Tử Vân Bào, bốn thế góc ¾ |
|---|---|---|---|
| 2. Dáng | Đạt | Đạt | Đạt, cùng thế với Bạch Vân Bào |
| 3. Chuyển động | Đạt: tay vung đủ trước và sau thân, ngược nhịp chân. Nối 4→5 và 8→1 không đổi trang phục | Chưa kiểm | Chưa kiểm |
| 4. Trang bị | Không áp dụng | Đạt | Cán xuyên lòng tay, ngón ôm vòng, mu tay đúng phía. **Bút chưa đạt ở ngón út**, xem Việc 1 |
| 6. Đồng bộ | Đạt. Xanh ngọc khung 4 đậm hơn chút, ở 90 px không thấy | Đạt | Màu và họa tiết đạt. **Nét tay gắt hơn thân** |
| 7. Nổi bật | Đạt ở 90 px | Đạt | Đạt ở 90 px trên cát và đá |
| 8. Tiếp đất | Chân trụ bám đất. Chưa có bóng | Chưa có bóng | Chưa có bóng |
| 9. Thay đồ | Chưa kiểm | Đạt: hết điểm thủng, hết chấm tối | Bốn thế chung một thân, giáp vai phủ đúng lên tay áo |
| 12. Sắc nét | Đạt: khung 4 và 8 mượt như sáu khung kia | Đạt: đáy lót cong liền, mép đai gọn | **Chưa đạt:** cánh tay răng cưa, mép đai trái mờ |
| 1, 5, 10, 11 | Chưa kiểm hoặc không áp dụng | Chưa kiểm hoặc không áp dụng | Chưa kiểm hoặc không áp dụng |

Khung 5 cũ có đáy xanh tới y 340, lệch 2 px so với mốc. Ở 90 px chưa tới nửa pixel, giữ nguyên. Claude xem từng khung và ảnh tách từ GIF, chưa xem phát liên tục hay trong game.

Ảnh B5: [tám khung trên map](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-5/claude-kiem/tam-khung-tren-map.png) · [đi trên map, tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-5/claude-kiem/di-tren-map-3x-that.gif) · [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-5/claude-kiem/di-tren-map-3x-cham.gif) · [cỡ trong game](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-5/claude-kiem/di-tren-map-90-that.gif). Ảnh B6: [lót tay Bạch Vân Bào, hai cột đầu là bản mới](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-4/claude-kiem/lot-tay-6x.png).

## Việc 1 · Sửa bước cắt bốn thế Tử Vân Bào

Chép [build.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29/build.py) sang thư mục mới rồi sửa. Tọa độ dưới đây trên ảnh 900 × 1120.

| Lỗi | Vị trí | Nguyên nhân và cách sửa |
|---|---|---|
| Ngón út của Bút cụt phẳng, mất viền dưới | [Bút phóng 7 lần](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29/claude-kiem/but-7x.png), x 263–286, y 450–454 | Dòng `rod\|=(Y>272)&(Y<300)&(X<1310)` xóa luôn đáy ngón. Bỏ dòng này, chỉ xóa phần cán hồng. Ngón út phải có viền tối liền tới sát cán như bản Bạch Vân Bào |
| Bút còn mẩu nâu vàng kẹp giữa ngón trỏ và ngón cái | x 271–278, y 401–405 | Mẩu này có sẵn trong ảnh vẽ. Xóa đi, giữ viền trên ngón trỏ |
| Bút hở một khe sáng giữa cán và hộ uyển | x 311–316, y 457–463 | Vùng xóa cán hồng rộng hơn cán thật. Cho cán bút phủ kín, hoặc tô nối hộ uyển phía sau cán |
| Viền bàn tay, hộ uyển và tay áo răng cưa, cả bốn thế | [trái là cách đang dùng, phải là cách nên dùng](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29/claude-kiem/vien-truoc-sau.png) | `transform` thu nhỏ còn khoảng một nửa mà không khử răng cưa. Thu bằng `resize(..., LANCZOS)`, hoặc biến đổi ở cỡ gấp ba rồi thu một lần như `fit.py`. Claude thử trên tay Bút: điểm viền chuyển mềm tăng từ 652 lên 966 |
| Vài chấm hồng tím sót quanh cán Kiếm trong lòng tay | [Kiếm phóng 6 lần](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29/claude-kiem/kiem-6x.png), quanh (384–398, 552–562) và (370–384, 575–592) | Màu của cán mẫu. Thay bằng màu da tối hoặc màu cán kế bên |
| Vệt xám mờ ở mép trái đai lưng của thân chung | [đai phóng 6 lần](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29/claude-kiem/dai-6x.png), x 463–470, y 435–475 | Bóng mờ của ảnh nguồn. Vẽ một viền tối liền như đã làm với đai Bạch Vân Bào |

Vị trí nắm, góc và chiều dài ba món vũ khí giữ nguyên. Kiếm giữ 31,9°.

## Việc 2 · Bốn món còn lại trên Tử Vân Bào

Làm sau khi Việc 1 qua hết tiêu chí bên dưới. Dùng cùng thân chung và cùng script đã sửa. Lớp vũ khí lấy nguyên từ [b6-bay-mon-29-4](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-4/), không đổi vị trí, góc hay chiều dài.

- **Đao:** dùng lại tay Kiếm, căn theo cán Đao 30,8°.
- **Trượng:** dùng lại tay Thương.
- **Cung, Quạt:** vẽ hai tay mới bằng prompt dưới, chừa vai như bốn tay trước. Thế mẫu: [Cung](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-4/cung-b6.png) · [Quạt](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-4/quat-b6.png). Ảnh nét và áo: [bốn tay đã vẽ](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29/arms-gen.png).
- Dây cung nằm trước tay áo hay sau tay áo: giữ đúng thứ tự lớp của bản Bạch Vân Bào.

```text
Transparent PNG sprite parts sheet. Draw TWO separate isolated RIGHT arms, from below the shoulder armor to the
fingertips, at equal scale with a wide empty gap. Match the first reference exactly for sleeve, bracer and finish: fitted
midnight violet sleeve gathered at the elbow, dark forearm bracer with gold trim and gold engraving, peach skin, same
dark contour width.
Copy each hand from the matching reference exactly: same grip, same thumb, same wrist direction.
ARM 1 (second reference, the bow hand): hangs relaxed, slightly forward. The back of the hand faces the viewer and
points up, knuckles on top, four fingers curl DOWN over the rod, thumb hidden behind it. The rod runs from upper left to
lower right, about 55 degrees from vertical, and shows on both sides of the fist.
ARM 2 (third reference, the fan hand): elbow bent, forearm nearly horizontal toward the viewer's LEFT, closed fist,
thumb resting on top of the index finger and pointing up along the rod. The rod leans about 14 degrees, its top toward
the upper left, its lower end emerging below the little finger.
Every rod is plain, straight, round, flat solid magenta #FF00FF, passing THROUGH the closed palm. Nothing else shows
between the thumb and the index finger. The little finger has a complete dark outline. The bracer ends cleanly at the
wrist, with no gap and no cut line.
Five anatomically correct fingers. No weapon, no body, no shoulder armor, no glow, no shadow, no text.
```

Góc cán trong prompt là ước lượng bằng mắt. Đo lại theo lớp vũ khí trước khi căn.

## Tiêu chí hoàn thành

- [ ] Bút: ngón út tròn, viền liền; không còn mẩu nâu và khe sáng, xem ở 7 lần trên nền sáng và tối.
- [ ] Viền tay mượt ngang với thân áo, không còn bậc thang. Không còn chấm hồng tím ở mọi thế.
- [ ] Mép trái đai lưng có một nét viền liền, không còn vệt mờ trên nền sáng.
- [ ] Bảy món và tay không dùng chung một thân. Vũ khí trùng từng pixel vị trí với bản Bạch Vân Bào ở phần không bị tay che.
- [ ] Đao, Trượng, Cung, Quạt: cán qua lòng tay, ngón ôm vòng, cổ tay liền hộ uyển. Mu tay cầm Cung quay lên trên.
- [ ] Có ảnh cận tay hai nền cho cả tám thế, ảnh cạnh Bạch Vân Bào, ảnh 90 px trên cát và đá, kèm prompt và script.

Lưu vào thư mục mới `ban-thu/b6-tu-van-bao-29-2/`. Phiên chính tự làm, chưa chia subagent. Không kịp Việc 2 thì giao Việc 1 trước và ghi phần còn dở.

## Còn chờ và chưa kiểm

- **Chờ chủ dự án duyệt:** dáng đi phải của nam B5, để mở ba hướng còn lại. Chưa duyệt thì chưa vẽ ba hướng đó.
- **Áo vải với bảy món:** chờ Claude kiểm bản này đạt.
- B6 chưa kiểm thở, đi, đánh, góc khác, bóng, thú cưỡi, giao diện và trong game. Nam đi chưa có bóng, chưa kiểm trong game.
- Các mục chờ kiểm chung, phase bị chặn và việc chờ duyệt giữ ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), kể cả [ba đề xuất game chưa đăng](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng).

## Không được ghi đè

`b6-tu-van-bao-29`, `b6-bay-mon-29-4`, `b5-nam-di-29-5`, các thư mục trong [bản 232](232-claude-ve-lai-khung-4-8.md#không-được-ghi-đè), các bộ V4, catalog và bộ đang dùng. Không commit hay `ship` hình.
