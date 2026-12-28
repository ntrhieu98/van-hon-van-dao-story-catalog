# Kiểm ba quái bản 3 và nam V4 hướng phải bản 2 · 27/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm theo [yêu cầu đã giao](79-claude-sua-quai-nam-v4.md) và [prompt ImageGen đã dùng](../prompt-quai-3-nam-2.md). Ảnh và GIF chỉ có ở workspace. Nếu cùng lỗi vẫn còn sau ba lần sửa, giao Chủ dự án quyết theo quy trình tự động.

## [Quái #36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36)

Đã đổi nguồn trong `tools/build-v4.mjs` và dựng [trang duyệt](../../../catalog/duyet-v4.html) với 85 ảnh. Đã xem sáu tư thế mỗi con, kiểm tệp và khung GIF. Claude kiểm lại trên nền sáng, tối ở 3×, cỡ thân đứng, chạy và lấy đà trong 5%, mốc chân và nhịp phát GIF. Chưa đo chắc cỡ thân hay kiểm trong game.

- [Cuồng Lang](../../../assets/imagegen/hieu-ung/quai-v4-3/mob4-desert-2/so-sanh.png) đã lọc viền và thay hurt. Mắt nhắm, miệng khép, chân sát đất. Soi lại chóp bờm, đuôi và xem đầu rụt đủ rõ chưa. Đây là lần sửa viền thứ ba.
- [Sa Hạt](../../../assets/imagegen/hieu-ung/quai-v4-3/mob4-desert-0/so-sanh.png) đã chích quá càng, hạ thấp lúc lấy đà, co càng khi trúng đòn. Bốn chân gần lộ, chân xa khuất. Kiểm lại đốt giáp và chiều dài đuôi, nhất là khi đánh.
- [Cổ Lôi Giao](../../../assets/imagegen/hieu-ung/quai-v4-3/boss4-11/so-sanh.png) **chưa đạt viền 3×**. Còn điểm tím ở bờm trái attack, lọn windup và răng cưa lòng vòng cuộn. Run đã đổi sóng thân. Hurt và down dùng mặt idle xoay nguyên cỡ, giữ bờm và sừng cũ. [Số đo](../../../assets/imagegen/hieu-ung/quai-v4-3/boss4-11/kiem-tra.txt) ở attack sát ngưỡng 5%, cần xác minh vì đây là lần sửa cỡ đầu thứ ba.

## [Nam V4 #54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54)

[Hình que](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-2/right/guide.png) · [So sánh ba nền](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-2/right/so-sanh.png) · [GIF thường](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-2/right/preview-1.gif) · [Chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-2/right/preview-4.gif) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-2/right/measurements.txt)

Chỉ làm hướng phải. Bốn khung đứng và tám khung đi cắt từ cùng sheet cuối, hệ số 0,228. Đo ở alpha trên 127, đứng cao 89–91 px, đi 92–94 px, đáy y=105. Với giả định nhân vật tiến 6 px mỗi khung, mép trái giày trụ ở ba hàng sát đất lùi theo x = 69, 63, 57, 51 ở cả hai nửa chu kỳ. Chưa xác nhận độ trượt trong game. GIF có một vòng đứng 1.600 ms rồi ba vòng đi 640 ms ở tốc độ thường.

Đối chiếu [mẫu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-4/right.png) và [quy cách](../../../docs/nhan-vat-v4.md). Kiểm cỡ đầu trong 3%, chiều cao đứng trong 2%, chân trượt tối đa 2 px, tay đối pha và nối vòng. Đặc biệt xem đầu dịch ngang khi chuyển 2→3 và 7→0, chênh chiều cao đứng sang đi, tua đai walk-5 thấp sát bàn tay và chân gần đi qua ở walk-6. Chưa kiểm gắn vũ khí. Chỉ giao ba hướng còn lại khi hướng phải đạt, giữ các lỗi đã ghi ở bản 79.

## Giữ nguyên

Đợt 2 #36 chờ duyệt đợt 1. Giữ đủ năm việc [chờ duyệt](../../README.md#việc-và-trạng-thái), gồm [icon #10](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/10), hai đề xuất issue game, chân dung, thế giới V3 và quyết định khử ánh hồng tím. Không tạo issue game. Không ghi đè các bản thử quái, icon, nam, mẫu đã duyệt, assets/muse, V3, atlas hay gói đã phát hành. Codex chưa duyệt, commit hoặc phát hành.
