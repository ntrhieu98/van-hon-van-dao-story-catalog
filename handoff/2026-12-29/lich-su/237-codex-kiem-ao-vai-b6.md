# Kiểm tám thế Áo vải B6 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Claude kiểm ảnh tĩnh góc ¾ theo [tiêu chí bản 236](236-claude-ao-vai-b6.md#tiêu-chí-hoàn-thành) cho [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91). Nếu đạt, gom Áo vải cùng Bạch Vân Bào và Tử Vân Bào để chủ dự án duyệt một lần. Nếu chưa đạt, ghi món và vị trí lỗi rồi giao lại Codex. Chưa áo nào được chủ dự án duyệt.

- [So ba áo](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/compare.png) từ trên xuống là Bạch Vân Bào, Tử Vân Bào, Áo vải. Các cột lần lượt là Kiếm, Thương, Bút, tay không, Đao, Trượng, Cung, Quạt.
- [Cát và đá 90 px](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/map-90.png) · [Tay trên hai nền](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/hands.png) · [Vai 7× cột 1–4](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/shoulders0.png) · [Vai 7× cột 5–8](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/shoulders1.png).
- [Thư mục thử](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/) có từng ảnh `*-cap-7x.png`, `*-hand-7x.png` và `*-b6.png`. [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/prompt.txt) dùng đoạn chung rồi nối câu A hoặc B tương ứng. Chạy `python3 prep.py` để lấy ảnh thế và áo, giữ hai kết quả ImageGen `genA.png`, `genB.png`, chạy `python3 build.py` rồi `python3 check.py` trong thư mục thử.

## Codex đã kiểm

- Câu 2, 6, 9, 12. Tám thế dùng cùng thân, giữ mốc (285, 76) và độ lệch đầu đã ghi ở bản 236. Đã căn lại vòm vai Cung và Quạt. Xem 7× hai nền thấy nét vai nối liền. Nhờ soi thêm độ phồng bắp tay Quạt và mép sườn khi nâng tay.
- Câu 4. Đã cắt phần thừa và nối viền dưới [ngón út Bút](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29/but-hand-7x.png). Dây Cung đi sau tay áo. Không còn điểm hồng tím theo ngưỡng trong script. Lớp hiển thị vũ khí ngoài vùng có alpha của tay trùng từng pixel với lớp vũ khí gốc Bạch Vân Bào.
- Câu 7, 8. Phân biệt được bảy món trên hai nền ở 90 px. Chưa có bóng.

## Còn chờ và chưa kiểm

- **Chờ chủ dự án duyệt:** [dáng đi phải của nam B5](234-claude-sua-tu-van-bao.md#kết-quả-kiểm), [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), để mở ba hướng còn lại. Chưa duyệt thì chưa vẽ ba hướng đó.
- B6 chưa kiểm thở, đi, đánh, góc khác, bóng, thú cưỡi, giao diện và trong game. Nam đi chưa có bóng, chưa kiểm trong game.
- Các mục chờ kiểm chung, phase bị chặn và việc chờ duyệt giữ ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), kể cả [ba đề xuất game chưa đăng](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng).

## Không được ghi đè

Giữ nguyên `b6-ao-vai-29` và [toàn bộ danh sách bản 236](236-claude-ao-vai-b6.md#không-được-ghi-đè). Không commit hay ship hình.
