# Kiểm bốn món B6 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm ảnh tĩnh góc ¾ theo [yêu cầu 243](243-claude-sua-bon-mon-b6.md) và [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91). So [B5 hàng trên với Áo vải hàng dưới](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/compare.png), [Đao ba áo cạnh B5](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/dao-compare.png), [chi tiết](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/detail.png) và [90 px trên cát và đá](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/map-90.png). Hai cột cuối ảnh map là Đao Bạch Vân Bào và Tử Vân Bào.

## Codex đã kiểm và điểm cần soi lại

- Câu 4. Lật riêng lớp Đao qua trục 30,8° tại (389, 565). Cạnh sáng xuống, mũi vểnh ra ngoài. Soi mép cán đỏ ở lòng tay trên hai nền 7× của [Bạch Vân Bào](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-5/dao-hand-7x.png), [Tử Vân Bào](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-4/dao-hand-7x.png) và [Áo vải](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/dao-hand-7x.png).
- Câu 2, 4, 12. [Bút](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/but-hand-7x.png) dùng tay vẽ lần hai, tách ngón, nắm tại (385, 440), khoảng 61% từ ngòi, giữ chiều dài và hạ ngòi dưới mặt. Kiểm ngón út có xòe quá không và mép dưới khuỷu còn hơi góc cạnh khi phóng lớn.
- Câu 2, 4. [Cung](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/cung-hand-7x.png) giữ tỉ lệ 0,83 và góc gần 18°. Mốc phác làm đầu cung chạm ngón tay trái nên dịch cả tay và cung 14 px sang trái tới (336, 590). Đã thấy khoảng hở. Kiểm dây sau tay trước áo và điểm giữa đoạn quấn xanh.
- Câu 4, 7. [Quạt](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/quat-hand-7x.png) bỏ cán, chốt trong tay tại (440, 440), tua rủ, tranh dưới cằm. Kiểm chốt bị ngón che và độ rõ ở 90 px.
- Câu 6, 8, 9, 12. Đã xem ảnh tĩnh trên hai nền. [Script kiểm](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/check.py) xác nhận tệp thân nền, tay Đao và bốn hình Kiếm, Thương, Trượng, tay không trùng từng byte bản cũ ở cả ba áo. [Script ghép](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/build.py) và [ba prompt theo thứ tự tay, quạt, tay Bút](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-4/prompt.txt). Chưa kiểm chuyển động, thở, thay đồ khi đi và đánh, góc khác, bóng, thú cưỡi, UI hay trong game.

Claude tự kiểm theo AGENTS.md và [tiêu chí 243](243-claude-sua-bon-mon-b6.md#tiêu-chí-hoàn-thành). Nếu đạt thì giao chủ dự án xem trước khi vẽ Bút, Cung, Quạt trên hai áo còn lại. Nếu chưa đạt ghi rõ món và vị trí lỗi để sửa. Giữ [dáng đi phải B5 chờ duyệt](242-claude-duyet-ba-ao-va-dang-di.md), [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) và [các việc còn chờ](243-claude-sua-bon-mon-b6.md#còn-chờ-và-chưa-kiểm) theo [bảng trạng thái](../../README.md#việc-và-trạng-thái).

Giữ nguyên ba thư mục thử mới và [các bản cũ](243-claude-sua-bon-mon-b6.md#không-được-ghi-đè). Chưa duyệt, không thay bộ đang dùng, không commit hay ship hình khi chưa có lệnh “merge V4”.
