# Đổi thế cầm Bút của B6 theo ảnh mẫu · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án xem [bản 263](../lich-su/263-claude-duyet-hai-ao-va-bon-huong.md) và gửi ảnh mẫu: "Sửa lại một chút dáng cầm bút như này nhé", rồi chọn bút dài **3/5 người**. Yêu cầu này thay thế cầm Bút 29-9 đã duyệt và cỡ bút tầm trung cũ. Chỉ đổi Bút, trên cả ba áo.

Issue: [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91). Thư mục trong bài đều nằm ở `assets/imagegen/sheets/characters/ban-thu/`.

## Ảnh mẫu và bản phác

- [Ảnh chủ dự án gửi](../../../assets/imagegen/sheets/characters/ban-thu/b6-but-29-phac/mau-chu-du-an.jpg) · [cắt phần tay và bút](../../../assets/imagegen/sheets/characters/ban-thu/b6-but-29-phac/mau-can.png). **Chỉ lấy thế tay phải và hướng bút.** Không lấy áo, mặt, chân, kiểu bút, tay trái bắt quyết, hào quang, giấy bay.
- [Bản phác](../../../assets/imagegen/sheets/characters/ban-thu/b6-but-29-phac/phac.png): cột 1 là bản cũ, **cột 3 là cỡ đã chọn**. [Cỡ trong game](../../../assets/imagegen/sheets/characters/ban-thu/b6-but-29-phac/phac-90-2x.png) · [cận tay](../../../assets/imagegen/sheets/characters/ban-thu/b6-but-29-phac/tay-7x.png) · [script và số ghép](../../../assets/imagegen/sheets/characters/ban-thu/b6-but-29-phac/phac.py). Bản phác chỉ để căn vị trí, không nộp.

## Thế cầm mới

Tọa độ trên ảnh 900 × 1120, người cao 1000 px.

| Phần | Số |
|---|---|
| Hướng | Cán bắt chéo trước thân, nghiêng 31° so với phương đứng. Đuôi ở trên bên trái ảnh, ngòi ở dưới bên phải |
| Dài | 600 px từ ngòi tới đuôi. Cán rộng khoảng 20–22 px |
| Điểm | Đuôi (233, 326), tâm lòng tay (384, 578), ngòi (542, 840) |
| Điểm nắm | 0,51 tính từ ngòi, thay mốc 0,74 cũ. Dùng chung cho mọi hướng về sau |
| Cánh tay | Tay phải buông thẳng cạnh hông, dùng `tay-khong-arm` của từng áo, bỏ bàn tay cũ |
| Thứ tự lớp | Thân, rồi bút, rồi cánh tay và bàn tay. Cán đi **sau** cẳng tay và ống tay, luồn qua lòng tay, ló ra dưới ngón cái, **trước** vạt áo |

Thân nền: `base` của Áo vải và Tử Vân Bào, `but-base` của Bạch Vân Bào.

## Cần vẽ

Bản phác còn hai chỗ phải vẽ bằng ImageGen, mỗi chỗ một ảnh, sửa tối đa một lần. Chưa đạt thì quay về ảnh gốc, không sửa tiếp trên bản đã sửa.

**1. Bàn tay.** Tay buông hiện để các ngón thõng cạnh cán, có khe hở giữa ngón và cán. Cần các ngón ôm vòng. Vẽ một bàn tay, dùng chung cho ba áo. Ảnh 1 là [cận tay bản phác](../../../assets/imagegen/sheets/characters/ban-thu/b6-but-29-phac/tay-7x.png), ảnh 2 là [ảnh mẫu phần tay](../../../assets/imagegen/sheets/characters/ban-thu/b6-but-29-phac/mau-can.png), ảnh 3 là [Áo vải tay không](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-10/tay-khong-b6.png).

```text
Transparent PNG sprite part. Draw ONE isolated RIGHT hand with a short stub of bare wrist, hanging straight down at the
side and loosely holding a thick round staff-like shaft, exactly like the hand in reference two.
The back of the hand faces the viewer. The shaft runs diagonally from the upper LEFT, passes BEHIND the wrist, goes
through the palm and comes out at the lower RIGHT below the thumb, about 31 degrees from vertical.
The four fingers wrap around the far side of the shaft and their tips curl back under it. The thumb closes over the near
side and rests along the shaft. Relaxed grip, not a clenched fist, no gap between the fingers and the shaft.
Exactly five fingers, natural knuckles.
Match reference three exactly: hand size, skin color, line width, dark outline, painted shading, light direction.
Draw the shaft as a plain flat magenta cylinder so it can be removed later. Clean smooth antialiased silhouette.
No sleeve, no bracer, no body, no glow, no shadow, no text.
```

