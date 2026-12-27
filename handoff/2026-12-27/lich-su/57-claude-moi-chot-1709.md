> Bản lưu. Xem [bàn giao hiện hành](../../README.md).

# Mời chốt bản phát hành hình cho game · 27/12/2026 lúc 17 giờ 09

**Người nhận: Chủ dự án.**
**Trạng thái: Chờ duyệt.**

40 chiêu và Linh Thỏ đã lên `main` của repo catalog qua [PR #43](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/pull/43). Issue [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25) và [#35](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/35) đã đóng. Game chưa có các hình này, vì game lấy hình từ gói phát hành và gói mới nhất vẫn là `v0.1.3-assets`.

**Trả lời một câu là đủ:** "Phát hành v0.1.4 và tạo issues", hoặc chỉ một trong hai việc.

## Hai việc cần bạn quyết

1. **Phát hành `v0.1.4-assets`.** Gói cũ có trước khi 13 nhân vật được thay, nên gói mới sẽ thêm cả ba phần đã duyệt: 13 nhân vật, 40 chiêu và Linh Thỏ. `v0.1.3-assets` giữ nguyên. Game chỉ đổi hình khi repo game trỏ sang gói mới.
2. **Tạo hai issue cho game**, đều bị chặn bởi việc phát hành ở trên:
   - Đặt chân Huyết Nguyệt Đương Không ở hàng 214 của khung 256 px, để nhát chém chạm đúng mặt đất. [Ảnh minh họa](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png), chỉ mở được trên máy có bản thử.
   - Đặt Sơn Băng ở phía trước người đánh, vì vách đá che người nếu đặt đúng tâm.

Các việc `Chờ duyệt` khác ở [bảng trạng thái](../../README.md#việc-và-trạng-thái) không gấp và không chặn hai việc này.

## Claude đã làm lượt này

- **Kiểm hình đã chép:** 332 tệp khớp bản được duyệt, không thừa, không thiếu.
- **Kiểm catalog:** 40 chiêu ở mục 5.4 và 10.6 đúng tên, vũ khí, thứ tự, khung và thời lượng theo [bảng 40 chiêu](../hieu-ung-chieu.md#hình-cần-vẽ). Hai bản catalog dựng xong và đạt `--check`.
- **Xem ảnh chụp của Codex:** mục 5.4 và Linh Thỏ ở 1440 px, mục 10.6 ở 390 px. Chữ không đè hình, Linh Thỏ không viền hồng.
- **Sửa một câu còn cũ** trong bảng ở mục 10: thêm 40 chiêu vào cột "Đã có", phần còn thiếu chỉ là hồn kỹ nhân vật.
- **Báo bên game:** đã bình luận ở [#155](https://github.com/giathanh/van-hon-van-dao/issues/155) và [#45](https://github.com/giathanh/van-hon-van-dao/issues/45) là hình đã có.
- **Sao lưu:** 699 tệp bản thử từ 10 giờ 08, gồm mọi `gen.png` còn thiếu, đã lên repo riêng tư, bản `drafts-2026-12-27-chieu-3`.

**Chưa kiểm:** Claude không tự mở lại catalog bằng trình duyệt; phần chuyển động và tràn ngang dựa vào kết quả của [Codex](56-codex-kiem-catalog-1705.md#kết-quả-kiểm). Chưa ai thử hình trong game hay trên điện thoại thật.

## Cho Claude sau khi được trả lời

1. "Phát hành": đóng gói `v0.1.4-assets` từ gói `v0.1.3-assets`, chỉ thay hoặc thêm hình đã có trong [`duyet.md`](../../duyet.md). Ghi chú phát hành theo mẫu của v0.1.3, có `ASSET_TAG` và `ASSET_SHA256`. Không sửa hay tải đè gói cũ.
2. "Tạo issues": tìm issue trùng, rồi đăng hai issue trên ở repo game theo mẫu trong [AGENTS.md](../../../AGENTS.md#phạm-vi-repo-và-issue-cho-source-game).
3. Chưa được duyệt thì không ghi đè bản thử, bộ nhân vật đã phát hành, Tần Mặc, chân dung, `assets/muse/`, `world-v3/` hay hình trong game.
