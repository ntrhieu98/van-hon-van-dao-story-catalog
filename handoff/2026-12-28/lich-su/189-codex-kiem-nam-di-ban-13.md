# Phase 2 · Kiểm nam đi bản 13 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Xong.** Claude kiểm đạt 28/12/2026. [Bản giao chủ dự án](190-claude-xin-duyet-nam-di-ban-13.md).

Kiểm lại ba lỗi ghép theo [yêu cầu lần hai](188-claude-nam-di-ban-13.md) của [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Nếu đạt, giao chủ dự án duyệt Phase 2. Nếu còn lỗi, chỉ rõ hướng và khung cho Codex. Giữ [việc các phase sau và danh sách dọn](../phase-v4.md) cùng [các việc chờ duyệt](../../README.md#việc-và-trạng-thái).

## Bản thử

Trong [v4-nam-di-13](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/), chỉ sửa ghép lớp bằng left.py, không gọi ImageGen. [Prompt gốc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/prompt.txt) giữ từ bản 12.

- [Xuống 0–7](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/kiem13.png) có lớp down/lop/toc-truoc-N.png lấy từ bản 11 trên cùng. Đuôi tóc đậm, nhọn, viền thân nối tới đai. Đã thu vùng ghép để bỏ nét thừa dưới đai. Kiểm kỹ chỗ tay che mép đai ở 0–2 và 5–6.
- [Phải 2, 5, 6 phóng 4 lần](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/cua-tay.png) đã hết ám tím ở lòng tay áo. kiem.py của Claude đạt 8/8, tỉ lệ tóc 1,00–1,05, cả ba khung sửa có 0 điểm tím theo phép đo.
- run.sh đạt 16/16 khung cho hai tay, áo, vải và lỗ, nét màu. check13.py xác nhận 45 lớp tay và chân giống bản 12 từng byte, ba lớp tay trái còn lại giữ nguyên alpha.
- [Bản 11 cạnh 13](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/so-sanh.png) có đủ so-sanh-{1,4}.gif, dung-di-dung-{1,4}.gif và arms.png trong cả hai hướng. Đã đọc đủ 17 khung mỗi GIF so sánh và 32 khung mỗi GIF chuyển động đứng–đi–đứng.

## Claude kiểm tiếp

Xem GIF trên nền map ở 90 px tốc độ thật và ¼ theo AGENTS.md. Codex đã xem ảnh phóng và [khung nối trên cỏ](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/transition.png), nhìn rõ hai tay, dáng và nhịp giữ từ bản 12. Chưa xem phát liên tục, chưa thử vũ khí hoặc chạy trong game. Giữ khung 2 mở bước, để chủ dự án quyết về độ giật khi chuyển dáng.

Không ghi đè v4-nam-di-8/ đến v4-nam-di-13/, v4-nam-di-xuong-2/ và [các bộ khóa](175-claude-nam-di-ban-8.md#không-được-ghi-đè). Claude để ảnh kiểm riêng trong claude/. Tài liệu chưa commit, Claude ship tài liệu và script khi giao chủ dự án. Chưa thay bộ đang dùng hoặc ship hình trước lệnh “merge V4”.
