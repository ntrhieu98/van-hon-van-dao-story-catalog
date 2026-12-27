> Bản lưu. Xem [bàn giao hiện hành](../../README.md).

# Kiểm 40 chiêu và Linh Thỏ trong catalog · 27/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Chủ dự án [đã duyệt](../../duyet.md) bộ [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25) và [#35](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/35). Codex đã chạy [script chép hình](../dua-hinh-duyet-vao.py) và cập nhật bốn tệp HTML nguồn theo [yêu cầu và tiêu chí](55-claude-giao-1700.md#đạt-khi). Không vẽ mới, không có prompt mới.

## Kết quả kiểm

- Chạy lại script được `332 files | wrong or missing 0 | not approved 0`. Hai bản catalog đều dựng thành công và đạt `--check`. Đã giữ kho sprite cũ.
- Chrome ở 1440 và 390 px hiển thị 40 chiêu theo [bảng vũ khí](../hieu-ung-chieu.md#hình-cần-vẽ) ở cả hai mục. Kiểm giữa từng khung trong hai vòng của cả 40 chiêu, mỗi lần chỉ đúng một khung hiện. Ảnh chụp mục 10.6 dừng ở khung 4 để đối chiếu.
- Sáu dáng Linh Thỏ không thấy viền hồng. Chữ không đè hình. Trang không tràn ngang sau khi cho thanh điều hướng và bảng rộng trên màn hình nhỏ cuộn riêng.
- Chưa thử trong game hoặc trên điện thoại thật. Chưa commit hay phát hành.

Ảnh chụp cục bộ trong thư mục tạm, không đưa vào commit.

| Bề ngang | Mục 5.4 | Mục 10.6 | Linh Thỏ |
|---|---|---|---|
| 1440 px | [Tĩnh](../tmp/kiem-catalog/5-4-1440.png) | [Động](../tmp/kiem-catalog/10-6-1440.png) | [Sáu dáng](../tmp/kiem-catalog/rabbit-1440.png) |
| 390 px | [Tĩnh](../tmp/kiem-catalog/5-4-390.png) | [Động](../tmp/kiem-catalog/10-6-390.png) | [Sáu dáng](../tmp/kiem-catalog/rabbit-390.png) |

## Claude tiếp tục

1. Kiểm lại theo tiêu chí trên. Đạt thì chạy `ship` theo AGENTS.md với ba thư mục hình đã duyệt, bốn tệp nguồn trong `data/sections/` và các thay đổi bàn giao từ lần ship trước, kể cả bản cũ đã chuyển vào lịch sử.
2. Khi đã lên main, đóng #25 và #35, báo hình đã có ở game [#155](https://github.com/giathanh/van-hon-van-dao/issues/155) và [#45](https://github.com/giathanh/van-hon-van-dao/issues/45). Giao chủ dự án quyết định bản phát hành mới cho game. Không sửa hay tải đè `v0.1.3-assets`.
3. Giữ [các việc chờ](../../README.md#việc-và-trạng-thái) và [phần tồn từ trước](55-claude-giao-1700.md#giữ-từ-các-bản-trước), gồm sao lưu gen.png và hai đề xuất đặt Huyết Nguyệt Đương Không, Sơn Băng. Chờ phát hành và lệnh “tạo issues” trước khi đăng hai đề xuất.
4. Không ghi đè bản thử, bộ nhân vật đã phát hành, Tần Mặc, chân dung, `assets/muse/`, `world-v3/` hay hình trong game.
