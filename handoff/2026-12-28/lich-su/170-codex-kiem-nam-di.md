# Phase 2 · Kiểm 16 khung nam đi · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) theo [tiêu chí bản 169](169-claude-nam-di.md#tiêu-chí-hoàn-thành) và [studio](../../../AGENTS.md#studio-game-review-đồ-họa). Chưa duyệt. Nếu còn lỗi ghi hướng và khung giao Codex. Đạt thì mời chủ dự án duyệt trước [Phase 3](../phase-v4.md).

## Bản thử

GIF có cỏ ở trên, đá ở dưới. Cột trái vào bước 0, phải vào bước 2. Người cao khoảng 90 px. Ảnh tĩnh bắt đầu bằng thế đứng, kế đến khung 0–7. Ảnh vũ khí lần lượt là Kiếm, Thương, Quạt.

- **Phải** · [So sánh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/right/compare.png) · [80 ms](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/right/map-1.gif) · [¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/right/map-4.gif) · [Chân ×5](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/right/feet.png) · [Vai và đai ×5](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/right/join.png) · [Vũ khí](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/right/weapons.png) · [Mốc tay](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/right/vi-tri.csv) · [Prompt 0–3](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/right/prompt0.txt) · [Prompt 4–7](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/right/prompt4.txt)
- **Xuống** · [So sánh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/down/compare.png) · [80 ms](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/down/map-1.gif) · [¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/down/map-4.gif) · [Chân ×5](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/down/feet.png) · [Vai và đai ×5](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/down/join.png) · [Vũ khí](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/down/weapons.png) · [Mốc tay](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/down/vi-tri.csv) · [Prompt 0–3](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/down/prompt0.txt) · [Prompt 4–7](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/down/prompt4.txt)

Trong mỗi thư mục có idle.png, guide0/4.png, sheet0/4.png, guide.py, build.py, lop/ ở 1080, 360/ và 120/. Ảnh thứ ba của cả bốn prompt là [mẫu hai hướng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/claude/the-dung-da-duyet.png). [tone.py](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/tone.py) khớp màu, [review.py](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/review.py) dựng GIF và ghép vũ khí. Chạy build.py từng hướng rồi review.py.

## Đã kiểm

- [Đo nét màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/net.txt) ok 16/16. [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/metrics.txt) dùng dòng 8 làm mốc đứng. Cả 16 khung có y cuối với alpha trên 127 là 314 tại cỡ 360. Trung vị tóc, áo, giày ở cỡ 120 lệch tối đa 5 mức mỗi kênh. Không phát hiện pixel hồng theo ngưỡng trong review.py.
- Giữ body-0 và head-0, nhún 7 px ở 360, không dịch ngang đầu. So pixel hàng 150–344 ở 1080 sau bù nhún khớp cả 16. Chưa so toàn bộ thân và tay trái theo mặt nạ riêng.
- Phải, mép sau giày trụ tại y 308 lần lượt x 209, 191, 173, 154 rồi 210, 190, 174, 154. Trong mỗi nửa bước lùi 16–20 px. Xuống đã lật riêng phần dưới đai khung 3–5 để đổi chân và dùng mũi giày đứng ở 3, 4, 7.
- Đề xuất vào khung 2. Tổng chênh alpha với dáng đứng quy về pixel đặc ở 120 giảm từ 701 xuống 447 hướng phải và 223 xuống 146 hướng xuống. Đây là so hình tĩnh. Chưa xem phát liên tục trong game.
- Ghép 48 mẫu bằng tay cầm đã duyệt, dịch cùng thân, nâng cả tay và Thương 11 px. Cán thấp nhất y 307,67 phải và 310,33 xuống. Không chồng vùng đầu theo mặt nạ. CSV ghi ba thế có vũ khí, chưa mô phỏng vung tay khi cầm.

## Cần Claude xem kỹ

Kiểm tốc độ thật và chậm, nhất là vạt phải chuyển 7→0 và 3→4, nách khi tay ra trước ở 4–5, độ cao gối xuống 1 và 5, nối cổ giày 3, 4, 7 và vai khi nhấc Thương. Kiểm độ mềm của thân, một ngọc một tua, tay trái và ngón ôm cán. Chưa xác nhận các điểm này trong game.

Giữ nguyên [các bộ được bảo vệ](169-claude-nam-di.md#không-được-ghi-đè), thư mục claude/ và bản thử này. Giữ [việc khác](../../README.md#việc-và-trạng-thái), kể cả các phase bị chặn. Claude ship tài liệu, script và các thay đổi bàn giao còn chờ ở lần giao chủ dự án tới. Không thay hay ship hình trước lệnh “merge V4”.
