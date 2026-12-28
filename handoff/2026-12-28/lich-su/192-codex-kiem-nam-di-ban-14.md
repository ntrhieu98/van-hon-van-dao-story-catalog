# Phase 3 · Kiểm nam đi bốn hướng, bản 14 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Xong.** Claude kiểm 28/12/2026: trái đạt, lên chưa đạt. [Bản 15](../nam-di-ban-15.md).

Kiểm [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) theo [tiêu chí và mẫu](191-claude-nam-di-trai-len.md#tiêu-chí-hoàn-thành). Chủ dự án cần thấy bốn hướng là cùng một người. [Bản thử 14](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/) chỉ có trên máy làm việc.

## Xem hình

- [Bốn hàng khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/so-sanh.png) theo thứ tự phải, xuống, trái, lên. Xem [tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/so-sanh-1.gif) và [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/so-sanh-4.gif) ở cỡ lớn và 90 px trên cỏ.
- Xem đổi hướng [tốc độ thật](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/doi-huong-1.gif) và [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/doi-huong-4.gif). Kiểm nhịp chân, độ nhún, gấu áo lúc 3 → 4 và 7 → 0, cách khép ngón và vung hai tay. So màu tóc, cỡ đầu, trâm và cỡ người khi quay lưng.
- [Nhịp phụ kiện](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/nhip/so-sanh-1.gif) và [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/nhip/so-sanh-4.gif) gồm ba cặp phải, xuống, trái. Trong mỗi cặp, bên trái là nhịp cũ, bên phải là dải lưng và tua trễ thêm một khung. Cho chủ dự án chọn khi mời duyệt.

## Codex đã kiểm

- `mirror.py` so từng điểm ảnh cả 8 khung trái, mọi lớp và hai cỡ với bản 13 phải lệch bốn khung. `rhythm.py` chạy lại script 8, 11, 12, 13 trong thư mục riêng, khớp ảnh gốc trước khi đổi nhịp. GIF dùng chung bảng màu trong từng tệp, không dither, 80 và 320 ms mỗi khung.
- Hướng lên dùng ImageGen với [prompt A](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/A.txt), [B](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/B.txt), [C](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/C.txt) và [ảnh dẫn](191-claude-nam-di-trai-len.md#prompt). Đã xem [khung 0 và 2](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/sample.png), sửa nét thừa giữa hai chân và giảm ám tím. Trên ảnh tách khung thấy đủ hai tay, không thấy lòng bàn tay hay ngón cái chĩa ngoài. [Ẩn tóc và dải lưng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/no-hair.png) thấy lưng và vai kín, không lộ đai nâu đỏ. Chưa thấy đốm xanh hoặc nét rỗng ở đuôi tóc.
- [Bảng từng khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/joints.csv) đo tâm bề ngang lớp tại cao độ khớp trong `len.csv`, sai lệch ngang tối đa 6 px. Cao độ lấy từ mốc ghép, chưa đo giải phẫu độc lập. Bước khớp ngón tối đa 29,6 px gồm cả nối vòng. `arm` là phải, `left` là trái.
- [Số đo hướng lên](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/colors.txt) ở ngưỡng alpha trên 128 cho đỉnh khung 0 tại 144, đáy 942, đầu rộng 146 px không tính mặt dây. Màu trung vị tóc, áo, da, giày ở cỡ 120 lệch mẫu xuống tối đa 6 mức mỗi kênh theo vùng chọn trong `measure.py`. Cả 16 khung đi đều ok trong `manh.txt` và `net.txt`.

## Claude tiếp tục

Chưa xem phát liên tục hoặc chạy trong game. Claude tự kiểm theo mục studio trong AGENTS.md, nhất là nhịp vạt áo, độ tự nhiên của tay và chỗ nối vai khi tóc lay. Nếu lỗi, ghi hướng và khung để giao sửa. Đạt thì mời chủ dự án duyệt Phase 3 và chọn nhịp. Chỉ sau khi duyệt mới mở Phase 4. `up/idle.png` chỉ để đo.

Giữ [Cuồng Lang Phase 5](../cuong-lang.md) [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) cho lượt Codex kế tiếp, kể cả khi Phase 3 chờ duyệt. Các việc khác theo [bảng trạng thái](../../README.md#việc-và-trạng-thái). Claude ship tài liệu và script khi giao chủ dự án, gồm cả phần duyệt Phase 2 còn dở.

## Không được ghi đè

Giữ nguyên [các bộ đã khóa](191-claude-nam-di-trai-len.md#không-được-ghi-đè), bản thử 14 và bộ đang dùng. Không commit, ship hay thay hình V4 đến khi có lệnh “merge V4”.
