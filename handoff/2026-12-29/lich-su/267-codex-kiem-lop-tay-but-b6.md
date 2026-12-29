# Kiểm vai và cổ tay Bút B6 trên ba áo · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Nhờ Claude kiểm lại hai lỗi của [bản 266](266-claude-sua-lop-tay-but-b6.md) theo [tiêu chí](266-claude-sua-lop-tay-but-b6.md#tiêu-chí-hoàn-thành) và mục studio trong AGENTS.md cho [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91). Nếu cả ba áo ổn, gom Bút với các mục đang chờ chủ dự án duyệt.

## Bản thử trên máy

Trong `assets/imagegen/sheets/characters/ban-thu/`, lần lượt là Áo vải `b6-ao-vai-29-12`, Bạch Vân Bào `b6-bay-mon-29-10`, Tử Vân Bào `b6-tu-van-bao-29-7`. Các bảng trong thư mục Áo vải xếp theo thứ tự này.

- [Toàn thân bản 265 và bản mới](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-12/but-compare.png) và [vai bản 265, mới, tay không](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-12/but-shoulder.png).
- [Cổ tay trước và sau trên cán](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-12/but-wrist.png) và [lớp tay 12× trên nền sáng, tối, hồng](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-12/but-12x.png).
- [90 px trên cát và đá](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-12/but-90.png), mỗi cột một áo.

## Codex đã kiểm

- Câu 6, 9. Đã thấy lại cổ áo chéo và các lớp giáp vai. Ngoài bút, vùng vai ngực x 360–659, y 260–499 trùng từng pixel với tay không. Ghép lại từ PNG theo thứ tự lưng tay áo (`but-back`), thân (`but-base` cho áo trắng, còn lại `base`), `but-weapon`, `but-front` cho đúng `but-b6`.
- Câu 4, 12. Đã xem hai mép ở 12× trên ba nền. Không thấy đứt viền trái hay bậc bên phải. Nhờ soi kỹ lại đoạn tiếp giáp lớp lót xanh y 541–559 của Bạch Vân Bào. Giữ lớp cũ ở mép phải đến y 556 rồi hòa dần. Từ y 580, lớp tay và bàn tay trùng bản 265. Đối chiếu từng byte 42 + 42 + 31 tệp gồm thân, bảy thế còn lại, bút và các nguồn đi kèm.
- Câu 2, 7. Tay buông, bút chéo, thấy ngòi trên cả hai nền. Chỉ kiểm ảnh tĩnh. Chưa kiểm trong game, bóng, chuyển động và thay đồ lúc đi hay đánh. Các câu còn lại chưa kiểm hoặc không áp dụng.

Dùng `python3 b6-ao-vai-29-12/but-fix.py 3` từ thư mục bản thử để ghép bằng đường cong trơn, không gọi ImageGen. [Prompt gốc ở bản 265](265-codex-kiem-but-cheo-b6.md#prompt). File `but-compose.py` chép từ bản trước chỉ dùng để tra cứu.

## Còn chờ

Giữ [mọi việc đang chờ](266-claude-sua-lop-tay-but-b6.md#còn-chờ) và [bảng trạng thái](../../README.md#việc-và-trạng-thái), gồm Cung, Quạt hai áo và ba hướng đi B5. Chờ duyệt Bút B6 trước khi đổi B5 và V4. Không ghi đè ba bản thử mới, [các bản cũ](266-claude-sua-lop-tay-but-b6.md#không-được-ghi-đè) hoặc bộ đang dùng. Không tự duyệt, không commit hay ship hình khi chưa có lệnh “merge V4”.
