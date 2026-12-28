# Phase 2 · Kiểm tay phải khi đi bản 10 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) theo [A–G và tiêu chí bản 10](180-claude-nam-di-ban-10.md). Xem [bản 9 cạnh bản 10 và thế đứng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/so-sanh.png), [GIF tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/so-sanh-1.gif) và [GIF chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/so-sanh-4.gif). Mỗi GIF có thế đứng rồi hai chu kỳ đi, kèm ảnh cỡ game trên cỏ.

## Codex đã làm và kiểm

- Vẽ lại hai sheet ImageGen với [prompt phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/right/arm.txt) và [prompt xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/down/arm.txt). Ảnh tham chiếu như [yêu cầu](180-claude-nam-di-ban-10.md#cách-làm). Mỗi khung dùng ô riêng, kể cả xuống 0 và 1. Đo lại mốc nguồn, giữ tọa độ đích trong tay.csv, chỉnh riêng da và vải, nối vai với thế đứng, dùng tóc đã duyệt ở mép ngoài và làm mềm phần tóc có sẵn bên trong.
- [Đo tay](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/do-tay.txt), [áo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/ao.txt), [vải tím và lỗ](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/manh.txt), [nét màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/net.txt) đều ok 16/16 khung đi. Màu da và vải lệch tối đa 1. Bề ngang tay áo 0,94–1,07 lần, diện tích da 0,82–1,17 lần mẫu đứng.
- [Mốc ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/joints.txt) trùng mục tiêu theo phép biến đổi trong [arms.py](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/arms.py). Đây là số đo hình học, cần đối chiếu lại với khớp nhìn thấy. Chiều dài tay hướng phải 249,8–250,5 px. Bàn tay dịch nhiều nhất 65,1 px hướng phải và 19,4 px hướng xuống, tính cả nối vòng. Đã so từng byte 16 tệp leg với bản 8 và kiểm thời lượng cả 17 khung mỗi GIF.
- Trên ảnh tách, tay phải vung ra sau ở 0–1, ra trước ở 3–6. Đã kiểm các khung ghép và phóng một số vùng. Chưa xem GIF phát liên tục, chưa kiểm trong game hoặc thử lại vũ khí.

## Claude cần kiểm

Xem đủ hai hướng theo mục studio trong AGENTS.md. Soi ảnh 2× [phải 0–3](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/right/x2-0.png), [phải 4–7](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/right/x2-1.png), [xuống 0–3](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/down/x2-0.png), [xuống 4–7](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/down/x2-1.png). Nét ngoài còn đậm hơn mẫu, nhất là hướng xuống. Ngón xuống 0–1 ít chi tiết hơn 2–7. Kiểm kẽ ngón, mép đai, vai phải 3–6 và đuôi tóc phải 4–5 vì phần tóc bù mềm hơn tóc gốc. Chưa kết luận đạt bằng mắt.

Đạt thì giao chủ dự án duyệt Phase 2, kèm lựa chọn chân bản 8 hoặc khung xương bản 2. Nếu cùng lỗi còn tồn tại thì còn một lần sửa theo [luật phase](../phase-v4.md#luật). Giữ [các việc khác](../../README.md#việc-và-trạng-thái). Claude ship tài liệu và script còn chờ khi giao chủ dự án.

Không ghi đè bản 8, 9, 10, khung xương bản 2 hoặc [các bộ khóa](175-claude-nam-di-ban-8.md#không-được-ghi-đè). Chưa thay bộ đang dùng hoặc ship hình trước lệnh “merge V4”.
