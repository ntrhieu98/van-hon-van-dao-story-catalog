# Mốc đo trước khi tích hợp V4 · 27/12/2026

Đã chạy bản build của [game main tại c0714f82](https://github.com/giathanh/van-hon-van-dao/tree/c0714f82a4fdf3bda4af4c3a952f893c1fc5acb3) bằng `MEASURE_SECONDS=60 pnpm run measure` trong thư mục tạm. Dùng gói đã cài có dấu phiên bản khớp `scripts/assets.lock` của v0.1.3-assets. Lần khởi động thiếu ảnh ngoài Git đã loại khỏi kết quả. Trong bản trích xuất, lệnh Git của trình đo nhận nhầm mã repo catalog cha. Đã đối chiếu 476 tệp trong src, test/measure.ts, scripts/assets.lock, index.html và vite.config.ts với Git của game, tất cả khớp.

Đây là mốc **trước V4**. Đọc [cách đo](https://github.com/giathanh/van-hon-van-dao/blob/c0714f82a4fdf3bda4af4c3a952f893c1fc5acb3/test/measure.ts). Số thứ hai là FPS trung bình của nhóm 5% khung chậm nhất. Chưa có số phân vị 95 thời gian từng khung, clip, máy di động thật hay trận đông người. Công cụ mô phỏng mạng và CPU, vẫn dùng GPU của máy đo. Có chụp màn hình qua Chrome trong lần đo.

- Trình duyệt: Chrome/159.0.8154.113 (không cửa sổ), WebGL: ANGLE (Apple, ANGLE Metal Renderer: Apple M4, Unspecified Version)
- Máy đo: Apple M4, 10 nhân, 16 GB RAM, Darwin 27.3.0

|  | PC | Điện thoại (giả lập) |
| --- | --- | --- |
| Màn hình | 1920×1080, tỉ lệ điểm ảnh 1 | 812×375, tỉ lệ điểm ảnh 3 |
| Mạng giả lập | 50 Mbps, trễ 20 ms | 9 Mbps, trễ 165 ms |
| Làm chậm CPU | không | 4 lần |
| Tải tới màn đăng nhập | 7,78 MB, 57 file | 7,78 MB, 57 file |
| Tải tới khi vào Sương Khẩu (cộng dồn) | 8,82 MB, 78 file | 8,82 MB, 78 file |
| Tải tới khi sang Thiên Phong Sơn (cộng dồn) | 10,81 MB, 103 file | 10,81 MB, 103 file |
| Mở trang tới lúc hiện form đăng nhập | 0,12 giây | 0,48 giây |
| Mở trang tới lúc hiện đủ nền làng sau form | 1,69 giây | 8,78 giây |
| Bấm "Vào chơi" tới lúc điều khiển được | 0,28 giây | 1,26 giây |
| Mức dự kiến (trung bình / 5% chậm nhất) | 60 / không đặt FPS | 45 / 30 FPS |
| Đứng yên ở Sương Khẩu, 60 giây | 60,0 / 59,2 FPS: **đạt** | 60,0 / 58,9 FPS: **đạt** |
| Đánh quái liên tục, 60 giây | 60,0 / 59,5 FPS: **đạt** | 60,0 / 58,6 FPS: **đạt** |
| Quái hạ được trong lúc đo | 35 | 35 |

## Rà giao diện theo frontend-design

- [PC ở làng](../../assets/imagegen/hieu-ung/kiem-game-v4/pc-full.png) và [PC đánh quái](../../assets/imagegen/hieu-ung/kiem-game-v4/pc-fight.png). HUD gom về rìa nên vẫn thấy hướng đánh. Nét chữ nổi trên nền cỏ nhưng chữ báo chiêu đang tan lẫn với nền, cần xem cả nhịp xuất hiện. Đường đá thẳng cắt vào cỏ và dải tường sát cổng lộ mảng chữ nhật, cần đối chiếu khi lia máy.
- [Điện thoại ở làng](../../assets/imagegen/hieu-ung/kiem-game-v4/phone.png) và [khi đánh](../../assets/imagegen/hieu-ung/kiem-game-v4/phone-fight.png). Ảnh qua phiên chụp riêng có thể lệch vùng nhìn mô phỏng, không suy ra kích thước chữ hoặc lỗi cắt màn hình từ ảnh này. Đo trong DOM lúc đánh thấy canvas thế giới 1600×800 hiển thị 750×375 CSS px trong khung 812×375 DPR 3. Bản đồ nhỏ 192×192 hiển thị 64×64. Cần đo lại khoảng trống sát cạnh phải và kiểm cụm chat, nhiệm vụ, thông tin treo máy có che vùng né hay không.
- Kiểm trong cùng phiên giả lập ở DPR 1–3, so hình gốc và bản nạp qua atlas, cả khi đứng và khi di chuyển. Dùng cùng cảnh trước và sau V4. Với icon, ưu tiên độ rõ của hình chính khi có số lượng ở góc. Với chiến đấu, ưu tiên vùng nhìn quanh người chơi, chữ tiếng Việt và cảnh báo. Chấm riêng độ nét và độ mượt.
