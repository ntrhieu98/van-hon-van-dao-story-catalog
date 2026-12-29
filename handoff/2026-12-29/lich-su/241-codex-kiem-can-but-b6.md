# Kiểm cán Bút B6 và tổng hợp ba áo · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm lại [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91) theo [bản 240](240-claude-sua-can-but-b6.md#tiêu-chí-hoàn-thành). Nếu đạt, trình chủ dự án duyệt một lần [ba áo B6](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-3/compare.png) và [dáng đi phải nam B5](234-claude-sua-tu-van-bao.md#kết-quả-kiểm) của [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Chưa mở ba hướng đi còn lại.

## Kết quả Codex kiểm ở góc ¾ đứng yên

- Câu 4, 12. [Bút phóng 7 lần](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-3/but-7x.png), trái Tử Vân Bào, phải Áo vải. Trên nền sáng và tối, cán ra đều dưới ngón út, còn viền tối, không thấy nấc, mẩu nâu hay khe sáng ở hộ uyển. Hai cột khớp từng pixel với phần sau sửa của mẫu Claude. Giữ nguyên ảnh vũ khí, góc, chiều dài và điểm nắm.
- Câu 6, 9. [Kiểm bằng script](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-3/verify.py) từ thư mục Áo vải. Nền nhân vật và cả ba lớp arm, visible, b6 của bảy thế khác mỗi áo trùng từng pixel bản -2. Ảnh ghép Bút chỉ đổi 230 pixel ở Tử Vân Bào và 367 pixel ở Áo vải quanh tay.
- Câu 7, 8. Trên cát và đá ở 90 px vẫn thấy rõ thế cầm. Chưa có bóng. Xem Tử Vân Bào [tay](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-3/hands.png) · [map](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-3/map-90.png) và Áo vải [tay](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-3/hands.png) · [map](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-3/map-90.png).
- Chỉ sửa script ghép lớp theo bản 240, không dùng prompt mới. Xem [script Tử Vân Bào](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-3/build.py) và [script Áo vải](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-3/build.py).

Giữ toàn bộ [việc chờ và phần chưa kiểm](240-claude-sua-can-but-b6.md#còn-chờ-và-chưa-kiểm), gồm chuyển động, thay đồ khi đi và đánh, kiểm trong game và các mục chờ kiểm chung. Giữ nguyên hai thư mục -3 và [các bản được bảo vệ](240-claude-sua-can-but-b6.md#không-được-ghi-đè). Chưa có duyệt, không thay bộ đang dùng hay ship hình V4 trước lệnh “merge V4”.
