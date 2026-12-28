# Kiểm hiển thị V4 theo source game

Đối chiếu [main c0714f82](https://github.com/giathanh/van-hon-van-dao/tree/c0714f82a4fdf3bda4af4c3a952f893c1fc5acb3), [ảnh chụp và số đo](../handoff/2026-12-27/do-game-v4.md) với [tiêu chí V4](do-hoa-v4.md). Game đang dùng bộ cũ. Các so sánh V4 trong catalog là thử nghiệm độc lập.

| Vị trí trong src/client | Nhận xét và phép kiểm |
|---|---|
| [hud.css dòng 308–317](https://github.com/giathanh/van-hon-van-dao/blob/c0714f82/src/client/hud.css#L308-L317) | Ô túi và ảnh chi tiết dùng pixelated. [Ảnh so ở 24 px](../assets/imagegen/hieu-ung/kiem-game-v4/view375.png) cho thấy răng cưa ở rau, lúa và quai xô. Lọc auto giữ được đường cong và khối ở cỡ nhỏ. Đề xuất thử auto riêng cho ảnh painted ở DPR 1, 2, 3, giữ cách hiển thị V3. |
| [farm.ts dòng 212](https://github.com/giathanh/van-hon-van-dao/blob/c0714f82/src/client/farm.ts#L212) | Bong bóng dùng ảnh 24×24 trên cảnh Phaser. So trực tiếp với ô HTML cùng cỡ, nhất là hai loại sữa. CSS túi đồ không quyết định lọc ảnh trong canvas. |
| [main.ts dòng 1504](https://github.com/giathanh/van-hon-van-dao/blob/c0714f82/src/client/main.ts#L1504) | Canvas cao 800, FIT, roundPixels, antialias và LINEAR_MIPMAP_LINEAR. Kiểm kích thước vùng vẽ thực sau FIT. Chụp khi đứng và khi camera dịch chậm để phân biệt nhòe do phóng với rung do làm tròn vị trí. |
| [monster-tex.ts](https://github.com/giathanh/van-hon-van-dao/blob/c0714f82/src/client/monster-tex.ts) và [main.ts](https://github.com/giathanh/van-hon-van-dao/blob/c0714f82/src/client/main.ts#L780-L801) | Tỉ lệ quái thường 0,36 và boss 0,55. Chuẩn hóa theo mốc thân và chân trước khi đưa ảnh cắt vào atlas. Game có nhánh trúng đòn chỉ chớp màu khi đang đánh. Kiểm đúng tình huống trước khi báo thiếu tư thế. |
| [animator.ts](https://github.com/giathanh/van-hon-van-dao/blob/c0714f82/src/client/animator.ts) | Có giới hạn tạo khung mỗi nhịp và bộ nhớ đệm. Kiểm lần đầu gặp quái, lần quay lại, nhiều loại cùng màn và chế độ giảm chuyển động. Đo trước và sau khi nạp bộ mới. |
| [skill-fx.ts](https://github.com/giathanh/van-hon-van-dao/blob/c0714f82/src/client/skill-fx.ts) | Có nạp trước ảnh chiêu, các lớp sáng và tween. So lần phát đầu với lần sau, kiểm lúc nhiều lớp cộng sáng trên nền cát, khi mục tiêu đổi hướng và khi ngắt chiêu. |

Ưu tiên đối chiếu các đầu việc [#141](https://github.com/giathanh/van-hon-van-dao/issues/141), [#46](https://github.com/giathanh/van-hon-van-dao/issues/46), [#220](https://github.com/giathanh/van-hon-van-dao/issues/220) và [#276](https://github.com/giathanh/van-hon-van-dao/issues/276). Đây là các điểm kiểm, chưa xác nhận là lỗi của bản game tích hợp V4.
