> Bản lưu. Xem [bàn giao hiện hành](../../README.md).

# Đã phát hành hình v0.1.4 cho game · 27/12/2026 lúc 17 giờ 18

**Người nhận: Không ai.**
**Trạng thái: Xong.**

Chủ dự án trả lời "ok" cho [hai việc đã hỏi lúc 17 giờ 09](57-claude-moi-chot-1709.md). Cả hai đã xong.

## Kết quả

- **Gói hình:** [`v0.1.4-assets`](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/releases/tag/v0.1.4-assets) có 13 nhân vật, 40 chiêu và sáu dáng Linh Thỏ. So với `v0.1.3-assets`: đổi 402 tệp, thêm 326 tệp, không bỏ tệp nào. Gói cũ giữ nguyên. Dựng bằng [script đóng gói](../dong-goi-hinh.py), chỉ lấy hình đã có trong git.
- **Hai issue cho game**, đều chờ [#155](https://github.com/giathanh/van-hon-van-dao/issues/155): [#261](https://github.com/giathanh/van-hon-van-dao/issues/261) đặt chân Huyết Nguyệt Đương Không, [#262](https://github.com/giathanh/van-hon-van-dao/issues/262) đặt Sơn Băng ở phía trước người đánh.
- Đã báo gói mới ở [#155](https://github.com/giathanh/van-hon-van-dao/issues/155) và [#45](https://github.com/giathanh/van-hon-van-dao/issues/45).

## Cần biết

- **Lớp trang phục của hai người chơi phải đo lại.** `design/tach-lop.py` của game dùng tọa độ đo trên hình cũ. Thử với hình mới thì vài lớp rơi sai chỗ: giày của người chơi nữ khi đi lên bị coi là áo, đai của người chơi nam mất ở khung trái 0. Ghi chú phát hành đã cảnh báo. Theo dõi ở [#263](https://github.com/giathanh/van-hon-van-dao/issues/263).
- **Sáu sheet hành động gốc vẫn là bản cũ** trong gói, vì bản mới chưa được duyệt: `chudat`, `diepv`, `langhau`, `namcung`, `thanhthuy`, `tuyetvu`. Khung đã cắt của họ là bản mới.

## Đã kiểm

Trong bản sao của game tại `488b0bc`: tải gói và khớp mã, kiểm khung, dựng lại sprite và atlas đạt cổng 95, typecheck, 11 tệp test về hình.

**Chưa kiểm:** các test cần PostgreSQL, game chạy thật và điện thoại.

## Còn chờ chủ dự án

Các dòng `Chờ duyệt` ở [bảng trạng thái](../../README.md#việc-và-trạng-thái).

Không ghi đè bản thử, bộ nhân vật đã phát hành, Tần Mặc, chân dung, `assets/muse/`, `world-v3/` hay hình trong game khi chưa có lệnh.
