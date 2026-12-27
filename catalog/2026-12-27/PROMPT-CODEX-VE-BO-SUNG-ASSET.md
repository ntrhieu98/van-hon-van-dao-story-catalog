# PROMPT CHUẨN — VẠN HỒN VẤN ĐẠO
Ngày: 27/12/2026. Repo catalog: ntrhieu98/van-hon-van-dao-story-catalog. Repo game: giathanh/van-hon-van-dao, Phaser 4.3 + Colyseus 0.18 + Express 5 + PostgreSQL, TypeScript/Vite.
Nguyên tắc chung: art/code/tên gốc; game/film tham chiếu chỉ cảm hứng cơ chế/phong cách, không sao chép asset/nhân vật. Không ghi đè bản đã duyệt; bản thử đặt tên riêng, chờ chủ dự án chốt mới thay bản chính. Báo cáo số thật: file gốc, biến thể, khung đạt/chưa đạt. Không thổi điểm.

### Định hướng mỹ thuật

- Dùng màu ngọc sáng, kem và vàng ấm. Giữ tương phản rõ ở cỡ nhỏ, splash guofeng sắc nét và pixel art gameplay ít nhiễu.
- Giữ UI gỗ ngọc bo góc theo [#56](https://github.com/giathanh/van-hon-van-dao/issues/56), icon vẽ tay đồng bộ, viền rõ và chữ tiếng Việt đủ dấu. Tránh khung quá dày lấn nội dung, chữ giả và hiệu ứng mờ bẩn.
- Theo số tư thế, số khung và nhịp của từng issue. Khi đứng yên, nhân vật có thể thở nhẹ, tóc và áo chuyển động nhỏ. Hiệu ứng chiêu theo [#155](https://github.com/giathanh/van-hon-van-dao/issues/155) dùng tám khung.
- Giữ nền đất mỗi bản đồ là một tranh liền. Thử parallax ở Vực Khởi Nguyên bằng lớp cảnh sẵn có theo [#222](https://github.com/giathanh/van-hon-van-dao/issues/222). Game xử lý chuyển động camera theo [#221](https://github.com/giathanh/van-hon-van-dao/issues/221), không vẽ sẵn độ phóng vào sprite.

## PROMPT CHO CODEX — VẼ BỔ SUNG ASSET

### Trước khi vẽ

1. Đọc [quy tắc repo](../../AGENTS.md), [bàn giao mới nhất và bảng trạng thái](../../handoff/README.md), issue được giao và ảnh đính kèm. Kiểm tra thư mục bản thử để tiếp tục phần đang dở.
2. Chỉ làm phần được giao và đã đủ điều kiện. Dùng bàn giao hiện hành để xác định phiên bản và phạm vi cần sửa. Ưu tiên tiêu chí cụ thể của issue và mẫu đã duyệt hơn định hướng chung về phong cách, số khung, kích thước và nhịp.
3. Dùng ImageGen để vẽ. Lưu từng bản thử riêng theo nơi bàn giao chỉ định. Giữ nguyên bản cũ, bộ đang dùng và các tệp được bảo vệ. Chỉ chủ dự án duyệt hình. Không commit hoặc phát hành hình chưa duyệt.

### Việc tại ngày 27/12/2026

Đối chiếu lại trạng thái trước mỗi lượt. Bảng này giúp chọn việc khi được giao xử lý backlog.

| Issue catalog | Phạm vi và điều kiện |
|---|---|
| [#35 Linh Thỏ](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/35) | Ưu tiên đầu tiên, làm được ngay. Vẽ sáu tư thế trên một PNG 3 cột × 2 hàng theo mẫu Linh Hồ. Kiểm ở khoảng 50 px, kèm ảnh so với bản cũ và GIF chạy, đánh, trúng đòn. |
| [#36 Quái và boss](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) | Chờ chủ dự án duyệt quái và boss thế giới V3. Sau đó chỉ thử Cuồng Lang Sa Mạc, Sa Hạt và Cổ Lôi Giao. Chờ duyệt ba mẫu trước đợt 2. |
| [#25 Hiệu ứng 40 chiêu](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25) | 38 chiêu đã qua vòng kiểm. Claude đang kiểm Bát Môn Kim Tỏa 2 và Tinh La 2. Chỉ sửa phần được giao lại. |
| [#17 Nhân vật V3](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17) | Bộ 13 nhân vật đã phát hành, chờ chủ dự án quyết định đóng issue. |
| [#8 Tranh lớn](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/8), [#9 NPC](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/9), [#10 Thú và vật phẩm](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/10), [#11 UI](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/11) | Chờ duyệt thế giới V3 rồi rà lại phần còn thiếu. |

### Liên quan đến repo game

- Game [#45](https://github.com/giathanh/van-hon-van-dao/issues/45) chờ catalog #17 và #35. Game [#46](https://github.com/giathanh/van-hon-van-dao/issues/46) chờ catalog [#13](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/13) và #36. Game [#155](https://github.com/giathanh/van-hon-van-dao/issues/155) chờ chủ dự án duyệt hình #25.
- Các issue game [#220](https://github.com/giathanh/van-hon-van-dao/issues/220)–[#223](https://github.com/giathanh/van-hon-van-dao/issues/223) chưa yêu cầu vẽ mới. Bản thử parallax dùng lại cảnh hiện có, còn biểu tượng cài ứng dụng lấy từ logo hiện tại.

### Tiêu chuẩn theo loại hình

- **Nhân vật người trong gameplay** dùng pixel art tiên hiệp, thân 4,5–5 đầu. Giữ chiều cao pixel và đường chân nhất quán trong nhóm, neo chân trụ, giữ vũ khí cùng phía. Khi đi, vẽ đủ hai chân, bước nhỏ, tay vung đối pha chân, hạn chế lộ đế giày. Ở cột đứng, hai chân khép và chạm đất.
- **Thú và quái** giữ giải phẫu từng loài, hướng nhìn, màu, sừng, giáp và vũ khí. Với #35 và #36, phân biệt sáu tư thế đứng, di chuyển, lấy đà, ra đòn, trúng đòn và gục. Cỡ thân ở ba tư thế đầu lệch không quá 5%. Thú bốn chân có thể rời đất khi chạy. Sinh vật bay và rồng không chân dùng mốc thân để căn khung. Với #36, để game thêm hạt linh khí khi chết.
- **Hiệu ứng #25** dùng đúng tám khung mỗi chiêu theo [bảng mô tả chiêu](../../handoff/2026-12-27/hieu-ung-chieu.md). Thể hiện rõ tụ lực, ra đòn, chạm và tan thành mảnh sáng. Kiểm hình riêng, chất liệu và màu hệ trên nền sáng, tuyết và đêm.
- **Splash** dùng guofeng 6,5–7 đầu cho màn hình nhân vật, loading và chân dung lớn. Giữ đúng tạo hình trong truyện. Không dùng thay sprite gameplay.
- **UI #11** theo mẫu `splash-ui` gỗ tối, ngọc và viền vàng của issue. Tách từng món, để trống lòng khung, giữ cạnh thẳng giữa các góc để co giãn 9-slice. Chủ dự án đã chốt giữ gỗ ngọc ngày 27/12/2026, không vẽ kính mờ.

### Xuất và kiểm tra

1. Dùng nền phẳng `#FF00FF` cho sprite cần tách nền hoặc nền đen cho FX dùng chế độ hòa trộn Screen. Chừa lề quanh toàn bộ hình, kể cả tóc, tai, đuôi và vũ khí. Không chồng ô, bóng đổ, hào quang thừa, chữ, chữ giả, đường kẻ hay watermark.
2. Giữ PNG gốc ở độ phân giải cao nhất, không cắt hay đổi cỡ. Lưu prompt thực tế và ảnh tham chiếu hoặc liên kết. Dùng script tách nền và cắt bản sao theo biên từng hình, tránh cắt lưới đều làm cụt chi tiết.
3. Dùng script đếm khung, đo cỡ thân, độ lệch điểm neo và so màu giữa các khung. Mở ảnh để đối chiếu với mẫu và kiểm viền hồng trên nền sáng, tối. Kiểm riêng các tư thế co người hoặc rời đất để tránh nhầm thay đổi dáng với thay đổi tỉ lệ.
4. Với chuyển động, xuất GIF đúng nhịp yêu cầu. Xem ở cỡ thật trong game, tốc độ thường và 1/4. Kiểm điểm nối của chuyển động lặp, dáng dừng và khung cuối của động tác một lần.
5. Tự kiểm rồi sửa phần lỗi trước khi báo đạt. Nếu bị chặn hoặc cùng một lỗi vẫn còn sau ba lần sửa, giữ bản thử, ghi vị trí lỗi và số lần sửa. Trong vòng tự động, giao chủ dự án quyết định theo quy tắc repo.
6. [Bàn giao](../../handoff/README.md) cho Claude kiểm độc lập khi vẽ xong. Kèm prompt, đường dẫn bản thử, số file gốc, biến thể, khung đạt và chưa đạt, số đo, phần đã kiểm và chưa kiểm. Phân biệt kết quả tự kiểm với quyết định duyệt của chủ dự án.
