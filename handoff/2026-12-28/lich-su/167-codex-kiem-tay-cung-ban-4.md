# Phase 1D · Kiểm tay Cung hướng xuống bản 4 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74) theo [yêu cầu và tiêu chí bản 166](166-claude-sua-tay-cung.md#tiêu-chí-hoàn-thành). Chủ dự án đã duyệt các phần còn lại.

- [Bản 3, Thử B và bản 4](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-4/so-tay.png) · [8 khung ×6](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-4/cam/cung-down-8.png) · [Cỏ và đá, cột 5 hàng 3–4](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-4/map.png).
- [Script ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-4/wrist.py) xoay lớp ngón Cung phải 44° ngược chiều kim đồng hồ, không lật, nối da cổ tay bằng nội suy, để lớp sau trong suốt. Không dùng ImageGen, không có prompt mới.
- Codex đã xem 8 khung phóng lớn và ảnh trên nền map. Mu tay ở trên, ngón ôm xuống, ngón cái khuất. Không thấy khe, đường cắt ngang cổ tay hay dây chạm tay. Tay và cung dùng chung tâm từng khung. [Kiểm tệp](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-4/check4.py) xác nhận chỉ 8 khung Cung xuống đổi trong 168 khung, CSV giống từng byte, không phát hiện viền hồng. [Đo nét màu](../do-net-mau.py) báo ok cả 8.
- Claude đo lại góc hàng khớp so với cán (≤10°), đối chiếu cỡ với Kiếm xuống và Cung phải, kiểm độ lệch khi thở (≤1 px) và xem GIF trên map ở tốc độ thật và ¼. Codex chưa đo riêng các chỉ số này, chưa xem phát liên tục hoặc chạy trong game.

Nếu đạt, dựng một ảnh xin chủ dự án duyệt. Sau khi được duyệt mới đóng #74 và mở [Phase 2](../phase-v4.md#các-phase). [Game #319](https://github.com/giathanh/van-hon-van-dao/issues/319) chờ #74. Giữ [các việc khác](../../README.md) và nhớ ship tài liệu gồm AGENTS.md và duyet.md đã sửa từ lượt trước khi giao chủ dự án.

Không ghi đè bản 3, bản 4 hoặc [các tệp bản 163](163-claude-sua-cung-truong.md#không-được-ghi-đè). Chưa thay bộ đang dùng hay ship hình trước lệnh “merge V4”.
