# Kiểm ba quái bản 2 và 48 khung nam V4 · 27/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Đối chiếu [yêu cầu vòng trước](77-claude-sua-quai-v4.md), [bản chấm](../cham-v4.md) và [prompt đã dùng](../prompt-sua-quai-va-nam-v4.md). Ảnh thử chỉ có ở workspace. Kiểm từng mục, ghi lỗi theo khung rồi giao lại Codex phần chưa đạt. Chưa trình duyệt cả bộ.

## [Quái #36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36)

Đã đổi đường dẫn trong `tools/build-v4.mjs` và chạy `node tools/build-v4.mjs` để dựng [trang duyệt](../../../catalog/duyet-v4.html). Mỗi thư mục có sheet, sáu PNG, ba GIF, ảnh so sánh và prompt. Đã mở ảnh so sánh và kiểm các GIF có nhiều khung. Kiểm lại ở 3×, mốc đất, cỡ thân, hướng đánh và độ liền mạch theo issue.

- [Cuồng Lang](../../../assets/imagegen/hieu-ung/quai-v4-2/mob4-desert-2/so-sanh.png) đã sạch mảnh hồng ở bờm, giật lùi trên bốn chân. GIF chạy hai tư thế còn hơi khựng.
- [Sa Hạt](../../../assets/imagegen/hieu-ung/quai-v4-2/mob4-desert-0/so-sanh.png) đã quay ngang, đuôi chích có bốn bản giáp vàng như lúc đứng. Ngòi mới tới gần mắt, chưa vượt càng. Chân xa khuất một phần, chưa đếm chắc cả tám chân ở mọi khung. Dáng trúng đòn gần giống đứng.
- [Cổ Lôi Giao](../../../assets/imagegen/hieu-ung/quai-v4-2/boss4-11/so-sanh.png) giữ vòng cuộn khi di chuyển, đã bỏ sét và lửa. Chưa đạt ngưỡng 5% theo [ước lượng mắt–mõm](../../../assets/imagegen/hieu-ung/quai-v4-2/boss4-11/kiem-tra.txt) ở windup và hurt. Đã tách lại viền sau lần kiểm 3×, cần soi lại sừng và bờm ở attack. Đo lại cỡ đầu có xét góc nghiêng.

Đợt 2 vẫn chờ chủ dự án duyệt đợt 1.

## [Nam V4 #54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54)

[Xem bốn hướng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-1/bon-huong-1.gif) · [Chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-1/bon-huong-4.gif). Trong mỗi thư mục right, left, down, up có sheet, 4 idle, 8 walk, so-sanh.png và preview-1.gif, preview-4.gif. Hướng phải lấy hàng đứng từ sheet.png và tám bước từ walk-sheet-3.png sau khi sửa đổi bước và quấn chân.

Đã xem trên nền sáng, tối và ảnh bản đồ. Đã kiểm 48 PNG không cụt và không có điểm hồng đậm theo ngưỡng màu. 16 dáng đứng cao 89–90 px ở alpha trên 127, đáy y=105. Đã kiểm thời lượng GIF từng hướng, một vòng đứng 1.600 ms rồi ba vòng đi 640 ms mỗi vòng ở tốc độ thường.

Kiểm theo [quy cách](../../../docs/nhan-vat-v4.md) và [mẫu #48](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/48). Chưa xác nhận cỡ đầu trong 3%, chân trụ trượt tối đa 2 px, điểm nắm vũ khí, nhịp nối vòng và phụ kiện bị tay áo che. Chú ý bước phải rộng hơn trái và đoạn chuyển chân hướng xuống. Chưa chạy trong game hay ghép vũ khí. Chờ duyệt trước các động tác khác.

## Giữ nguyên

Giữ các việc chờ duyệt ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), gồm [icon #10](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/10), hai đề xuất game, chân dung, thế giới V3 và quyết định khử ánh hồng tím. Không tạo issue game. Không ghi đè các bản thử, mẫu nam đã duyệt, assets/muse, V3, atlas hay gói phát hành. Chưa tự duyệt, commit hoặc phát hành.
