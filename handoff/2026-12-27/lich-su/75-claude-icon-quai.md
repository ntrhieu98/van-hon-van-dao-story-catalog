# Vẽ 8 icon nông sản #10, rồi thử ba con quái V4 #36 · 27/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Làm lần lượt hai việc trong phiên chính, không chia subagent.

## Việc 1: icon nông sản

Vẽ một sheet 8 icon theo [#10](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/10): món cần vẽ, prompt và tiêu chí hoàn thành đều nằm trong issue. Một lượt ImageGen.

- **Ảnh mẫu**, ghép thành một ảnh rồi đính kèm, chỉ lấy độ chi tiết, viền và ánh sáng: [Hồi Xuân Đan](../../../assets/muse/reference/items/item4-0.webp), [Ngưng Khí Đan](../../../assets/muse/reference/items/item4-1.webp), [Linh Thảo](../../../assets/muse/reference/items/item4-2.webp), [Linh Ngư](../../../assets/muse/reference/items/item4-5.webp), [Thú Cốt](../../../assets/muse/reference/items/item4-6.webp).
- **Lưu bản thử** vào `assets/imagegen/hieu-ung/nong-san-1/`, thư mục này không lên Git: PNG gốc `sheet.png`, và 8 icon đã tách nền, khung vuông trong suốt 128×128 px.
- **Tên tệp icon** giống game: `i-rau`, `i-carot`, `i-lua`, `i-bap`, `i-trung`, `thit-heo`, `sua-de`, `sua-bo`, đuôi `.png`.
- **Ảnh kiểm** `so-sanh.png`: 8 icon mới cạnh 5 ảnh mẫu, ở cỡ 24, 48 và 128 px, trên nền sáng và nền tối.

## Việc 2: ba con quái V4, đợt 1

Vẽ thử theo [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36): lời nhắc, sáu tư thế, cách đánh và tiêu chí nằm trong issue. Chủ dự án đã chọn vẽ theo V4 và lấy tạo hình của bộ thế giới V3 làm gốc cho ba con này. Đó là chọn tạo hình, chưa phải duyệt hình.

Vẽ Cuồng Lang Sa Mạc trước. Tự kiểm đạt rồi mới vẽ hai con còn lại.

| Con | Ảnh 1, tạo hình gốc | Lưu ý |
|---|---|---|
| Cuồng Lang Sa Mạc, `mob4-desert-2` | [Sói](../../../assets/imagegen/world-v3/review/beasts/mob4-desert-2.webp) | Bỏ dải cát bay quanh người |
| Sa Hạt, `mob4-desert-0` | [Bọ cạp](../../../assets/imagegen/world-v3/review/beasts/mob4-desert-0.webp) | Đủ tám chân, hai càng, một đuôi ở cả sáu tư thế |
| Cổ Lôi Giao, `boss4-11` | [Rồng](../../../assets/imagegen/world-v3/review/beasts/boss4-11.webp) | Bỏ hành tinh, vòng sáng và mảnh bay |

- **Ảnh 3, chỉ lấy nét và màu:** [nam V4 hướng phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-4/right.png). Tham khảo [quy cách V4](../../../docs/nhan-vat-v4.md).
- Ảnh gốc nhìn sang trái, hình mới nhìn sang **phải**.
- **Lưu** vào `assets/imagegen/hieu-ung/quai-v4-1/<mã>/`: PNG gốc `sheet.png`, sáu tư thế đã tách nền `idle`, `run`, `windup`, `attack`, `hurt`, `down`, và GIF di chuyển, ra đòn, gục.
- **Ảnh kiểm** `so-sanh.png`: mỗi con ở cỡ dùng trong game, đứng cạnh nam V4 cao 90 px, trên nền sáng, nền tối và nền bản đồ.

## Đạt khi

- [ ] Đủ các tiêu chí đợt 1 trong [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36), trừ mục chủ dự án duyệt.
- [ ] Đủ các tiêu chí trong [#10](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/10), trừ mục chủ dự án duyệt.
- [ ] Ở 24 px vẫn phân biệt được Sữa Dê với Sữa Bò, Lúa với Bắp.

Xong thì giao Claude kiểm, kèm prompt đã dùng. Không commit, không phát hành.

## Việc khác

- Khung đứng và đi của nam V4, [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54): làm sau, chưa giao ở bản này.
- Đợt 2 của [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) chờ duyệt đợt 1.
- Mẫu nam V4 đã duyệt và đã vào repo, [#48](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/48).
- Các dòng `Chờ duyệt` vẫn ở [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

Các bản thử trong `ban-thu/`, hình đã phát hành, các gói cũ và ảnh mẫu trong `assets/muse/`.
