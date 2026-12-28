# Phase 1C · Kiểm bản cầm vũ khí thứ nhất · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74) theo [yêu cầu và tiêu chí gốc](144-claude-phase-1c.md) và [studio game review](../../../AGENTS.md#studio-game-review-đồ-họa). [Game #319](https://github.com/giathanh/van-hon-van-dao/issues/319) còn chờ. Đạt thì giao chủ dự án duyệt, còn lỗi thì giao Codex vị trí, hướng và khung cần sửa.

## Xem bản thử

- [Tóc và nhịp thở](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/cam/compare-1.gif) · [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/cam/compare-4.gif). Mỗi cặp là 1B rồi 1C, lần lượt phải và xuống. [Gấu áo, dải lưng và quần khung 3–5](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/dung/edges.png).
- [Bảy món × ba hướng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/cam/all.png) theo thứ tự Kiếm, Đao, Bút, Cung, Thương, Trượng, Quạt. [GIF map](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/cam/map-1.gif) · [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/cam/map-4.gif) · [quay phải, xuống, trái](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/cam/turn-1.gif) · [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/cam/turn-4.gif).
- [Bóng đen](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/cam/sil.png) · [vai và tay khung 3](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/dung/arms.png) · [168 khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/cam/frames/) · [tọa độ và góc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/cam/vi-tri.csv). Trong tên tệp đã ghép, 0 là phải, 1 xuống, 2 trái. Trong tên lớp tay và prompt, 0 là hạ kiếm, 1 chống, 2 quạt.
- Prompt ImageGen hướng phải [0](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/dung/right0-prompt.txt), [1](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/dung/right1-prompt.txt), [2](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/dung/right2-prompt.txt) và hướng xuống [0](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/dung/down0-prompt.txt), [1](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/dung/down1-prompt.txt), [2](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/dung/down2-prompt.txt). Ảnh nguồn cùng tên đuôi `-raw.png`. [Ghép lớp](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/dung/paint.py) dùng hình trang bị hiện có của game.

## Đã kiểm và còn cần xem

- [Bề ngang tóc](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/dung/hair.txt) từ 90 đến 97 px, biên trái dịch tối đa 4 px, phải 3 px. Giữ nhịp đầu 11 px, chớp khung 5 và CSV đứng. Đã sửa sáu vùng khoanh, xem lại riêng độ liền nếp quần xuống và dải lưng phải khi chuyển khung 4–6.
- Tay áo và ngón tách riêng. Hướng trái lật cả người lẫn vũ khí. Thương và Trượng dùng cùng điểm đặt suốt tám khung, đáy y 315, sai số trượt ngang cán dưới 1 px. Các món khác dịch cùng tay. [Đo giới hạn và vùng mặt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/dung/bounds.txt), trái đối xứng phải.
- Cả 232 ảnh đều `ok` với [script nét màu](../do-net-mau.py), gồm 16 khung đứng, 48 khung có tay và 168 khung ghép. Log `net*.txt` trong [dung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/dung/).
- Chưa kiểm trực tiếp trong game. Đề nghị xem kỹ góc cổ tay với từng cán, nhất là Cung hướng xuống và phần chuôi khuất sau tay áo khi hạ kiếm. Bóng Quạt hướng xuống khi bỏ trang bị có tay sát thân. Chưa chốt cảm giác cầm tự nhiên, độ rõ ba thế và chuyển hướng ở tốc độ thật.
- Giữ nguyên bản thử này, các bản trước, V3, atlas, gói phát hành và repo game. [Phase 2–12+](../phase-v4.md) và các việc chờ duyệt trong [bảng trạng thái](../../README.md) giữ nguyên. Chưa mở Phase 2 đến khi duyệt 1C, chưa thay hay ship hình khi chưa có lệnh “merge V4”.
