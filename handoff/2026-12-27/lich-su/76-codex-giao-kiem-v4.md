# Kiểm đồ họa V4 đợt 1 và chất lượng hiển thị trong game · 27/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Chủ dự án yêu cầu chấm chất lượng hình và độ mượt dựa trên source game hiện tại. Mục tiêu **từng mục đạt 9–10/10**. Chấm độc lập, có quyền cho điểm thấp hơn. Không lấy điểm trung bình che lỗi. Với mục thiếu bằng chứng ghi “chưa kiểm”, chưa kết luận đạt. Chủ dự án giữ quyền duyệt.

## Bản thử cần mở

- [Catalog ngoại tuyến](../../../catalog/duyet-v4.html), dựng lại bằng `node tools/build-v4.mjs` trên máy có ảnh thử. [Prompt đã dùng](../prompt-dot-1-v4.md) và [đầu bài](75-claude-icon-quai.md).
- [#10](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/10) · [8 nông sản cạnh 5 icon cũ](../../../assets/imagegen/hieu-ung/nong-san-1/so-sanh.png). Kiểm trên hai nền ở 24, 48, 128 px. Kiểm lại số lượng đè lên hình, nhận diện hai loại sữa và lúa với bắp. Đối chiếu [game #141](https://github.com/giathanh/van-hon-van-dao/issues/141).
- [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) · [Cuồng Lang](../../../assets/imagegen/hieu-ung/quai-v4-1/mob4-desert-2/so-sanh.png), [Sa Hạt](../../../assets/imagegen/hieu-ung/quai-v4-1/mob4-desert-0/so-sanh.png), [Cổ Lôi Giao](../../../assets/imagegen/hieu-ung/quai-v4-1/boss4-11/so-sanh.png). Mỗi thư mục có sheet, sáu PNG và ba GIF. Đối chiếu [game #46](https://github.com/giathanh/van-hon-van-dao/issues/46). Xem hướng, chân, giáp, tỉ lệ thân trong ba tư thế đầu (sai lệch tối đa 5%), độ bám chân và khoảng hở. Sa Hạt đã sửa chân và đòn chích, cần kiểm lại góc nhìn từ trên so với sói.
- Codex đã xem ảnh so sánh. Nền lấy từ `src/client/nen/dapthien.webp`. Cỡ đứng ước tính theo chiều cao vùng ảnh atlas 240 × 0,36 hoặc 0,55, đặt cạnh nam cao 90 px. GIF chỉ minh họa nhịp giữa các tư thế. Một dáng chạy chưa chứng minh chu kỳ bước mượt. Chưa đo sai lệch thân theo mốc giải phẫu, chưa tích hợp V4.

## Đánh giá trên source

Đọc [kết quả rà giao diện](../../../docs/kiem-game-v4.md), [phép đo](../do-game-v4.md) và [yêu cầu V4](../../../docs/do-hoa-v4.md). Kiểm lại SHA của `main` bên game khi nhận, ghi phần thay đổi từ bản đã đo. Tách hai cột “game hiện tại” và “bản V4”. Chỉ chấm độ mượt V4 khi có build nạp đúng ảnh và clip trong game. Không dùng FPS bản cũ thay cho V4.

| Mục chấm riêng | Bằng chứng cần trả về |
|---|---|
| Nhân vật và NPC | Cùng góc 90 px, tóc, tay, áo, chân trụ, hướng nhìn và nhịp chuyển trạng thái |
| Map | Đường đi, vật che, ưu tiên thị giác khi camera bám và đổi zoom |
| Kỹ năng | Đòn trúng, hụt, chặn và ngắt, đúng điểm chạm và vùng né |
| Hiệu ứng | Thử nhiều chiêu đồng thời, còn thấy mục tiêu và dấu báo địch |
| Animation quái và người | Xem tốc độ thật và ¼, chỉ khung bị giật, trượt, lệch neo hoặc sai cấu tạo |
| Icon và tranh | So bản gốc với bản sau nạp, kiểm cạnh ảnh và độ rõ ở cỡ dùng thật |
| UI/UX | Rà theo frontend-design, chữ đủ dấu, tương phản, phản hồi thao tác, màn hẹp, giảm chuyển động |
| Độ nét và độ mượt | PNG 100%, clip, FPS trung bình và nhóm khung chậm, thiết bị, DPR và zoom |

Mỗi điểm kèm đường dẫn, ảnh hoặc mốc clip, lỗi cụ thể và cách kiểm lại. 9 khi đáp ứng tiêu chí và chỉ còn tiểu tiết trang trí. 10 khi không còn lỗi quan sát được trong các cảnh kiểm. Mờ chủ thể, sai giải phẫu, giật nhịp, che vùng né hoặc thao tác bị chặn đều dưới 9. Trả lỗi ảnh cho Codex kèm vị trí và prompt. Với game, tìm issue trùng cả mở và đóng, liệt kê đề xuất còn thiếu rồi chờ chủ dự án. Không sửa source game.

## Việc tiếp nối

- [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) đứng và đi nam V4 sẵn sàng cho Codex sau đợt này. Dùng [mẫu đã duyệt #48](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/48) và [quy cách](../../../docs/nhan-vat-v4.md). Đợt 2 #36 chờ chủ dự án duyệt đợt 1.
- Giữ [các dòng chờ duyệt](../../README.md#việc-và-trạng-thái) gồm chân dung V3, thế giới V3 và viền hồng tím của bốn nhân vật.
- Không ghi đè bản thử, mẫu nam, hình Muse, bộ V3, atlas hay gói phát hành. Không tự duyệt, commit hoặc phát hành.
