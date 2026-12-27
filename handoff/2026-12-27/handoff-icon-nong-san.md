# Vẽ 8 icon nông sản, #10 · 27/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

## Việc cần làm

Vẽ một sheet 8 icon theo [#10](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/10): món cần vẽ, prompt và tiêu chí hoàn thành đều nằm trong issue. Một lượt ImageGen, không chia subagent.

- **Ảnh mẫu**, ghép thành một ảnh rồi đính kèm, chỉ lấy độ chi tiết, viền và ánh sáng: [Hồi Xuân Đan](../../assets/muse/reference/items/item4-0.webp), [Ngưng Khí Đan](../../assets/muse/reference/items/item4-1.webp), [Linh Thảo](../../assets/muse/reference/items/item4-2.webp), [Linh Ngư](../../assets/muse/reference/items/item4-5.webp), [Thú Cốt](../../assets/muse/reference/items/item4-6.webp).
- **Lưu bản thử** vào `assets/imagegen/hieu-ung/nong-san-1/`, thư mục này không lên Git: PNG gốc `sheet.png`, và 8 icon đã tách nền, khung vuông trong suốt 128×128 px.
- **Tên tệp icon** giống game: `i-rau`, `i-carot`, `i-lua`, `i-bap`, `i-trung`, `thit-heo`, `sua-de`, `sua-bo`, đuôi `.png`.
- **Ảnh kiểm** `so-sanh.png`: 8 icon mới cạnh 5 ảnh mẫu, ở cỡ 24, 48 và 128 px, trên nền sáng và nền tối.

## Đạt khi

- [ ] Đủ các tiêu chí trong [#10](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/10), trừ mục chủ dự án duyệt.
- [ ] Ở 24 px vẫn phân biệt được Sữa Dê với Sữa Bò, Lúa với Bắp.

Xong thì giao Claude kiểm, kèm prompt đã dùng. Không commit, không phát hành.

## Việc khác

- Quái và boss V4, [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36): chờ chủ dự án chọn tạo hình gốc, chưa vẽ.
- Mẫu nam V4 đã duyệt và đã vào repo, [#48](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/48). Bộ chuyển động V4 chưa giao.
- Các dòng `Chờ duyệt` vẫn ở [bảng trạng thái](../README.md#việc-và-trạng-thái).

## Không được ghi đè

Các bản thử trong `ban-thu/`, hình đã phát hành, các gói cũ và ảnh mẫu trong `assets/muse/`.
