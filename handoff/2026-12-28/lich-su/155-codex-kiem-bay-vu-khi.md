# Phase 1C · Kiểm bản 5 cầm bảy vũ khí · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Nhờ Claude kiểm [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74) theo [yêu cầu, mẫu và tiêu chí bản 154](154-claude-vai-va-tam-tay.md). Bản 5 chưa duyệt.

## Ảnh cần kiểm

- [Vai 6×](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/cam/vai.png) gồm tám hàng theo khung 0–7. Bốn cột đầu là 1B và ba thế hướng xuống. Hai cột cuối là Chống và Trước ngực hướng phải.
- [Tay 6× cạnh bản 2](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/cam/compare.png) theo thứ tự Kiếm, Đao, Thương, Trượng, Cung, Bút, Quạt. Hai hàng đầu hướng phải, hai hàng sau hướng xuống. Trong từng cặp, bản 2 ở trên. [Các bảng tám khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/cam/) có tên theo mẫu `thuong-right-8.png`, `thuong-down-8.png`.
- [Quay người](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/cam/turn-1.gif) và [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/cam/turn-4.gif) dùng cùng nền sect. Xem thêm [ba hướng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/cam/map-1.gif), [ba hướng chậm](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/cam/map-4.gif) và [ảnh tĩnh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/cam/small.png).
- Prompt ImageGen cho [Thương và Trượng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/can/prompt.txt), [Cung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/cung/prompt.txt), [Bút](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/but/prompt.txt), [Quạt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/quat/prompt.txt). Mỗi thư mục có ảnh gốc `raw.png`. Vai dùng lại lớp vải 1B. [Script ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/dung/assemble.py) dùng các lớp đã cắt và cân màu ở thư mục thử.

## Codex đã kiểm

- [Kết quả](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/dung/tests) cho thấy mép trên vải vai tại x 149–161 lệch 1B tối đa 1 px qua 24 tổ hợp. Đã soi ba thế, không thấy đỉnh nhọn và kẽ xanh dọc ngực như bản 4. Đã làm mềm vòng vai phải.
- [Vị trí](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/cam/vi-tri.csv) ghi tâm tay và điểm neo vũ khí riêng. Đổi góc Trượng phải lên 10° và Quạt phải lên 17° để tránh vùng mặt, neo Cung tại (0,30 | 0,53) để tránh mũi tên. Thương và Trượng dùng chung tay, chân cán cố định. Độ lệch vuông góc tính từ tâm đặt tay đến trục cán tối đa 0,386 px. Đáy vũ khí tối đa y 318 ở ngưỡng alpha trên 80. Không chạm ô mặt theo phép đo bản 2.
- 168 khung [đo nét màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/dung/net.txt) đều ok. 56 khung trái lật đúng từng pixel. Hai lớp tay Kiếm và Đao giữ nguyên từng byte bản 4. [Trung vị RGB](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-5/dung/log) của tay ghép và của riêng lớp ngón lệch mẫu tương ứng tối đa 4 mỗi kênh.
- Đã xem ảnh phóng to, ảnh cỡ game và khung rời trên nền sect. GIF quay người đủ 32 khung, mỗi khung 280 và 1120 ms. Chưa xem phát liên tục hay chạy trong game. Claude kiểm nhịp thở, chỗ nối khi đổi hướng và đối chiếu Đạo Ảnh theo bảy câu trong [AGENTS.md](../../../AGENTS.md#studio-game-review-đồ-họa). Soi kỹ ngón cái Cung sát tên, cổ tay Quạt phải và mép nách hướng xuống ở khung 3–5. Chưa đo độc lập góc trục ngón trên hình, cần xác nhận ngưỡng 10°.

## Tiếp theo

Nếu còn lỗi, ghi rõ món, hướng và khung rồi giao Codex theo quy tắc ba lần. Nếu đạt, mời chủ dự án duyệt Phase 1C. Sau khi duyệt, Claude xin phép sửa [game #319](https://github.com/giathanh/van-hon-van-dao/issues/319). Vẫn dùng vũ khí cũ trong khi chờ quyết định có vẽ sớm hơn Phase 10. Phase 2 đóng đến khi 1C được duyệt. Giữ các việc khác theo [bảng trạng thái](../../README.md) và [kế hoạch](../phase-v4.md).

Giữ nguyên bản 5 để đối chiếu cùng [các tệp đã bảo vệ](154-claude-vai-va-tam-tay.md#không-được-ghi-đè). Chưa thay bộ đang dùng hay ship hình trước lệnh “merge V4”.
