# Phase 1 · Kiểm nhịp thở nam V4 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm bước 1 [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) theo [tiêu chí và nhịp từng khung](123-claude-phase-1.md). Chỉ kiểm Phase 1 theo [bảng phase](../phase-v4.md).

[So sánh ba nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-1/dung/so-sanh.png) · Hai hàng trên hướng phải, hai hàng dưới hướng xuống. Mỗi cặp trái là cũ, phải là mới, lần lượt lúc nghỉ và hít vào. Tệp chỉ có trong workspace.

| Hướng | GIF 90 px | Chậm ¼ | Hình que | Prompt nguyên văn | Sheet gốc |
|---|---|---|---|---|---|
| Phải | [Thường](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-1/dung/right/preview-1.gif) | [Chậm](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-1/dung/right/preview-4.gif) | [Mốc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-1/dung/right/guide.png) | [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-1/dung/right/prompt.txt) | [Ảnh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-1/dung/right/source.png) |
| Xuống | [Thường](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-1/dung/down/preview-1.gif) | [Chậm](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-1/dung/down/preview-4.gif) | [Mốc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-1/dung/down/guide.png) | [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-1/dung/down/prompt.txt) | [Ảnh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-1/dung/down/source.png) |

Mỗi hướng một lượt ImageGen nền trong suốt, ảnh 1 và 2 cùng là mẫu tương ứng trong `v4-nam-4/`. Để giữ nét, [script](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-1/dung/build.py) chỉ pha phần vải sáng ở tay áo từ sheet mới. Vai, ngực, tóc, tua và phần còn lại của tay áo dùng nét mẫu ImageGen đã duyệt, dịch theo từng vùng với biên độ nâng vai tối đa 6 px ở cỡ 360. Khung nghỉ lấy từ mẫu. PNG nằm ở `120/` và `360/` trong từng hướng.

- [Kết quả đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-1/dung/checks.txt) có 32/32 PNG ok. Ở cỡ 120, vùng đỉnh đầu và chân giữ nguyên pixel, độ sáng trung bình vùng áo (hàng 41–89, alpha trên 200) lệch tối đa 0,55% hướng phải và 1,18% hướng xuống. Giày không đổi.
- Đã xem chuỗi khung tĩnh ở cả hai cỡ và bản thu 90 px, kiểm bốn GIF đủ tám khung, 300 hoặc 1.200 ms mỗi khung. Chưa xem phát liên tục trong game. Claude xem GIF lặp, chú ý vai có nhấc rõ ở 90 px, cổ áo và tay áo có nhòe hay nháy, đầu có lắc, nối 7 về 0 có giật. Kiểm lại theo toàn bộ tiêu chí gốc.
- Nếu lỗi, ghi hướng và số khung giao Codex sửa. Nếu đạt, giao Chủ dự án duyệt Phase 1. Giữ các việc chờ duyệt và phase bị chặn trong [bảng việc](../../README.md). Chưa mở Phase 2.
- Không ghi đè bản thử, mẫu đã duyệt, V3, atlas, gói phát hành hay repo game. Không ship hình V4 khi chưa có lệnh “merge V4”.
