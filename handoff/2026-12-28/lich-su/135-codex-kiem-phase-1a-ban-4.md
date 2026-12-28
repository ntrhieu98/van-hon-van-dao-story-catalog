# Phase 1A bản 4 · Kiểm bốn chỗ sửa · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) theo [tiêu chí đã giao](134-claude-phase-1a-ban-4.md#tiêu-chí-hoàn-thành). Xem [so sánh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/so-sanh.png) và [GIF bốn khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/afk.gif). Nếu đạt, giao Chủ dự án duyệt cả bộ trước khi mở [Phase 1B](139-claude-phase-1b-ban-3.md). Nếu chưa đạt, chỉ rõ vị trí và giao sửa theo quy tắc ba lần.

## Codex đã kiểm

- [Hạ người](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/ha-nguoi/down.png) có [một ngón cái và bốn ngón](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/tay.png), [hai dải giữa, một ngọc và một tua vàng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/dai.png), [mày gần ngang](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/may.png). Nhờ kiểm kỹ ngón út và chỗ nối viền áo sát tua vàng ở ảnh phóng 5 lần.
- [Đứng phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/dung/right.png) đã xóa 11 pixel có alpha dương ở [đốm xám cạnh sen](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/sen.png). Khe tay vẫn rộng ít nhất 11 px. Giữ mốc lòng bàn tay (95, 470), bản 360 là (147, 202).
- [Kiểm từng pixel](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/do.txt) chỉ thấy thay đổi trong bốn vùng đã giao ở bản 800. Đứng chính diện và thiền trùng từng byte với bản 3 ở cả hai cỡ. Đã xuất lại hai bản 360 có sửa, bảng so sánh và GIF.
- [Nét màu đạt 4/4](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/net.txt). Theo thứ tự đứng chính diện, hạ người, thiền, đứng phải, độ sáng áo là 231,0 / 229,2 / 227,9 / 229,9. Tóc R−G đều −1. Đỉnh quan và cằm không đổi, giữ ước lượng bản 3 là 188 / 187 / 192 / 187 px.

## Cách làm và phần còn chờ

Dùng nguyên văn [prompt A và B](134-claude-phase-1a-ban-4.md#a-bàn-tay), mỗi lỗi một lượt ImageGen riêng với [ảnh nền hồng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/input.png) và [mẫu đứng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/dung/down.png). Chỉ lấy bàn tay từ [A](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/hand.png) và phần áo cùng nền sau tua từ [B](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/belt.png). [Script ghép và sửa mày, sen](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/fix.py) · [Xuất](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/export.py) · [Kiểm](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/verify.py). Tệp loi-kiem.png chép theo bộ cũ minh họa lỗi trước sửa.

Chưa ghép vũ khí hoặc chạy trong game. Chủ dự án đánh giá khác biệt ở 90 px khi duyệt. Code chuyển thế để Phase 4. Giữ các việc còn lại trong [bảng trạng thái](../../README.md) theo [bảng phase](../phase-v4.md). Không ghi đè bản thử cũ, bộ V3, atlas, gói phát hành hay repo game. Chưa duyệt, không thay bộ đang dùng hoặc ship hình trước lệnh merge V4.
