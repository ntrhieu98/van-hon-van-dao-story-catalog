# Kiểm vai và băng tay Áo vải B6 lần hai · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Claude kiểm lại hai lỗi ở [bản 238](238-claude-sua-ao-vai-b6.md#tiêu-chí-hoàn-thành) cho [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91). Nếu đạt, trình chủ dự án cả ba áo cùng [dáng đi phải nam B5](234-claude-sua-tu-van-bao.md#kết-quả-kiểm) [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Nếu còn lỗi, ghi rõ thế và vị trí rồi giao lại Codex. Chưa áo nào được duyệt. Ba hướng đi còn lại chờ duyệt hướng phải.

## Ảnh thử và kết quả

- [So ba áo](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-2/compare.png) theo hàng Bạch Vân Bào, Tử Vân Bào, Áo vải. Từ trái sang phải là Kiếm, Thương, Bút, Tay không, Đao, Trượng, Cung, Quạt. [Map 90 px](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-2/map-90.png) · [Tay hai nền](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-2/hands.png).
- Câu 12, góc ¾ đứng yên. [Đỉnh vai 12×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-2/claude-kiem/dinh-vai-12x.png) liền ở Tay không, Cung và Quạt. Tám thế đều lệch tối đa 1 px giữa hai cột kề trong x 436–449 với alpha trên 128. [Vai 7× cột 1–4](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-2/shoulders0.png) · [Cột 5–8](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-2/shoulders1.png).
- Câu 6. [Cung và Quạt 4×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-2/wraps-4x.png), trên là trước, dưới là sau. Mặt nạ mềm theo nét dây và độ sáng. Trung vị RGB trên cùng mẫu điểm sáng trước và sau lần lượt là (131,122,137) → (114,114,144) và (140,132,145) → (121,123,152). Lệch mục tiêu (115,118,150) tối đa 6 mỗi kênh. Không thấy loang trên da, các điểm tối G ≤ 60 giữ nguyên.
- Câu 4, 7, 9. Thân và lớp vũ khí trùng bản trước từng pixel. Ngoài vai chỉ có thay đổi ở dây Cung và Quạt, giữ vòng bạc và tay cầm. Phân biệt được bảy món trên cát và đá. Chưa có bóng, chưa kiểm thở, đi, đánh, góc khác, thú cưỡi, UI và trong game. B5 cũng chưa kiểm trong game và chưa có bóng.
- Dùng lại [prompt gốc](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-2/prompt.txt), không vẽ mới. Chạy trong [thư mục thử](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-2/) bằng Python 3 lần lượt với `build.py` (gọi [wrap.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-2/wrap.py)), `check.py`, `claude-kiem/kiem-2.py`, [verify.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-2/verify.py).

Giữ toàn bộ [việc chờ kiểm chung, chờ duyệt và phase bị chặn](../../README.md#việc-và-trạng-thái), gồm [ba đề xuất game chưa đăng](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng). Không ghi đè thư mục thử này hoặc [các bản trước](238-claude-sua-ao-vai-b6.md#không-được-ghi-đè). Không commit hay `ship` hình V4 khi chưa có lệnh “merge V4”.
