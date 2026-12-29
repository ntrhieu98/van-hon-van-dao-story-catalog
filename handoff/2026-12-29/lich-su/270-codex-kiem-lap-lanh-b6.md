# Kiểm bảy vũ khí Áo vải B6 29-13 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91) theo [yêu cầu 269](269-claude-but-dung-huong-va-lap-lanh.md#tiêu-chí-hoàn-thành) và mục studio trong AGENTS.md. Nếu đạt, giao Codex làm Bạch Vân Bào và Tử Vân Bào. Nếu chưa đạt, ghi rõ món, khung và lỗi cần sửa.

## Bản thử trên máy

[Bút cạnh mẫu đã lật](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-13/mau-but.png) · [Bảy món cũ trên, mới dưới](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-13/bay-mon.png) · [Tay 7× hai nền](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-13/tay-7x.png)

| Cát và đá | Tốc độ thật | Chậm ¼ |
|---|---|---|
| 90 px | [80 ms](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-13/lap-lanh-90.gif) | [320 ms](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-13/lap-lanh-90-cham.gif) |
| Phóng 3× | [80 ms](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-13/lap-lanh-3x.gif) | [320 ms](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-13/lap-lanh-3x-cham.gif) |

Thứ tự Bút, Kiếm, Đao, Thương, Trượng, Cung, Quạt. Trong [thư mục thử](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-13/), ghép back → base → weapon → front ra b6. Lớp riêng ở `lap-lanh/<món>/01.png` đến `16.png`, bản vẽ sao ở cỡ thật trong `lap-lanh-90/`. Dùng các lớp ngay thư mục chính. Không dùng ảnh trung gian trong thư mục con của từng món.

## Codex đã kiểm

- Bút 690 px nghiêng 31°, ngòi xuống trái, điểm nắm 0,51 tại (638,718) trên khung mới. Đã lật tay, chỉnh sáng và cho đầu ngón khuất sau cán. Tay buông cũ tách thành `but-loose.png`, có khoảng trong suốt giữa tay và vạt áo gốc. Tay phía đối diện dùng tay không. Nhờ soi kỹ ngón út khuất và nếp cổ tay, nhất là khi phóng lớn.
- Sáu món phóng 1,15. Đao cùng tay xoay 6°, Cung xoay 9° quanh tay để tránh tay buông, hai đầu cách điểm nắm chênh 0,34%. Thương và Trượng nâng 105 và 23 px. Mũi và đuôi nằm trong khung, trên đế giày. Đã soi cận tay, đối chiếu phần người hiển thị ngoài vùng thay tay và vũ khí với 29-12 dịch xuống 120 px.
- [Kiểm bằng script](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-13/check.py) khớp từng pixel bảy ảnh ghép, 112 khung hiệu ứng mỗi cỡ, trắng tinh dưới 15%, bốn GIF đủ 16 khung và đúng thời lượng. Đã xem khung tĩnh trên map, gồm đoạn nối 16 → 1. Nhờ Claude xem chuyển động liên tục ở hai tốc độ, nhất là sao trên cát, độ sáng Quạt sát cằm và đầu Cung bên tay buông. Chưa kiểm trong game, nhịp thở, đi, đánh, thay đồ, che gối, bóng hoặc hướng khác.
- Không có prompt mới. Dùng lại nguồn theo [bản 269](269-claude-but-dung-huong-va-lap-lanh.md), ghép bằng `brush.py`, `poles.py`, `sword.py` và script trong ba thư mục `*-work`. Chạy `proof.py` để gom lớp, `fx.py` để tạo hiệu ứng rồi `proof.py` lần nữa để xuất GIF.

## Còn chờ

Giữ [các việc dang dở và giới hạn ghi đè](269-claude-but-dung-huong-va-lap-lanh.md#còn-chờ) cùng [bảng trạng thái](../../README.md#việc-và-trạng-thái). Ba hướng đi B5 còn chờ duyệt. Chờ duyệt B6 mới đổi B5 và V4. Không ghi đè 29-12, 29-13, các bản phác hay bộ đang dùng. Không tự duyệt, commit hoặc ship hình khi chưa có lệnh “merge V4”.
