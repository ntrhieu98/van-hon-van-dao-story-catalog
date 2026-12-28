# Phase 1C · Kiểm bản cầm vũ khí thứ hai · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74) theo [năm mục sửa và tiêu chí](146-claude-sua-phase-1c.md) cùng [yêu cầu gốc](144-claude-phase-1c.md). Claude xem [studio game review](../../../AGENTS.md#studio-game-review-đồ-họa) ở cỡ người 90 px, tốc độ thật và ¼. Đạt thì giao chủ dự án duyệt 1C, còn lỗi thì giao Codex hướng, khung và vị trí.

## Bản thử và kết quả

- [So sánh tám khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/dung/dai-lung.png) từ trên xuống là 1B phải, 1C mới phải, 1C mới xuống. Lớp dải lưng trùng tệp của bản 1B, giữ độ lay đầu dải 10,31 px ở khung 5. Đã nối vải sau tua ở hướng ngang. Kiểm lại nếp dưới tua khi nhấc ở khung 2–6. Trái lật cả khung phải.
- Đã bỏ nét rời cạnh hông xuống và dọn điểm mờ sau khi thu nhỏ. Không thấy điểm alpha rời sau khoảng trong suốt ở x 203–208, y 180–205 trên 8 khung đứng. [Chi tiết khung 3–5](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/dung/edges.png).
- [Bảy món × ba hướng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/cam/all.png) · [168 khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/cam/frames/) · [CSV](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/cam/vi-tri.csv). Hướng xuống Cung −112° flip 0, Kiếm, Đao, Bút −118° flip 1. Xem dây cung phía trên, nơ đai và độ lệch cổ tay tối đa 40° suốt vòng.
- [GIF map](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/cam/map-1.gif) · [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/cam/map-4.gif) · [quay người](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/cam/turn-1.gif) · [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/cam/turn-4.gif). Đã xem ảnh ghép, khung 3 trên map và dải khung phóng to. Đã kiểm thời lượng 280 và 1120 ms mỗi khung, chưa xem phát liên tục hoặc trong game. [Game #319](https://github.com/giathanh/van-hon-van-dao/issues/319) còn chờ.
- [Kiểm lớp và chuyển động](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/dung/audit.py) xác nhận tay áo, ngón, đầu và tóc giữ nguyên từ bản 1 (tóc 90–97 px, đầu nhấc 11 px), vùng từ y 300 của Thương và Trượng đứng yên cả ba hướng. [Vũ khí](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/dung/bounds.txt) không chạm vùng mặt, đáy tối đa y 315. [Nét màu](../do-net-mau.py) trả về 232/232 ok, gồm 16 khung đứng, 48 khung có tay và 168 khung ghép.
- Không gọi ImageGen hay dùng prompt mới. [Prompt gốc sáu tay](145-codex-kiem-phase-1c.md#xem-bản-thử) giữ nguyên. Trong [thư mục dựng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/dung/) chạy lần lượt `build.py down`, `build.py right`, `paint.py`, `finish.py`, `verify2.py` bằng Python 3. Khi thử tiếp hãy sao chép sang thư mục mới trước khi import fit.py.

Giữ nguyên mọi bản thử, 1A, 1B, V3, atlas, gói phát hành và repo game. [Phase 2–12+](../phase-v4.md) và các việc chờ duyệt trong [bảng trạng thái](../../README.md) giữ nguyên. Chưa mở Phase 2 trước khi duyệt 1C, chưa thay hoặc ship hình trước lệnh “merge V4”.
