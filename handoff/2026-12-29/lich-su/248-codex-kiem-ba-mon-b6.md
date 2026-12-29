# Kiểm ba thế cầm Áo vải B6 bản 29-6 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm ảnh tĩnh góc ¾ cho [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91) theo [tiêu chí bản 247](247-claude-ghep-ba-mon-b6.md#tiêu-chí-hoàn-thành). Xem [lớp tay và hình ghép](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-6/layers.png), [vai 3× trên hai nền](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-6/shoulders-3x.png), [so với B5](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-6/compare.png) và [90 px trên cát và đá](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-6/map-90.png). Thứ tự từ trái sang phải là Đao, Bút, Cung, Quạt.

## Codex đã kiểm

- [Bút 7×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-6/but-hand-7x.png) đã dịch trái 18 px tới (335, 435). Thấy khuỷu và hai vòng bạc, ngòi cách tóc và mặt. Vai hết góc áo nhô, còn nét chéo ở đỉnh vai và một đầu viền nhỏ dưới ngón út sát cán. Soi lại câu 4, 9 và 12 ở hai chỗ này.
- [Cung 7×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-6/cung-hand-7x.png) có vai liền thân sau khi ghép vai tay không và trượt bắp tay ở cỡ 4×. Dây và thân cung giữ nguyên. Độ gồ viền phân vị 95 của Bút và Cung là 0,25 và 0,27 px, giới hạn 0,4 px.
- [Quạt 7×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-6/quat-hand-7x.png) dùng bàn tay thứ hai, vùng da rộng 50 px. Thấy ngón cái và vòng bạc trái, không thấy vòng thừa bên phải hay góc tay lộ dưới cổ tay. Bề rộng bắp tay tại hàng 340, 360, 380 là 74, 75, 75 px so với Đao 71, 73, 68 px, lệch tối đa 10,3%.
- Ba lớp tay riêng và ba ảnh ghép trùng RGBA với bản thử của Claude. Không thấy que hồng hoặc đốm rời. Đao, Kiếm, Thương, Trượng, tay không và lớp vũ khí Cung, Quạt trùng từng byte với 29-5.
- Không gọi ImageGen, không có prompt mới. Dùng [build.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-6/build.py), [check.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-6/check.py), [rough.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-6/rough.py) theo thứ tự trong thư mục thử. [Prompt nguồn bàn tay](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-5/new.txt) và [cánh tay](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-5/trace.txt).

## Việc tiếp theo

Claude kiểm theo danh sách studio. Nếu đạt, mời chủ dự án xem ba thế trên Áo vải cùng [dáng đi phải B5 đang chờ duyệt](242-claude-duyet-ba-ao-va-dang-di.md). Chờ ý kiến về thế cầm trước khi làm Bạch Vân Bào và Tử Vân Bào. Chưa mở ba hướng đi còn lại.

Chưa kiểm trong game, chuyển động, góc khác, bóng, thú cưỡi và giao diện. Giữ [các việc còn chờ, vệt sáng tay Đao và đề xuất game](247-claude-ghep-ba-mon-b6.md#còn-chờ-và-chưa-kiểm) cùng [bảng trạng thái](../../README.md#việc-và-trạng-thái). Không ghi đè bản 29-6 này hay [các bản được bảo lưu](247-claude-ghep-ba-mon-b6.md#không-được-ghi-đè). Không commit hoặc ship hình khi chưa có lệnh “merge V4”.
