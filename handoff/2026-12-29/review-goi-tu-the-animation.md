# Studio review: gói tư thế và animation 2.5D

Claude xem ngày 29/12/2026, theo yêu cầu của chủ dự án. Gói nằm ở `tien_hiep_2_5d_tu_the_den_animation_pack/` trên máy chủ dự án, 21 ảnh và 3 tệp cấu hình. Đây là tài liệu tham khảo: chưa duyệt hình nào, chưa đổi gì trong game.

**Chủ dự án chốt cùng ngày:** "OK theo recommend nhé, cả phần màu sắc luôn nhé". Đòn thường 420 ms; [bảng màu](../../assets/imagegen/mau/bang-mau.md#đã-chốt) theo đề xuất; Đao hạ thấp khi đi và đánh, vác vai khi đứng nghỉ. Khung xương ở [Ra đòn và vận công](../../assets/imagegen/mau/README.md#ra-đòn-và-vận-công), việc vẽ ở [đòn Kiếm và Thương](ra-don-kiem-thuong.md). Issue cho game: [nhịp đòn #367](https://github.com/giathanh/van-hon-van-dao/issues/367), [khói tối #368](https://github.com/giathanh/van-hon-van-dao/issues/368), [Đao vác vai #369](https://github.com/giathanh/van-hon-van-dao/issues/369).

**Kết luận: dùng tốt làm mẫu dáng và nhịp ba pha. Chưa dùng được làm sprite, và chưa chép thẳng cấu hình vào game.** Mỗi động tác mới có một hình, ảnh nền đặc, có chữ, bệ đứng và dấu ngôi sao ở góc.

## Lấy được gì

| Phần | Dùng cho |
|---|---|
| Tư thế đứng nghỉ của năm vũ khí | Đứng nghỉ. Kiếm chống tay hông và Đao vác vai có thần thái rõ hơn đứng thẳng |
| Sáu trạng thái của Kiếm | Dáng ngồi thiền, chạy, lướt, trúng đòn, gục |
| Ba pha đánh của sáu vũ khí | Hình khóa cho khung xương ra đòn, sau khi sửa các lỗi dưới đây |
| Ảnh cầm Bút | Trùng ảnh mẫu Bút chủ dự án đã gửi. Khung `cam-but` đúng tay, đúng hướng, nắm giữa cán |
| Kiếm Tiên mặt sau | Tóc, áo, đai nhìn từ sau. Tay không cầm gì nên chưa xác nhận được thế cầm từ sau |
| Tách sprite, hiệu ứng, âm thanh và lúc trúng đòn thành sự kiện riêng | Giữ. Đúng hướng hiệu ứng tách lớp của dự án |

Sáu sheet năm góc trong gói trùng với sáu sheet đã đo ở [Thế cầm vũ khí](../../assets/imagegen/mau/README.md#thế-cầm-vũ-khí).

## Phải sửa trước khi vẽ theo

| Mức | Chỗ | Vấn đề | Sửa |
|---|---|---|---|
| Nặng | Trượng, lấy đà | Giống hệt dáng đứng nghỉ. 280 ms mà không thấy sắp đánh | Hạ gối, kéo trượng ra sau hông, vai xoay |
| Nặng | Thương, ra đòn | Đâm bằng một tay, tay kia nắm đấm. Tay nắm trượt lên gần mũi | Hai tay: tay sau đẩy ở chuôi, tay trước dẫn ở giữa cán |
| Nặng | Thương và Trượng | Độ dài trên ảnh lệch giữa các pha: Thương 320 đến 410 px, Trượng 323 đến 415 px. Một phần có thể do phối cảnh | Lấy độ dài và chỗ nắm từ `the-cam-3d.csv` |
| Nặng | Cả sáu, ba pha đánh | Hai bàn chân gần như đứng nguyên một chỗ, đòn thiếu lực | Lấy đà dồn chân sau, ra đòn bước hoặc dồn chân trước, thu thì kéo về |
| Vừa | Vận công của Kiếm, Đao, Trượng, Thương | Gần như đứng nghỉ cộng vòng sáng, tắt hiệu ứng thì không biết đang làm gì | Mỗi hệ một dáng riêng, đọc được khi chưa có hiệu ứng |
| Vừa | Cung, thu thế | Nửa dưới cây cung biến mất | Vẽ đủ hai cánh, phần sau người vẫn phải ló ra |
| Vừa | Kiếm, ra đòn | Vệt sáng không bám mũi kiếm, mũi đâm xuyên ra ngoài vệt | Cung vệt đi qua đúng đường mũi kiếm |
| Vừa | Kiếm, sáu trạng thái | Ngồi thiền và trúng đòn có giáp vai, các hình khác không | Một bộ áo cho mọi trạng thái |
| Nhẹ | Thương, vận công | Có thêm một mũi nhọn mọc sau đầu | Bỏ |
| Nhẹ | Điểm phát hiệu ứng | Vòng đánh dấu của Thương nằm ở tua, của Trượng và Quạt nằm cạnh món | Đặt đúng mũi thương, viên ngọc, mép quạt |

## Cấu hình so với game

Đọc nhánh `main` của repo game ngày 29/12/2026.

**1. Đòn thường quá dài.** Game cho đánh lại sau 450 ms, hoạt ảnh đánh dài 360 ms, hiệu ứng phát ở 90 ms. Cả sáu đòn trong gói dài 500 đến 700 ms, nên đòn sau sẽ cắt ngang đòn trước. Hai cách:

- **Khuyên dùng:** co về khoảng 420 ms, giữ tỉ lệ ba pha. Không đụng cân bằng. Nhịp dài trong gói để dành cho chiêu Q, W, R.
- Cho mỗi vũ khí một hồi chiêu riêng. Đúng chất nặng nhẹ hơn nhưng phải cân bằng lại sát thương.

| Vũ khí | Trong gói: lấy đà / ra đòn / thu | Đề xuất thử: lấy đà / ra đòn / thu |
|---|---|---|
| Kiếm | 120 / 100 / 280 | 100 / 85 / 235 |
| Đao | 240 / 120 / 320 | 150 / 75 / 195 |
| Cung | 240 / 60 / 300 | 170 / 40 / 210 |
| Trượng | 280 / 140 / 280 | 170 / 85 / 165 |
| Quạt | 100 / 150 / 250 | 85 / 125 / 210 |
| Thương | 150 / 120 / 330 | 105 / 85 / 230 |

Số đề xuất là phép co, chưa thử trong game. Game đang dùng chung một mốc phát 90 ms, muốn mốc riêng từng vũ khí thì phải sửa code.

**2. Màu lệch hệ.** Trong game: Kiếm, Trượng là băng; Đao, Quyền là hỏa; Cung, Quạt là mộc; Thương, Bút là lôi. Gói cho Trượng sét tím, Thương và Cung băng. Kiếm, Cung, Thương vì vậy cùng một màu `#5CE1FF`, nhìn xa không phân biệt được. Giữ hệ của game, theo [bảng màu đã chốt](../../assets/imagegen/mau/bang-mau.md#đã-chốt).

**3. Vòng đỏ dưới chân Đao khi vận công** dễ nhầm với vòng đỏ báo đòn của boss. Đổi hình hoặc màu.

**4. Thiếu phần:**

- Thiếu Bút và Quyền ở mọi bảng, thiếu Thương ở bảng đứng nghỉ.
- `facingAngles` không có hướng sau, trong khi game cần khi đi lên. `mirrorMode` là `false`, tức phải vẽ riêng cả trái lẫn phải. Dự án dùng trước, phải, sau rồi lật gương.
- `skill_cast` không có lúc trúng đòn. Có `comboWindow` nhưng chưa có `attack_2`, `attack_3`.
- Tên màu trong cấu hình (`sword_ice`, `blood_aura`…) không có trong `tien_nghich_palette.json`.
- 30 khung/giây không chia hết các mốc, ví dụ 120 ms là 3,6 khung. Ghi thời lượng từng khung bằng ms.

Phần 12 ô trang bị trong gói trùng với bản đang [chờ kiểm](lich-su/221-codex-trang-bi-12-o.md), không cần làm lại.

## Nên làm tiếp

1. Xong: chủ dự án chọn co về 420 ms.
2. Xong: Claude dựng khung xương ra đòn cho tám vũ khí: đứng nghỉ, lấy đà, ra đòn, thu, vận công. Dùng cùng cách một dáng 3D chiếu ra các góc, sửa sẵn các lỗi ở trên.
3. Codex vẽ thử **Kiếm và Thương** trước, hướng phải. Hai món này khác nhau nhất về cách cầm, đạt rồi mới làm sáu món còn lại.

## Đã kiểm và chưa kiểm

- Đã xem cả 21 ảnh, phóng to tay ở các pha nghi lỗi, thu dáng đánh về cỡ khoảng 90 px, đọc ba tệp cấu hình.
- Chưa kiểm: chuyển động thật, vì gói không có chuỗi khung; hình trên nền map, vì ảnh không có nền trong suốt; cấu hình chạy trong game.
