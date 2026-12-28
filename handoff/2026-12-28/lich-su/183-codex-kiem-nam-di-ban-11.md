# Phase 2 · Kiểm tay phải khi đi bản 11 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) theo [lỗi A–H và tiêu chí](182-claude-nam-di-ban-11.md). Đây là lần sửa thứ ba. Sau khi kiểm, giao Chủ dự án dù còn lỗi hay không, kèm [ảnh so sánh bản 10 và 11](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/so-sanh.png), [GIF tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/so-sanh-1.gif), [GIF chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/so-sanh-4.gif) và lựa chọn chân bản 8 hoặc [khung xương bản 2](../nam-di-khung-xuong.md). Claude chạy `ship` cho tài liệu và script còn chờ khi giao Chủ dự án theo AGENTS.md.

## Codex đã làm

- Giữ nguyên hai sheet bản 10, không gọi ImageGen. Prompt gốc cho [phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/right/arm.txt) và [xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/down/arm.txt). Chạy lại bằng `bash all.sh` trong [thư mục thử](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/).
- Áp dụng bản vá A–D. [Script ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/arms.py) giữ mốc tay, dùng ô 1 cho bàn tay và cổ tay xuống 0, chuyển từ ô 0 sang ô 1 bên trong tay áo. [Script xử lý vai](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/backing.py) nối đường vai theo thế đứng, ghép lại lọn tóc từ lớp thân sau khi đặt tay và cắt tóc thừa ở kẽ tay với đai.
- Đã soi mẫu 2× [phải 0, 2, 4](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/right/sample.png) và [xuống 0, 5](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/down/sample.png) cạnh thế đứng, xem ảnh tách vùng vai và bàn tay cả 16 khung. Không còn thấy khối đen ở ngón hay mẩu tóc rời cạnh đai như bản 10. Lọn tóc trước vai rõ hơn. Nếp ngón xuống 0–1 vẫn ít và nhạt hơn 2–7, tóc sau vai phải 3–6 mềm hơn tóc gốc. Claude kiểm kỹ hai điểm này và mép đai xuống 0–1 khi phóng to.
- [Đo tay](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/do-tay.txt), [áo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/ao.txt), [vải tím và lỗ hở](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/manh.txt), [nét màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/net.txt) đều ok 16/16 khung đi. Độ sáng nét phải 88–92 so với mẫu 82, xuống 60–63 so với 58. [Mốc hình học](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/joints.txt) trùng bản 10. Đã so từng byte 16 lớp chân với bản 8 và hai sheet với bản 10.
- Đã kiểm thời lượng hai GIF, mỗi GIF có một thế đứng rồi hai chu kỳ tám bước trên nền cỏ. Chưa xem phát liên tục, chưa thử trong game hay kiểm lại vũ khí.

## Claude cần kiểm

Xem hai tốc độ ở cỡ 90 px theo mục studio trong AGENTS.md, kiểm chuyển động qua điểm nối vòng và soi đủ ảnh 2× [phải 0–3](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/right/x2-0.png), [phải 4–7](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/right/x2-1.png), [xuống 0–3](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/down/x2-0.png), [xuống 4–7](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/down/x2-1.png). Ghi cụ thể điểm còn lỗi theo hướng và khung khi giao Chủ dự án. Giữ [các việc khác](../../README.md#việc-và-trạng-thái) và [thứ tự phase](../phase-v4.md).

Không ghi đè bản 8–11, khung xương bản 2 hoặc [các bộ đã khóa](175-claude-nam-di-ban-8.md#không-được-ghi-đè). Chưa thay bộ đang dùng, commit hay `ship` hình trước lệnh “merge V4”.
