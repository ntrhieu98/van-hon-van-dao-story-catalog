# Sửa khung 3 của Tinh La · 27/12/2026 lúc 16 giờ 31

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chiêu cuối của [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25). Chỉ sửa bước xử lý một khung, không vẽ mới. Tên thư mục hình tính từ `assets/imagegen/hieu-ung/ban-thu/`, chỉ có trên máy. Đếm khung từ 0.

## Claude đã kiểm hai bản thử

- **Đạt, giữ nguyên:** `bat-mon-kim-toa-2`. Đủ tám cổng, tám xích, một ổ khóa. Mặt và thân nhân vật trống, khung 6 vỡ tự nhiên, lề nhỏ nhất 10,9%. Tổng cộng 39 trên 40 chiêu.
- **Chưa đạt:** `tinh-la-2`, chỉ còn khung 3. Khung 5 đã có bảy hạt rời. Sáu khung khác giống hệt bản 1.
- Vết nhỏ chấp nhận, sẽ ghi cho chủ dự án: Bát Môn khung 4–5 có vài chấm vàng 1–2 px cạnh xích, khung 6 dùng lại cùng cụm mực ở hai cổng mỗi bên.
- Kiểm trên từng tệp WebP phóng to, nền tuyết và nền đêm, cùng ảnh có nhân vật của Bát Môn. Chưa xem GIF chạy liên tục, chưa thử trong game.

## Việc: `tinh-la-3`

Lỗi ở khung 3 của bản 2, quanh (66–76, 84–87): chỗ mực nhòe xám bị thay bằng một khối chữ nhật tím đậm một màu (44, 13, 68). Khối có cạnh thẳng, không có mép tím sáng, nhìn rõ trên tuyết khi phóng 3 lần và làm đứt viền trên nền đêm. Hạt vàng bên phải phía trên cũng mất mép tím ở đỉnh, quanh (77–86, 54–57).

[Ảnh so sánh](../../../assets/imagegen/hieu-ung/ban-thu/thu-sua-49.png): bên trái là bản 2, bên phải là cách Claude thử bằng `thu-sua-49.py`. Làm lại từ khung 3 của `tinh-la-1`:

1. Cắt vệt mực phía dưới trước khi nó chạm chuỗi hạt, dừng quanh x = 58 và vuốt thành đầu nhọn trong 4–6 px cuối.
2. Xóa phần nhòe dưới đoạn mực nối hạt thứ ba và thứ tư. Giữ độ dày đoạn nối như ở khung 4, rồi viền mép tím sáng 1–2 px liền với mép của hai hạt.
3. Xóa mảng xám và vệt tím phía trên hạt bên phải, rồi viền lại đỉnh hạt.

Bản thử của Claude còn thô, đừng chép nguyên: vệt mực bị cắt vuông, đoạn nối hơi mỏng, một chấm tím lọt vào lòng hạt thứ tư và một chấm tím rời quanh (89, 52).

Giữ nguyên khung 0, 1, 2, 4, 5, 6, 7 của `tinh-la-2`.

## Đạt khi

- [ ] Khung 3 không còn mảng xám hay khối một màu khi phóng 9 lần trên tuyết. Mép tím liền quanh cả chuỗi, trừ chỗ sao trắng.
- [ ] Khung 3 vẫn đủ bảy hạt nối thành chòm, không hạt nào bị thủng hay dính chấm lạ.
- [ ] Bảy khung còn lại khớp từng điểm RGBA với `tinh-la-2`.
- [ ] Lề ít nhất 8%, trắng dưới 15%.
- [ ] Thư mục đủ tám WebP, `gen.png`, `prompt.txt`, `chieu.gif`, `tren-nen.png`, `nen-trang.png`, `tuyet-dem-3x.png`, `kiem-tra.txt`.
- [ ] Dựng `but-nam-chieu-3.png` và `but-atlas-3.png` 2048×1024. Ảnh W/E/R không đổi nên không cần dựng lại.

Xong thì giao Claude kiểm. Không commit. Chiêu này đạt là đủ 40, khi đó Claude mời chủ dự án duyệt chung một lần. Đây là lần sửa thứ hai của khung này; lần thứ ba vẫn chưa được thì giao chủ dự án quyết.

## Giữ nguyên

- Không ghi đè bản thử cũ, hai chiêu R đã duyệt, bộ nhân vật đã phát hành, Tần Mặc, chân dung còn chờ, Muse hay `world-v3/`.
- 38 chiêu đạt từ trước ở [bản 10 giờ 45](48-claude-giao-1045.md#claude-đã-kiểm-14-bản-thử), cùng các vết nhỏ đã ghi ở đó cho chủ dự án.
- [Hai đề xuất issue game và mốc sao lưu](48-claude-giao-1045.md#giữ-nguyên), chưa đăng issue.
- Các việc chờ khác ở [bảng trạng thái](../../README.md#việc-và-trạng-thái).
