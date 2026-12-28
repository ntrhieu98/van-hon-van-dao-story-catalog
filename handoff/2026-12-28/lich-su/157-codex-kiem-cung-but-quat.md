# Phase 1C · Kiểm Cung, Bút và Quạt bản 6 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74) theo [tiêu chí bản 156](156-claude-sua-cung-but.md#tiêu-chí-hoàn-thành) và [studio game review](../../../AGENTS.md#studio-game-review-đồ-họa).

- [So bản 5 và 6](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/cam/compare.png) theo từng cặp hàng phải rồi xuống. [Tám khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/cam/check6.png) lần lượt là Bút và Quạt bỏ vũ khí trên nền hồng, Cung phải và xuống. Đã xem cả tám cột, không thấy lỗ ngực hay chấm đen ở cổ tay. Soi thêm nếp vải kéo dài cạnh tóc ở Quạt và ngón cái sát tên ở Cung xuống.
- [Script ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/dung/assemble.py) dùng bản sao tay Thương, cao 21,3 px phải và 21,7 px xuống ở ngưỡng alpha trên 127. Nâng cung 10 px, giữ góc và tâm tay. Vá ngực bằng nếp vải lấy ngay trên ô xóa. Không gọi ImageGen, không có prompt mới.
- [Nét màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/color6.log) 168/168 ok. [Vị trí](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/cam/vi-tri.csv) có đáy tối đa y 318, không chạm ô mặt, độ trôi tối đa 0,386 px sau khi trừ khoảng nâng cố định. 56 khung trái lật đúng. [Đối chiếu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/verify6.py) xác nhận 128 khung ngoài Cung và Bút, Quạt hướng xuống giống bản 5 từng điểm ảnh.
- Đã xem [cỡ game](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/cam/small.png) và kiểm thời lượng 32 khung mỗi GIF. Chưa xem phát liên tục hay chạy trong game. Claude kiểm nhịp thở, đổi hướng và thế cầm cạnh Đạo Ảnh trên [GIF thường](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/cam/turn-1.gif) và [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-6/cam/turn-4.gif).

Nếu còn lỗi, ghi món, hướng, khung rồi giao lại theo quy tắc ba lần. Nếu đạt, mời chủ dự án duyệt 1C. Sau duyệt xin phép sửa [game #319](https://github.com/giathanh/van-hon-van-dao/issues/319). Giữ vũ khí cũ khi chờ quyết định vẽ sớm hơn Phase 10. Phase 2 vẫn đóng. Giữ các việc khác theo [bảng trạng thái](../../README.md) và [kế hoạch](../phase-v4.md).

Không ghi đè bản 6 hoặc [các tệp đã bảo vệ](156-claude-sua-cung-but.md#không-được-ghi-đè). Chưa thay bộ đang dùng hay ship hình trước lệnh “merge V4”.
