# Phase 1C · Vẽ lại bàn tay nắm Kiếm cho khớp cán · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án xem [thế cầm mới](../lich-su/149-claude-duyet-lai-ghep-vu-khi.md): "Ổn hơn rồi, nhưng khớp tay cầm vũ khí cho đúng nhé, ví dụ tay cầm vũ khí vẽ lại cho chính xác". Vậy **giữ thế cầm mới, vẽ lại bàn tay**. Lượt này chỉ làm **Kiếm, hướng phải và xuống: 2 bàn tay**. Claude kiểm đạt rồi mới vẽ bốn nhóm còn lại. Issue: [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74).

## Sai ở đâu

[Bảy món phóng to](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/claude-kiem/tay-hien-tai.png): cả ba kiểu tay đều là nắm đấm rỗng, vẽ khi chưa có vũ khí, rồi vũ khí lót phía sau. Không thấy cán đi vào và đi ra khỏi lòng tay.

[Tay Đạo Ảnh trong catalog](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/claude-kiem/tay-dao-anh.png), hình 1 và 4 là mẫu cho Kiếm: cán xuyên qua nắm tay, ló ra ở phía ngón cái và ngón trỏ, chắn kiếm nằm ngay cạnh, đuôi chuôi ló phía ngón út.

## Bàn tay phải thế nào

[Hình hướng dẫn](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/claude-kiem/huong-dan-tay-kiem.png), dựng bằng [script](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/claude-kiem/huong-dan-tay-kiem.py). Khung vàng là vùng nắm tay phải lấp đầy, cạnh đỏ là phía ngón cái, đường cam là cẳng tay. Số đo trên khung 360.

| Mục | Hướng phải | Hướng xuống |
|---|---|---|
| Tâm nắm tay | (160, 203) | (143, 203) |
| Góc kiếm | 142, được giảm tới 132 nếu cổ tay trông bị bẻ | −160, lật, được chỉnh 6 độ |
| Tỉ lệ ảnh kiếm | ngang 0,85, dọc 1 | ngang 0,85, dọc 0,85 |
| Điểm nắm trên ảnh kiếm | (0,5, 0,81) | (0,5, 0,81) |
| Nhìn thấy | Mu bàn tay; bốn ngón ôm vòng qua cán; ngón cái khép ở phía trước, cạnh chắn kiếm | Phía ngón cái và ngón trỏ quay về người xem, cán chui ra từ vòng ngón đó; chắn kiếm ở trước nắm tay |
| Bị che | Đoạn cán trong lòng tay. Đuôi chuôi khuất sau cổ tay hoặc tay áo thì để khuất | Như bên trái |

- Bề ngang nắm tay đo dọc theo cán khoảng 26 px, vừa đoạn cán từ chắn đến đuôi. Khe giữa ngón trỏ và chắn kiếm tối đa 3 px.
- Trục nắm tay trùng trục cán: hàng khớp ngón chạy song song với cán, không lệch quá 10 độ.
- Cổ tay nghiêng nhẹ về phía ngón út, thả lỏng, không siết đấm.

## Cách làm

1. **Vẽ tay cùng với kiếm, không vẽ tay rỗng.** Ghép sẵn thân và kiếm theo hình hướng dẫn, bỏ các đường màu, làm ảnh 1. Ảnh 2 là hình hướng dẫn. Ảnh 3 là tay Đạo Ảnh.
2. Lấy từ ảnh vẽ đúng phần tay phải và tay áo. Thân, mặt, tóc và kiếm vẫn dùng lớp gốc.
3. Tách thành ba lớp: **tay sau** (lòng bàn tay và phần ngón nằm sau cán), **tay trước** (ngón và mu bàn tay nằm trước cán), **tay áo**. Thứ tự: thân, tay sau, kiếm, tay trước, tay áo. Thêm bóng mảnh ở chỗ ngón chạm cán, đặt trong lớp tay trước.
4. Ghép Kiếm và Đao vào cùng bàn tay, áp nhịp thở của `v4-nam-cam-2/` cho 8 khung. Hướng trái lật cả khung.

