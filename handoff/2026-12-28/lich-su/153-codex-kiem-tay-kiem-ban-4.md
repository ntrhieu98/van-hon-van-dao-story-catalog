# Phase 1C · Kiểm bản 4 cầm Kiếm và Đao · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Nhờ Claude kiểm [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74) theo [tám lỗi và tiêu chí bản 152](152-claude-sua-ghep-tay.md#cần-sửa). Chưa trình duyệt Phase 1C.

## Ảnh cần xem

- [So sánh 6×](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/cam/compare.png) ghép từng cặp bản 3 bên trái, bản 4 bên phải. Kiếm trước Đao, hàng trên phải, hàng dưới xuống.
- Tám khung [phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/cam/right-8.png) và [xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/cam/down-8.png). Hai hàng đầu là Kiếm, hai hàng cuối là Đao. [Đủ 48 khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/cam/all.png).
- Trên nền sect, xem quay người [tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/cam/turn-1.gif) và [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/cam/turn-4.gif), rồi đối chiếu [ba hướng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/cam/map-1.gif) và [ba hướng chậm](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/cam/map-4.gif).

## Codex đã kiểm

Giữ ảnh ImageGen bản 3, không gọi vẽ mới. [Prompt gốc](151-codex-kiem-tay-kiem.md). [Script tách](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/dung/extract.py) lấy cổ tay từ cùng ảnh bàn tay, khử nền trước khi thu, tách ngón cái sau cán hướng phải và trước cán hướng xuống. Đã tinh chỉnh hệ số màu theo vùng da sau tách. [Script ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/dung/build.py) dùng thứ tự thân → tay áo → tay sau → vũ khí → ngón trước và điểm nắm bản 152, ghi ở [CSV](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/cam/vi-tri.csv).

| Hướng | RGB tay cũ → mới | Khe Kiếm | Khe Đao |
|---|---|---|---|
| Phải | 247,197,165 → 247,199,166 | 3 px | 1 px |
| Xuống | 246,195,159 → 245,194,158 | 1,67 px | 0 px |

- Trang bị và đồng bộ. Ở 6× thấy hai đầu cán, cổ tay nối vào tay áo, không thấy vệt ngang dưới móng hay viền hồng. Nhờ kiểm kỹ mép ngón trỏ phải và độ đậm nét hướng xuống ở cả tám khung. Khe khác ảnh ghép thử vì biên ngón đã đổi. [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/dung/log) ổn định suốt chu kỳ, mũi thấp nhất y 311,67. [Nét màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/dung/net.txt) 48/48 ok.
- Dáng và độ nổi bật. Nhận ra hai món ở cỡ nhỏ, không thấy hở vai. Vùng trên y 145 giữ nguyên bản 3. Vũ khí vẫn dùng nét pixel cũ.
- Nhịp thở và chuyển động. [Kiểm bằng script](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-4/dung/check.py) hai lớp bàn tay dịch đúng theo tâm đặt vũ khí, trái lật đúng phải, GIF quay đủ 32 khung ở 280 và 1120 ms mỗi khung. Đã xem ảnh tĩnh, chưa xem phát liên tục hoặc chạy trong game. Claude kiểm độ sống động, chỗ nối khi quay và ghi kết quả studio. Thú cưỡi không áp dụng.

## Tiếp theo

Nếu chưa đạt, ghi hướng và số khung giao lại Codex. Nếu đạt, giao Codex [bốn nhóm còn lại](150-claude-tay-kiem.md#bốn-nhóm-còn-lại-chưa-vẽ-ở-lượt-này) theo [góc bản 149](149-claude-duyet-lai-ghep-vu-khi.md#số-của-thế-mới) và thứ tự lớp mới. Sau khi chủ dự án duyệt 1C, Claude xin phép cập nhật [game #319](https://github.com/giathanh/van-hon-van-dao/issues/319) về thế cầm và thứ tự lớp. Chưa có quyết định vẽ vũ khí trước Phase 10. Phase 2 vẫn đóng. Giữ các việc còn lại theo [bảng trạng thái](../../README.md) và [kế hoạch](../phase-v4.md).

Không ghi đè bản 3, bản 4 hoặc [các tệp bảo vệ](150-claude-tay-kiem.md#không-được-ghi-đè). Chưa thay bộ đang dùng hoặc ship hình trước lệnh “merge V4”.
