# Phase 1B · Kiểm nam đứng thở bản 4 · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) theo [bốn lỗi và tiêu chí lần sửa cuối](141-claude-phase-1b-ban-4.md). Claude tự xem cả hai tốc độ, ghi kết quả theo bảy câu studio. Nếu đạt thì mời chủ dự án duyệt 1B. Nếu còn lỗi thì giao chủ dự án chọn kèm ảnh và vị trí lỗi, không có lần sửa thứ tư. Chưa mở [1C](168-claude-xin-duyet-tay-cung.md) hay Phase 2. Giữ việc bị chặn và chờ duyệt theo [bảng trạng thái](../../README.md).

## Bản thử cục bộ

Trong [dung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/dung/), xem [GIF trên map](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/dung/map-1.gif), [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/dung/map-4.gif) và [16 khung trên nền tông môn](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/dung/tren-map.png). So đai ×5 [hướng xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/dung/down-dai.png) và [hướng phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/dung/right-dai.png), mỗi nhóm bốn khung có bản 3 trên, bản 4 dưới. [Kiếm và Thương](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/dung-trang-bi/kiem-thuong.png) có hai GIF cùng thư mục.

Dùng dáng 1A bản 5. ImageGen vẽ bù theo [prompt xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/dung/down-prompt.txt) và [prompt phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/dung/right-prompt.txt), cùng thư mục có ảnh gốc, mặt nạ và kết quả. ImageGen vẫn giữ gấu nên lấy thêm mẫu vải quần bên dưới để bù phần khuất. Giữ hai sheet bản 3 cho nếp ngực. Tách lớp 1080 px trong `lop/`, gồm hai thân bỏ tay phải và hai tay riêng. Hướng phải tay trái bị che hoàn toàn. Tay dịch theo mốc bàn tay, chuyển dần về vai bằng nội suy thay cho phép xoay cứng cả tay.

## Codex đã kiểm

- Xem từng khung. Đầu nhấc 11 px, hạ 1 px, chớp mắt hướng xuống khung 5. Hai GIF map đủ tám khung 280 và 1120 ms. Chênh lệch màu trung bình khi nối 7 về 0 nhỏ nhất vòng.
- Vùng đai khung 3–5 không còn mảng xám và nơ bị kéo thành sừng. Đai, khóa và nơ dịch chung tối đa 4 px. Ở cỡ 90 px không thấy phồng ngang đùi khung 3–6. Kiểm kỹ thêm mép quần phải và đường tiếp giáp tua với áo khi gấu lay xa nhất ở khung 4–5.
- Đo tâm lớp dải theo alpha, bù độ nhấc đai, tại y 185, 200, 215, 236. Khung 5 lệch 1,29 / 3,33 / 5,93 / 10,31 px hướng xuống, hướng phải chỉ khác mốc thứ ba 5,92 px. Xem `down/lech.txt` và `right/lech.txt`. Gấu áo lay tối đa 8 px.
- `checks.txt` ghi 16/16 khung giữ vùng lòng bàn tay theo mốc và giày đứng yên trong vòng. `vi-tri.csv` giống hệt bản 3. Mốc đỉnh đầu khớp bản 3, màu sau ghép lớp có sai số nhỏ ở viền. `net.txt` có 16/16 dòng ok. Trang bị đi theo tay, thế nắm cán thuộc [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74). Thú cưỡi không áp dụng.

Chưa xem GIF chạy liên tục, chưa kiểm trong game ([game #319](https://github.com/giathanh/van-hon-van-dao/issues/319)). Chưa được chủ dự án duyệt. Giữ nguyên [các tệp cấm ghi đè](141-claude-phase-1b-ban-4.md#không-được-ghi-đè) và bản thử này. Không đưa hình V4 vào main trước lệnh “merge V4” theo [luật phase](../phase-v4.md).
