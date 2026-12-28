# PROMPT CHUẨN — VẠN HỒN VẤN ĐẠO
Ngày: 27/12/2026. Repo catalog: ntrhieu98/van-hon-van-dao-story-catalog. Repo game: giathanh/van-hon-van-dao, Phaser 4.3 + Colyseus 0.18 + Express 5 + PostgreSQL, TypeScript/Vite.
Nguyên tắc chung: art/code/tên gốc; game/film tham chiếu chỉ cảm hứng cơ chế/phong cách, không sao chép asset/nhân vật. Không ghi đè bản đã duyệt; bản thử đặt tên riêng, chờ chủ dự án chốt mới thay bản chính. Báo cáo số thật: file gốc, biến thể, khung đạt/chưa đạt. Không thổi điểm.

### Định hướng mỹ thuật

Áp dụng [yêu cầu đồ họa V4](../../docs/do-hoa-v4.md) cho toàn cảnh, gồm độ nét trong game, nhịp giao tranh và tiêu chí nghiệm thu.

- Dùng màu ngọc sáng, kem và vàng ấm. Giữ tương phản rõ ở cỡ nhỏ và tranh guofeng sắc nét. V3 giữ pixel art hiện có. Nhân vật V4 dùng 2D painted theo [quy cách V4](../../docs/nhan-vat-v4.md#nhất-quán-giữa-giao-diện-và-chuyển-động), đối chiếu giao diện với từng bộ khung và kiểm các điểm chuyển động tác.
- Giữ UI gỗ ngọc bo góc theo [#56](https://github.com/giathanh/van-hon-van-dao/issues/56), icon vẽ tay đồng bộ, viền rõ và chữ tiếng Việt đủ dấu. Tránh khung quá dày lấn nội dung, chữ giả và hiệu ứng mờ bẩn.
- Theo số tư thế, số khung và nhịp của từng issue. Khi đứng yên, nhân vật có thể thở nhẹ, tóc và áo chuyển động nhỏ. Hiệu ứng chiêu theo [#155](https://github.com/giathanh/van-hon-van-dao/issues/155) dùng tám khung.
- Giữ nền đất mỗi bản đồ là một tranh liền. Thử parallax ở Vực Khởi Nguyên bằng lớp cảnh sẵn có theo [#222](https://github.com/giathanh/van-hon-van-dao/issues/222). Game xử lý chuyển động camera theo [#221](https://github.com/giathanh/van-hon-van-dao/issues/221), không vẽ sẵn độ phóng vào sprite.

## PROMPT CHO CLAUDE CODE — UPGRADE GAME

Trong repo catalog, chỉ đọc source game để đối chiếu theo [AGENTS.md](../../AGENTS.md). Mọi thay đổi code thực hiện ở repo game theo issue được giao. Đọc nội dung, bình luận, trạng thái và điều kiện mở chặn mới nhất trước khi bắt đầu. Mỗi lượt chỉ xử lý phạm vi issue được giao.

### Các issue nâng cấp ngày 27/12/2026

| Issue game | Phạm vi và cách kiểm |
|---|---|
| [#220](https://github.com/giathanh/van-hon-van-dao/issues/220) Đo hiệu năng | Nên đo trước thay đổi đồ họa. Chạy bản build thật với cache trống, ghi lượng tải và số tệp ở màn đăng nhập, Sương Khẩu và Thiên Phong Sơn. Đo thời gian vào chơi và FPS khi đứng yên, đánh quái. Lưu lệnh đo và bảng kết quả theo issue. Không dùng dung lượng toàn bộ kho ảnh làm lượng tải lần đầu. |
| [#221](https://github.com/giathanh/van-hon-van-dao/issues/221) Camera | Chỉ phóng khi chính người chơi tung chiêu lớn đủ điều kiện. Tối đa 6% trong tổng cộng 0,5 giây, không cộng dồn. Tắt khi giảm chuyển động, hiệu ứng gọn hoặc có cảnh báo boss. Kiểm trả camera về mức 1, điểm chạm và mép hình. |
| [#222](https://github.com/giathanh/van-hon-van-dao/issues/222) Chiều sâu bản đồ | Chỉ thử ở `dapthien`. Dùng lại mây, sao và đảo bay. Lớp xa trôi chậm hơn, lớp gần nhanh hơn mặt đất. Giữ vị trí cổng, vật cản và nhân vật. Kiểm bốn mép, chế độ giảm chuyển động, FPS và clip cùng đường đi. |
| [#223](https://github.com/giathanh/van-hon-van-dao/issues/223) Cài lên màn hình chính | Chờ chủ dự án ghi địa chỉ HTTPS trong bình luận issue. Dùng logo hiện có cho icon 192×192, 512×512 và bản chừa lề cho Android. Kiểm Android Chrome và iPhone Safari, giữ cách mở toàn màn hình cũ. Không thêm chơi ngoại tuyến hoặc tải trước kho hình. |
| [#155](https://github.com/giathanh/van-hon-van-dao/issues/155) Hiệu ứng chiêu, [#45](https://github.com/giathanh/van-hon-van-dao/issues/45) Phong cách, [#46](https://github.com/giathanh/van-hon-van-dao/issues/46) Animation | Chờ hình được chủ dự án duyệt và phát hành. Xem mục "Liên quan đến repo game" trong [prompt Codex](PROMPT-CODEX-VE-BO-SUNG-ASSET.md). |

### Đã có trong game, không làm lại

Đối chiếu bằng cách đọc code `main` tại commit `ac9952d`, chưa chạy game. Kiểm lại nếu `main` đã đổi. Phần nào cần sửa thì tạo issue riêng.

- **Hình:** atlas WebP nạp và giải phóng theo bản đồ, test kiểm viền và vị trí chân.
- **Chuyển động:** đứng, đi, đánh, ra chiêu, trúng đòn và chết trong `poses.ts`.
- **Đồ họa:** bóng đổ, xếp lớp theo chiều dọc, ánh sáng theo giờ, thời tiết, rung màn hình, ba mức hiệu ứng tự động, đầy đủ và gọn.
- **Bản đồ:** nền vẽ liền, vật chặn đường, vị trí NPC và quái ở `src/server/world.ts`. Không ghép lại bằng autotile, không chuyển dữ liệu này sang catalog.
- **UI:** khung gỗ ngọc co giãn, font tiếng Việt, bố cục điện thoại ngang, báo mất kết nối.
- **Mạng:** làm mượt vị trí, server quyết định kết quả, giới hạn đăng nhập, chat và tốc độ di chuyển.

Chỉ dùng lại đối tượng cho tia sáng và số sát thương (object pooling) khi số đo của #220 cho thấy chúng gây giật.

### Kiểm chứng trong repo game

- Đọc README, AGENTS và tài liệu liên quan. Kiểm tra trạng thái Git, ghi kết quả typecheck, test và build trước và sau thay đổi. Giữ Phaser và Colyseus.
- Theo đầy đủ tiêu chí của từng issue. Với [#220](https://github.com/giathanh/van-hon-van-dao/issues/220), [#221](https://github.com/giathanh/van-hon-van-dao/issues/221) và [#222](https://github.com/giathanh/van-hon-van-dao/issues/222), kiểm trên PC và màn hình ngang 812×375. Ghi rõ máy thật hay giả lập, phần chưa kiểm và bằng chứng cần thiết. Không tự triển khai công khai, đẩy code hoặc đổi host.
- Khi thiếu hình, đối chiếu [bàn giao catalog](../../handoff/README.md) và các issue đã có. Giữ nguyên tài sản đã duyệt. Không tự đưa bản thử vào game.
