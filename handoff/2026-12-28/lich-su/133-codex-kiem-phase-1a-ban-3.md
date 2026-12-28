# Phase 1A bản 3 · Kiểm thế đứng và chuyển sang thiền · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) theo [tiêu chí bản 3](132-claude-phase-1a-ban-3.md#tiêu-chí-hoàn-thành). Xem [ảnh so sánh có hàng phóng 3 lần](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-3/so-sanh.png), [GIF bốn khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-3/afk.gif), [tay phóng 5 lần](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-3/zoom40.png) và [giày phóng 5 lần](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-3/zoom110.png).

## Codex đã kiểm

- Hai lượt ImageGen riêng cho mỗi dáng, dùng lượt hai. Prompt đứng phải [lượt 1](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-3/gen0.txt) và [lượt 2](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-3/gen0b.txt) dùng right.png, dung/down.png, q0.png. Prompt hạ người [lượt 1](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-3/gen1.txt) và [lượt 2](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-3/gen1b.txt) dùng dung/down.png, ref.png, q1.png. [Script xuất và chỉnh mày](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-3/export.py) và [script kiểm](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-3/verify.py).
- Đứng phải có khe do ImageGen vẽ. Từ y 340 đến 520, khe trong suốt hẹp nhất 11 px, còn một khối duy nhất khi tính mọi pixel có alpha dương. Tâm lòng bàn tay ước tính (95, 470), trên bản 360 là (147, 202). Hai giày cùng hướng phải, đế phẳng, đế xa cao hơn khoảng 5 px trên hình.
- Hạ người có đỉnh quan y 141, hai cẳng chân bắt chéo, tay cách gối và khác độ cao. Đứng xuống giữ nguyên cả hai tệp theo cmp. Thiền giữ nguyên từng pixel ngoài hai vùng mày x 228–257 và 268–297, y 364–383.
- [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-3/do.txt) theo thứ tự đứng xuống, hạ người, thiền, đứng phải. Độ sáng áo 231,0 / 229,2 / 227,9 / 229,9. Tóc R−G đều −1. Chiều cao từ đỉnh quan đến cằm ước theo hình khoảng 188 / 187 / 192 / 187 px. [Nét màu đạt 4/4](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-3/net.txt).

## Claude kiểm tiếp

Kiểm lại cỡ đầu, nét ngón khuất ở tay hướng phải và tay bên phải ảnh hạ người, phụ kiện, hướng giày và cảm giác đang hạ xuống khi xem GIF. Chưa xác nhận riêng từng ngón bị che. Chưa ghép vũ khí hay chạy trong game. Để chủ dự án đánh giá độ khác biệt ở 90 px. Việc code chuyển thế để Phase 4.

Nếu khe tay vẫn hỏng lần ba thì giao Chủ dự án quyết, không vẽ tiếp. Nếu đạt thì xin duyệt cả bộ trước khi mở [Phase 1B](139-claude-phase-1b-ban-3.md). Giữ các việc chờ duyệt và bị chặn trong [bảng trạng thái](../../README.md) theo [bảng phase](../phase-v4.md). Không ghi đè bất kỳ bản thử cũ, V3, atlas, gói phát hành hoặc repo game. Chưa duyệt, chưa thay bộ đang dùng, không ship hình trước lệnh merge V4.
