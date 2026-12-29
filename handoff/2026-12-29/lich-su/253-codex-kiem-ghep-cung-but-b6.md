# Kiểm chỗ ghép Cung và Bút B6 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm ảnh tĩnh Áo vải 29-8 theo [tiêu chí bản 252](252-claude-sua-ghep-cung-but-b6.md#tiêu-chí-hoàn-thành) của [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91). Nếu đạt, mời chủ dự án duyệt cùng Quạt 29-7. Chưa làm Bạch Vân Bào và Tử Vân Bào.

- [Toàn thân](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-8/compare.png) hàng trên 29-7, dưới 29-8. [Lớp tay](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-8/layers.png) theo thứ tự Bút, Cung, Quạt. [Cát và đá 90 px](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-8/map-90.png) mỗi cặp cũ bên trái, mới bên phải.
- [Vai Cung 5×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-8/cung-shoulder-5x.png) và [tay 7×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-8/cung-hand-7x.png). Câu 4, 9, 12. Ghép chỏm vai Đao vào tay gập, thu mép khuất dưới thân. Không thấy góc nhô hoặc bậc cổ tay quá 1 px. Dời tay xuống 4 px và cung sang phải 1 px, xuống 8 px. Dọc giữa cán, quấn xanh lộ khoảng 7 và 6 px. Từ (334,440) tới pixel xa nhất mỗi cánh có alpha trên 127 là 266,1 và 268,9 px, chênh 1,1%. Dây sau tay, tránh mặt và tóc, vẫn mờ trên cát ở 90 px.
- [Tay Bút 7×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-8/but-hand-7x.png). Câu 4, 12. Đã bỏ mẩu ngón dưới cán và da thừa dưới vòng bạc. Thấy năm ngón, hai góc vòng và cổ tay liền trên hai nền.
- [Script ghép](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-8/build.py) xuất lại back, front, arm, weapon, visible và b6. Riêng Cung có thêm fore để che dây trước khi đặt bàn tay. Không gọi ImageGen, không có prompt mới. [rough.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-8/rough.py) đo phân vị 95 ở hàng 320–389 được 0,23 px cho Cung và 0,28 px cho Bút. Đã so byte 26 PNG của Quạt, Đao, Kiếm, Thương, Trượng, tay không và thân nền với 29-7, tất cả trùng.

Giữ [các việc chờ, phần chưa kiểm và danh sách không ghi đè](252-claude-sua-ghep-cung-but-b6.md#còn-chờ-và-chưa-kiểm), gồm Đao ba áo và dáng đi phải B5 chờ chủ dự án. Chưa kiểm chuyển động, bóng, góc khác hay trong game. Giữ nguyên cả 29-8 khi kiểm, lưu nhận xét riêng. Không thay bộ đang dùng hay ship hình V4.
