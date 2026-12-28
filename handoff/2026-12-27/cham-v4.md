# Chấm V4 đợt 1 và hiển thị trong game · 27/12/2026

Người chấm: Claude. Game `main` vẫn ở `c0714f82`, không đổi so với [bản đã đo](do-game-v4.md). Ngưỡng đạt từng mục là 9/10, không lấy trung bình. Game chưa nạp ảnh V4 nên mọi mục V4 trong game là **chưa kiểm**.

## Bản thử trong catalog

| Bản thử | Điểm | Lỗi và cách kiểm lại |
|---|---|---|
| Tám icon nông sản [#10](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/10) | 9, chờ chủ dự án duyệt | Nhận ra được ở 24 px có số `99` đè góc, trên nền sáng và tối. Hai loại sữa, lúa và bắp phân biệt được. Không còn điểm ảnh hồng. Tiểu tiết: huy hiệu dê nhòe ở 24 px. |
| Cuồng Lang | 7,5 | Mảnh hồng ở bờm (`run`, `windup`, `attack`, `hurt`). `hurt` đứng hai chân kiểu người. GIF chỉ có đứng và phi hết sải nên giật. |
| Sa Hạt | 5 | Đủ 8 chân, 2 càng, 1 đuôi ở cả sáu hình, nhưng nhìn thẳng từ trên, khác góc 3/4 của hình gốc và của sói. Đuôi ở `attack` dài gần gấp đôi. |
| Cổ Lôi Giao | 7,5 | Đầu ở `run` to hơn `idle` khoảng 7%, `windup` khoảng 13% (đo tay). `hurt` thêm sét xanh. `attack` có lưỡi lửa rời. GIF đổi hẳn dáng cuộn nên giật. |

## Theo mục

| Mục | Game hiện tại | Bản V4 |
|---|---|---|
| Nhân vật và NPC | Chưa kiểm (chỉ có ảnh tĩnh) | Chưa kiểm |
| Map | 7, dưới ngưỡng: ở [ảnh PC](../../assets/imagegen/hieu-ung/kiem-game-v4/pc-fight.png), đường lát đá và dải tường xám gần cổng kết thúc bằng cạnh thẳng, cắt ngang cỏ. Kiểm lại khi lia máy. | Chưa kiểm |
| Kỹ năng | Chưa kiểm | Chưa kiểm |
| Nhiều hiệu ứng cùng lúc | Chưa kiểm | Chưa kiểm |
| Animation quái và người | Chưa kiểm (chưa có clip) | Xem bảng trên, chưa đạt |
| Icon và tranh | Chưa chấm. [Bản đo](../../docs/kiem-game-v4.md) ghi icon vẽ tay bị răng cưa vì `pixelated` | Icon 9, chưa kiểm sau khi nạp vào game |
| UI/UX | Chưa kiểm (ảnh điện thoại giả lập chưa đủ tin để kết luận) | Chưa kiểm |
| Độ nét và độ mượt | FPS đạt mức dự kiến ([60 giây mỗi cảnh](do-game-v4.md)). Độ nét chưa chấm | Chưa kiểm |

## Đề xuất cho repo game, chờ chủ dự án

Chưa tạo hay sửa issue nào.

1. Bổ sung vào [#141](https://github.com/giathanh/van-hon-van-dao/issues/141): icon vẽ tay dùng lọc `auto` thay `pixelated`. Bị chặn bởi catalog #10.
2. `fix(map): làm mềm mép đường lát đá và tường ở Sương Khẩu`. Không bị chặn. Tìm issue trùng chưa thấy.