```text
Image 1 = locked character with the sword already in place. Image 2 = grip guide: the yellow box is the zone the fist fills, the red edge is the thumb and index side, the orange line is the forearm. Image 3 = how a hand holds a hilt in this game.
Repaint ONLY his right hand, wrist and sleeve so the hand truly grips the hilt of the sword in image 1. The hilt passes THROUGH the closed hand: it leaves on the thumb and index side right next to the guard, and the pommel is on the little-finger side. Four fingers wrap around the hilt, knuckles in a row parallel to the hilt, thumb closing over the index finger. Relaxed wrist tilted slightly toward the little finger, weight of the blade felt in the hand. Thin soft contact shadow where the fingers touch the hilt.
[VIEW: right = we see the back of the hand, thumb side toward the front | down = we see the thumb and index side, the hilt comes out of that ring toward the viewer, guard in front of the fist]
Exactly one right hand with four fingers and one thumb; the left arm stays behind the back. Do not move, resize or redraw the sword, body, face, hair or robe. Same skin color, line weight, light and canvas. Not an empty fist beside a weapon, no weapon glued behind the hand, no gap between hand and guard.
Uniform solid #FF00FF background.
```

Lưu `assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/`, cùng cấu trúc với `v4-nam-cam-2/`.

## Tiêu chí hoàn thành

- [ ] Phóng 6 lần, cả hai hướng: cán đi xuyên qua lòng tay, đếm đủ bốn ngón và một ngón cái, hoặc ngón bị che đúng chỗ.
- [ ] Khe tới chắn kiếm tối đa 3 px, trục nắm tay lệch cán tối đa 10 độ.
- [ ] Đặt cạnh Đạo Ảnh hình 1 và 4: cùng một kiểu nắm.
- [ ] Đao dùng chung bàn tay này mà vẫn khít.
- [ ] Kiếm và Đao × ba hướng × 8 khung: vũ khí lệch tối đa 1 px so với tay, mũi không quá y 318, không hở vai, không còn dấu tay cũ.
- [ ] Màu da, nét khớp thế đứng đã duyệt, mọi khung `ok` với [script nét màu](../do-net-mau.py).
- [ ] Kèm ảnh phóng to hai bàn tay cạnh bản cũ, GIF quay người ở cỡ trong game (thường và chậm ¼), `vi-tri.csv` có tỉ lệ ngang và dọc riêng, prompt đã dùng.

Tự xem trước khi giao: tay vẫn là nắm đấm cạnh cán thì vẽ lại, đừng ghép.

## Bốn nhóm còn lại, chưa vẽ ở lượt này

Góc và điểm nắm theo [bản 149](../lich-su/149-claude-duyet-lai-ghep-vu-khi.md#số-của-thế-mới).

| Nhóm | Lỗi thấy khi phóng to | Bàn tay phải thế nào |
|---|---|---|
| Thương, Trượng | Hướng xuống: đoạn cán dưới nắm tay khuất sau tay áo. Hướng ngang: gần đúng, thiếu bóng tiếp xúc | Cán đi giữa nắm tay, đoạn dưới nằm trước tay áo |
| Cung | Tay đặt lên hoa văn, thanh ngang và dây đâm vào cẳng tay | Nắm đúng tay cầm ở giữa cung, dây không chạm tay |
| Bút | Cán nằm chéo 40 độ trong nắm đấm dựng thẳng | Ngón cái, trỏ và giữa giữ cán, hai ngón kia đỡ nhẹ |
| Quạt | Nắm đấm đè lên gốc nan | Kẹp gốc quạt giữa ngón cái và các ngón, nan xòe ra khỏi tay |

## Đã kiểm và chưa kiểm

- Đã xem 14 bàn tay (bảy món, hai hướng) ở khung 0, phóng to, cạnh sáu bàn tay Đạo Ảnh. Đã đo cán của bảy món trên ảnh gốc.
- Chưa có bàn tay mới nào, chưa chạy trong game ([game #319](https://github.com/giathanh/van-hon-van-dao/issues/319) chờ phase này).
- Chủ dự án **chưa trả lời** có vẽ lại vũ khí ngay không, nên vẫn dùng vũ khí cũ và để việc đó ở Phase 10. Khi vẽ lại, cán phải giữ độ dày, độ dài và điểm nắm ở trên để bàn tay này vẫn khớp.

## Xong thì giao lại

Giao **Claude** kiểm hai bàn tay. Phase 2 vẫn đóng, việc khác giữ theo [bảng trạng thái](../../README.md). Chưa thay hay `ship` hình khi chưa có lệnh "merge V4".

**Lưu ý:** `dung/fit.py` và `the-moi.py` tự ghi ảnh khi chạy. Chép sang `v4-nam-cam-3/` rồi mới chạy.

## Không được ghi đè

`v4-nam-cam-1/`, `v4-nam-cam-2/`, `v4-nam-the-dung-5/`, `v4-nam-the-dung-5-trang-bi/`, `v4-nam-mem-3/`, `v4-nam-mem-4/`, mọi bản thử cũ, bộ V3, atlas, gói đã phát hành, repo game.
