# Kiểm quái bản 4 và nam hướng phải bản 3 · 27/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm theo [yêu cầu 81](81-claude-sua-quai-4-nam-3.md) và [tiêu chí 79](79-claude-sua-quai-nam-v4.md). [Prompt đã dùng](../prompt-quai-4-nam-3.md).

## [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) · Ba quái

- [Sa Hạt](../../../assets/imagegen/hieu-ung/quai-v4-4/mob4-desert-0/so-sanh.png) và [Cuồng Lang](../../../assets/imagegen/hieu-ung/quai-v4-4/mob4-desert-2/so-sanh.png) chỉ thay hurt. Đã đối chiếu năm PNG còn lại từng con với bản 3, giống từng byte. Kiểm hai càng khép và đầu sói gập sát chân khi trúng đòn.
- [Cổ Lôi Giao](../../../assets/imagegen/hieu-ung/quai-v4-4/boss4-11/so-sanh.png) tách lại từ sheet 2, giữ vùng mặt hurt và down bản 3. Đã phục hồi đáy windup, mỗi PNG chỉ còn một vùng alpha liên thông. [Khung đi](../../../assets/imagegen/hieu-ung/quai-v4-4/boss4-11/move.gif) chỉnh độ uốn thân bằng script. [Phóng 3×](../../../assets/imagegen/hieu-ung/quai-v4-4/boss4-11/windup152434.png) còn vài điểm sần ở lòng vòng cổ và gần bờm. Kiểm lại trên sáng và tối, nhất là windup và attack.
- Đã đổi đường dẫn trong tools/build-v4.mjs và dựng [trang duyệt](../../../catalog/duyet-v4.html) với 85 ảnh. Viền sói và cỡ đầu rồng vẫn chờ chủ dự án. Đợt 2 chờ duyệt đợt 1.

## [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) · Nam hướng phải

[12 khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-3/right/so-sanh.png) · [GIF](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-3/right/preview-1.gif) · [chậm 4×](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-3/right/preview-4.gif) · [số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-3/right/measurements.txt).

Đã vẽ lại tay, tô tối chân xa, căn theo mặt và chỉnh riêng phần chân bằng script. Alpha trên 127, mép phải ở y 29–35 nằm trong x 68–70 khi đi. Đỉnh đầu đứng y 15–16, đi 15–17. Mép trái đế trụ ở hai hàng y 104–105 lần lượt x 70, 63, 58, 53 và 69, 64, 58, 53. Sai tối đa 1 px so với dãy 70, 64, 58, 52. Đây là ước lượng từ khung tĩnh. Kiểm đổi chân, tay sau, tua đai và nhịp nối 7→0. Chỉ giao ba hướng kia sau khi hướng phải đạt, giữ danh sách lỗi bản 79.

Đã giải mã đủ 11 GIF, chưa xem phát động hoặc thử trong game. Giữ các việc chờ duyệt trong [bảng](../../README.md). Lỗi lặp ba lần giao chủ dự án. Không ghi đè bản thử cũ, nong-san-1, v4-nam-4, assets/muse, V3, atlas hay gói đã phát hành. Chưa duyệt, không đưa hình vào Git, không tạo issue game.