**2. Cây bút.** Bút cũ phóng 1,8 lần bị mờ, và lật gương thì sai hướng sáng. Vẽ lại cùng kiểu ở cỡ lớn rồi thu xuống. Ảnh 1 là [bút hiện tại](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-10/but-weapon.png).

```text
Transparent PNG game weapon. Redraw the exact same large calligraphy brush of reference one, crisp and at high
resolution, standing perfectly vertical, tail on top, bristles at the bottom.
Same design from top to bottom: light green jade bud finial, small carved gold collar, straight dark green jade shaft of
even width, long carved gold ferrule, full white bristle head ending in one curved black ink tip.
Total length is about 27 times the shaft width. The bristle head is about three times as wide as the shaft.
The ink tip curves gently toward the viewer's RIGHT.
Smooth continuous dark outline, painted shading, light from the upper left. No hand, no tassel, no glow, no ink splash,
no shadow, no text.
```

Xoay và thu đều bút vào các điểm ở bảng trên, không kéo xiên. Cắt màu hồng của cán ở lớp tay, không để sót vệt hồng ở kẽ ngón.

## Cách làm

1. Phiên chính làm **Áo vải** trước. Đạt rồi mới ghép cho Bạch Vân Bào và Tử Vân Bào. Không cần subagent.
2. Lưu vào `b6-ao-vai-29-11/`, `b6-bay-mon-29-9/`, `b6-tu-van-bao-29-6/`. Chép nguyên từ `b6-ao-vai-29-10`, `b6-bay-mon-29-8`, `b6-tu-van-bao-29-5`, chỉ thay các tệp `but-*`. Bỏ các ảnh cận tay Bút của thế cũ.

## Tiêu chí hoàn thành

- [ ] Đặt cạnh ảnh mẫu: cùng hướng cán, cùng chỗ nắm giữa cán, tay buông thả lỏng.
- [ ] Đủ năm ngón, ngón ôm vòng, không khe hở giữa ngón và cán, không vệt hồng. Che bút đi thì tay vẫn như đang cầm cán, không phải nắm đấm.
- [ ] Cán đi sau cẳng tay liền một đường: đoạn trên và đoạn dưới bàn tay thẳng hàng, rộng bằng nhau.
- [ ] Cổ tay liền vào vòng bạc, ống tay rộng Bạch Vân Bào và hộ uyển Tử Vân Bào, không đường cắt ngang, không hở lớp lót.
- [ ] Bút cùng hình, cỡ, góc và điểm nắm trên ba áo. Sai tối đa 2 px so với bảng.
- [ ] Đầu lông trắng tách khỏi vạt áo trắng của Bạch Vân Bào ở 90 px trên cát và đá.
- [ ] Đuôi bút không chạm mặt và tóc, ngòi không chạm giày.
- [ ] Bảy thế còn lại và thân nền trùng từng byte bản trước.
- [ ] Có ảnh mẫu, bản cũ và bản mới cạnh nhau; ba áo cạnh nhau; cận tay 7 lần trên hai nền; lớp tay riêng; 90 px trên cát và đá; prompt đã dùng.

Xong thì giao Claude kiểm.

## Còn chờ và chưa kiểm

- Cung, Quạt trên Bạch Vân Bào và Tử Vân Bào, cùng ba hướng đi mới của nam B5, đã mời duyệt ở [bản 263](../lich-su/263-claude-duyet-hai-ao-va-bon-huong.md) và **chưa được trả lời**. Đừng coi là đã duyệt.
- Tay trái giữ nguyên. Chủ dự án chỉ nói dáng cầm bút, nên thế bắt quyết trong ảnh mẫu không làm lượt này.
- Bút dài và nắm giữa cán nên thế Bút của B5 và V4 không còn khớp. Đợi chủ dự án duyệt thế này trên B6 rồi mới sửa theo.
- Chưa kiểm thở, đi, đánh khi cầm vũ khí; góc khác; bóng; thú cưỡi; trong game. Khi đi, bút bắt chéo trước hai chân nên phải xem lại chỗ che gối.
- Việc dọn trước khi "merge V4" và các mục khác ở [bản 263](../lich-su/263-claude-duyet-hai-ao-va-bon-huong.md#sau-khi-bạn-trả-lời) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b6-but-29-phac` và [toàn bộ danh sách bản 263](../lich-su/263-claude-duyet-hai-ao-va-bon-huong.md#không-được-ghi-đè). Không tự duyệt. Không commit hay `ship` hình V4 khi chưa có lệnh "merge V4".
