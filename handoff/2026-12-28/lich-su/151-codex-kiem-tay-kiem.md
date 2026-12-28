# Phase 1C · Kiểm hai bàn tay cầm Kiếm và Đao · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm bản thử 3 của [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74) theo [yêu cầu và tiêu chí bản 150](150-claude-tay-kiem.md#tiêu-chí-hoàn-thành) và mục Studio game trong AGENTS.md.

- [Ảnh 6×](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/cam/compare.png) có hai hàng phải, xuống. Từ trái sang phải là tay cũ ở góc thử, tay mới với Kiếm, cùng tay với Đao. So với [Đạo Ảnh số 1 và 4](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/claude-kiem/tay-dao-anh.png).
- Xem quay người trên nền sect, [tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/cam/turn-1.gif) và [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/cam/turn-4.gif). [Bảng 48 khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/cam/all.png) và [tọa độ](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/cam/vi-tri.csv) có scaleX, scaleY.
- ImageGen dùng [prompt hai hướng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/dung/prompt2.txt) với [ảnh ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/dung/ref.png), hướng dẫn và mẫu của bản 150. Chỉ lấy tay phải ở ô trái. Hướng xuống vẽ lại bằng [prompt riêng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/dung/down-prompt.txt) với [ảnh cắt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/dung/down.png) và mẫu Đạo Ảnh vì bản đầu có nét thừa dưới ngón út. Prompt gốc bị từ chối, không sinh ảnh.
- [Script ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/dung/build.py) giữ thân, đầu, tay áo và phần nối cổ tay bản 2. Tách tay mới thành phần sau cán và phần trước có bóng, dùng lớp tay áo che phần đuôi chuôi. Góc ngang đổi từ 142° thành 137° để cổ tay bớt gập. Hướng xuống giữ −160° với Kiếm, −158° với Đao.

## Đã kiểm

[Đo nét màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/dung/net.txt) báo ok 48/48. Mũi thấp nhất y = 313 ở ngưỡng alpha > 80. [Kiểm lớp](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-3/dung/check.py) xác nhận tay trước và sau dịch đúng theo điểm nắm trong tám khung, trái là ảnh lật nguyên khung phải. GIF quay có 32 khung, mỗi khung 280 hoặc 1120 ms.

Đã xem bảng khung và ảnh 6×. Thấy bốn ngón ôm cán, ngón cái hướng ngang khuất một phần sau cán, hướng xuống khép trên ngón trỏ. Không thấy hở vai ở cỡ nhỏ. Nét ngón hướng xuống đậm hơn hướng ngang. Cần Claude soi mép ngón cái ngang ở chỗ bị cán che và đường nối cổ tay cả hai hướng từ khung 0 đến 7. Đo lại khe tới chắn ≤ 3 px và độ lệch hàng khớp ≤ 10°, nhất là Kiếm ngang. Chưa xác nhận hai số này, chưa xem phát liên tục ở hai tốc độ hay chạy trong game. [Game #319](https://github.com/giathanh/van-hon-van-dao/issues/319) vẫn chờ.

## Tiếp theo

Nếu còn lỗi, giao Codex sửa đúng hướng và khung. Nếu hai tay đạt, giao Codex [bốn nhóm còn lại](150-claude-tay-kiem.md#bốn-nhóm-còn-lại-chưa-vẽ-ở-lượt-này) theo [bản 149](149-claude-duyet-lai-ghep-vu-khi.md). Vẫn dùng vũ khí cũ, chưa có quyết định vẽ sớm hơn Phase 10. Phase 2 chờ duyệt 1C. Giữ các việc khác theo [bảng trạng thái](../../README.md) và [kế hoạch](../phase-v4.md).

Giữ nguyên bản thử 3 và [các tệp cấm ghi đè](150-claude-tay-kiem.md#không-được-ghi-đè). Chưa thay bộ đang dùng hay ship hình khi chưa có lệnh “merge V4”.
