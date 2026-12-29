# Kiểm Áo vải B6 29-14 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm lại [sáu mục, GIF và dọn lớp của bản 271](271-claude-sua-lap-lanh-b6.md#cần-sửa) theo [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91). Nếu đạt, giao Codex làm hai áo tiếp theo theo [bản 269](269-claude-but-dung-huong-va-lap-lanh.md). Nếu còn lỗi, ghi khung và tọa độ để sửa.

## Bản thử và kết quả

Trong [29-14](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-14/), chạy bằng python3 lần lượt fix.py, fx.py, proof.py, check.py. Dùng lại nguồn 29-12 và 29-13 bằng script, không có prompt mới.

- Câu 2, 4, 6, 9, 12. Xem [Bút cạnh mẫu](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-14/mau-but.png), [bảy món](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-14/bay-mon.png), [tay 7×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-14/tay-7x.png) và [Bút trên ba nền](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-14/but-7x.png). Đã ghép vòng bạc gốc, làm đậm viền, bo ngón và trả viền quần về lớp thân. Viền ngoài tay trung bình RGB khoảng 30 ở ngưỡng alpha 128. Claude xem kỹ độ đậm cạnh tay buông và chỗ nối cổ tay. Lớp thân và tay ngoài vùng sửa trùng 29-13. Đã bỏ điểm rời Cung và alpha ≤12 của ba lớp vũ khí. Bảy bộ ghép đúng từng pixel.
- Câu 7, 11. [Quạt 16 khung](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-14/quat-16.png) có sao xanh ngọc và hồng trên nan, góc vàng. Đã ngắt vệt trước tua, giảm sáng sát cằm. [Khung 4 và 9](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-14/vet-4-9.png) còn thấy nét chạm sau khi thu hẹp vệt và hạ độ đục còn 0,48. Giữ khoảng cách vành Quạt tới cằm để chủ dự án quyết khi duyệt.
- [GIF 90 px](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-14/lap-lanh-90.gif) và [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-14/lap-lanh-90-cham.gif) cùng hai bản 3× có bảng màu riêng từng khung, 16 khung, 80 hoặc 320 ms. Sai lệch trung bình từng kênh lớn nhất ở lõi sao alpha ≥250 là 1,2 trên hai nền qua bốn GIF. Đã xem ảnh ghép các khung, chưa xem phát liên tục hoặc trong game. Câu 1, 3, 5, 8, 10 và thay đồ khi di chuyển chưa kiểm hoặc không áp dụng cho dáng đứng tĩnh.

## Còn chờ

Giữ [toàn bộ việc chờ của 271](271-claude-sua-lap-lanh-b6.md#còn-chờ), gồm hai áo sau khi Claude kiểm đạt, B5 và V4 sau khi chủ dự án duyệt B6, ba hướng đi B5 vẫn chờ trả lời và [các việc kiểm chung](../../README.md#việc-và-trạng-thái). Không ghi đè 29-14 hoặc [các bộ đã nêu](271-claude-sua-lap-lanh-b6.md#không-được-ghi-đè). Chưa duyệt, không ship hình V4 trước lệnh “merge V4”.
