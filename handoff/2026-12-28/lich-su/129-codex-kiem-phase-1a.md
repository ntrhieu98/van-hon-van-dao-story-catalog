# Phase 1A · Kiểm ba thế đứng nam V4 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm sáu hình tĩnh theo [yêu cầu và tiêu chí](128-claude-phase-1a.md) của [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) và [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). [Mở ảnh so sánh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-1/so-sanh.png). Hàng trên nhìn xuống, hàng dưới nhìn phải. Mỗi cột có bản lớn, bản trong game và bóng đen.

## Tệp và kết quả

Trong [thư mục thử](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-1/), mỗi thư mục A, B, C có down.png và right.png cỡ 384 × 800, bản -360.png và hình que -guide.png. Đã dùng hết hai lượt mỗi hướng. Lượt đầu [xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-1/down.txt) và [phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-1/right.txt) có quầng sáng. Xuất cả sáu từ lượt hai theo prompt [xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-1/down2.txt) và [phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-1/right2.txt). Ảnh 1 là [nam gốc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-4/) cùng hướng, ảnh 2 là sheet hình que tương ứng. guide.py dựng mẫu, export.py tách nền hồng, căn cỡ đầu và xuất hình.

Đã kiểm chân tách nhau, hình không cắt cụt và [đo màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-1/net.txt) đạt 6/6. Bóng B dễ nhận nhất qua hai tay. A và C khác ở khuỷu tay trái, hướng phải còn khác ở gối. Tâm bàn tay phải ước lượng theo px từ góc trên trái, theo thứ tự khung gốc / bản 360.

| Dáng | Xuống | Phải |
|---|---|---|
| A | (95,463) / (147,199) | (177,479) / (175,205) |
| B | (37,395) / (127,176) | (73,418) / (139,184) |
| C | (69,471) / (138,202) | (118,485) / (155,207) |

## Cần kiểm trước khi xin chọn

- A phải chưa có khe rõ giữa bàn tay và tà áo. C phải chạm tà ở đầu ngón và nhấc gót nhiều hơn hướng xuống. B xuống có ngón tay phải sát nhau và sát mép trái khung. Chưa thử ghép vũ khí.
- Đối chiếu hai hướng, số ngón, đai và tua, độ nghiêng vai và hông, góc xoay hướng phải. Chưa xác nhận sai số cỡ đầu ≤3% bằng mốc giải phẫu, nhất là C ngẩng cằm.
- Nếu cần sửa, ghi cụ thể mã, hướng và lỗi theo [luật phase](../phase-v4.md). Nếu đạt, giao chủ dự án chọn A, B hoặc C. Chỉ khi đã chọn mới mở [Phase 1B](139-claude-phase-1b-ban-3.md). Các việc còn lại giữ nguyên theo [bảng trạng thái](../../README.md).

Không ghi đè v4-nam-4, v4-nam-mem-1 đến 3, bản thử cũ, V3, atlas, gói phát hành hoặc repo game. Không tự duyệt, không đưa hình V4 vào main.
