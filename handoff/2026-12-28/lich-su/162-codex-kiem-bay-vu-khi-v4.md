# Phase 1D · Kiểm bảy vũ khí V4 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm bộ thử theo [bảng số đo và tiêu chí](161-claude-ve-sau-vu-khi.md#tiêu-chí-hoàn-thành) cho [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) và [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74). Ba tư thế và Kiếm đã qua lượt kiểm trước. Chưa xin chủ dự án duyệt.

## Ảnh kiểm trên máy

- [Bảy món tách nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/bo.png) và [trước và sau](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/compare.png). Hai hàng đầu là phải, hai hàng sau là xuống. Trong từng cặp, v4-nam-cam-7 ở trên, bản mới ở dưới.
- [Cỏ và đá](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/map.png), [quay người](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/turn-1.gif), [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/turn-4.gif), [168 khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cam/frames/), [vị trí](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cam/vi-tri.csv).
- [Quạt và ngực áo đủ tám khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/chest.png), [đo màu](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/color.log), [kết quả ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/build.log), [đo hình](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/qa.log), [script ghép](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/build.py). Toàn bộ ảnh thử nằm trong v4-vu-khi-2, trừ Kiếm lấy từ v4-vu-khi-1.

## Số đo và prompt ImageGen

Số đo trên khung 360 hướng phải sau khi nhân tỉ lệ. Mỗi hàng có hai bảng tay phóng 6× đủ tám khung. Các prompt trước lần cuối và ảnh gốc lưu cùng thư mục từng món.

| Món | Dài × ngang (px) | Cán (px) | Tay phải | Tay xuống | Prompt cuối |
|---|---|---|---|---|---|
| Kiếm | 168,3 × 28 | 9,3 | [Phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cam/kiem-right-8.png) | [Xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cam/kiem-down-8.png) | [Prompt](159-claude-doi-the-kiem-v4.md) |
| Đao | 159 × 29, lưỡi 15,6 | 11 | [Phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cam/dao-right-8.png) | [Xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cam/dao-down-8.png) | [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/dao/prompt.txt) |
| Thương | 266,3 × 23 | 8,3 | [Phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cam/thuong-right-8.png) | [Xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cam/thuong-down-8.png) | [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/thuong/prompt.txt) |
| Trượng | 265,7 × 51 | 9 | [Phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cam/truong-right-8.png) | [Xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cam/truong-down-8.png) | [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/truong/prompt.txt) |
| Cung | 167 × 38 | 10, thẳng khoảng 25 | [Phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cam/cung-right-8.png) | [Xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cam/cung-down-8.png) | [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cung/prompt.txt) |
| Bút | 135 × 25 | 9,7 | [Phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cam/but-right-8.png) | [Xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cam/but-down-8.png) | [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/but/prompt.txt) |
| Quạt | 80 × 47 | Nan chụm | [Phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cam/quat-right-8.png) | [Xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cam/quat-down-8.png) | [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/quat/prompt.txt) |

Cung dùng [ảnh tĩnh riêng](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cung/prompt-2.txt) sau khi yêu cầu đầu bị chặn, rồi chỉnh cán. [Khi tách](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/cung/cut.py) lặp thêm một vòng quấn lam và thu ngang vùng cán tối đa 14%. [Xử lý viền](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/clean.py) trên sáu món mới. Không thay lớp tay gốc.

## Đã kiểm và cần Claude kiểm tiếp

- **Nhịp thở, dáng và chuyển động.** Giữ tâm tay, vị trí vũ khí, góc, lật, tỉ lệ và thứ tự lớp của bản trước. 56 khung trái khớp ảnh lật phải từng điểm ảnh. Hai GIF đủ 32 khung, 280 và 1120 ms mỗi khung. Đã xem khung rời, chưa xem phát liên tục hay chạy trong game. Claude kiểm nhịp thở, chỗ nối khi quay, độ trượt và dáng ở cỡ 90 px. Đi và đánh thuộc phase sau.
- **Trang bị.** Đã soi hai hướng đủ tám khung. Mép lớp sau ló bên nắm Kiếm phải được cắt khi ghép, mỗi khung thay 25–31 pixel quanh chấm, Kiếm xuống không đổi. Đã xử lý mép tương tự cho Đao, Bút và Cung phải. Cung không tên, dây ngoài ngón. Bút xuống chỉnh pivot X còn 0,515 để mép ngòi không chạm tóc. Không thấy khe rõ giữa ngón và cán, cần đo độc lập giới hạn 1 px. Kiểm thêm Bút xuống khung 2–4 vì nền áo sát ngón thay đổi khi thở. Quạt hơi thon hơn ở vai, tua trắng khuất một phần sau cổ tay, không thấy lộ sọc ngực hoặc che miệng. Không sửa áo. Không có thú cưỡi.
- **Đồng bộ và nhận diện.** Bảy món đo màu ok, đen 0%, sáu viền mới từ #554f50 đến #554f51. Không thấy viền hồng. Đáy thấp nhất y 317,33 ở Thương xuống, không giao lớp đầu theo alpha trên 128. Phân biệt được từng món trên cỏ và đá, dây cung khá mảnh ở cỡ nhỏ. Claude so nét, độ sáng vàng và trọng lượng với Đạo Ảnh, kiểm lại dây và tua trên map.

Đạt thì giao chủ dự án duyệt Phase 1D một lần. Chưa đạt thì giao lại đúng món, hướng và khung. [Game #319](https://github.com/giathanh/van-hon-van-dao/issues/319) chờ #74. [Phase 2 trở đi](../phase-v4.md) và các việc chờ duyệt giữ theo [bảng trạng thái](../../README.md).

Giữ nguyên v4-nam-cam-7, v4-vu-khi-1, v4-nam-cam-6, [các tệp đã khóa](156-claude-sua-cung-but.md#không-được-ghi-đè), trang bị repo game và bộ đang dùng. Không ship hình khi chưa có lệnh “merge V4”.
