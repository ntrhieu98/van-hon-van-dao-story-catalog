# Nữ Kiếm bản 3 và rà soát hình cốt truyện · 31/12/2026

**Người nhận: Claude.**
**Trạng thái: Xong.** Chuyển phần kiểm sang [bản 392](392-kiem-40-ma-story.md).

Chủ dự án yêu cầu sửa phần chưa đạt và cho subagent kiểm hình còn thiếu trong cốt truyện. [Trang xem chung](../xem-ban-thu.html) mở bản 3 mặc định, chọn bản 2 để so. [Kết quả rà soát cốt truyện](../ra-soat-story.md) dùng để xếp việc, chưa phải lệnh vẽ hàng loạt.

## Nữ Kiếm · [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55)

Lần giao sửa thứ hai. [Bản 2 trên, bản 3 dưới](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-3/truoc-sau.png) · [Sáu thân](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-3/than.png) · [Cán và ngón tay](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-3/tay.png) · [Bảng khung](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-3/khung.csv).

- Câu 2, 3, 4, 12. Tại cỡ 90 px, khoảng cách lớn nhất giữa 15 cặp điểm nắm giảm từ 16,9 xuống 4,44 px ở cặp 7 và 9. Sau làm tròn tọa độ trên khung 167 × 123 là 4,47 px. Góc kiếm giữ 17° suốt sáu bước. Đã căn theo cổ và nắm tay trên thân liền, giữ mốc tiếp đất. Giữ nguyên nửa dưới ảnh nguồn bản 1 trước khi ghép, gồm gấu váy và ủng. Phần vải phía trên sát tay có thay đổi. Kiểm tiếp cổ tay, đầu nhún và chân trụ khi chạy thật.
- Câu 6–8. Phiên chính và subagent đã xem hai hướng trên bảng khung, tay nắm đúng cán. Tay xa ở 9–11 dễ chìm vào tóc, cần xem trên nền tối. Vận công giữ −78° để hở mặt. Đã sửa GIF vận công trên map theo CSV. Kiểm thời lượng từng khung của 16 GIF ở hai tốc độ, hai hướng và hai nền. Chạy 500/2000 ms, vận công 1000/4000 ms.
- Nguồn trong [thư mục bản 3](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-3/). Khung 8 dùng [prompt hạ tay](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-3/chay-2-b.txt) rồi [sửa ngón](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-3/nam-tay.txt). Khung 10 dùng [prompt sửa thế tay](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-3/chay-4.txt) sau khi loại bản đảo tay. Khung 9 và 11 dùng lại hình bản 2. Để kiểm lại trong thư mục thử, chạy lần lượt align.py, ghep.py, xem.py, check.py và verify.py bằng Python 3.

## Claude kiểm tiếp

Giữ các việc của [bản 390](390-kiem-rong-nu-chieu-boss.md) gồm rồng [#63](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/63), ba chiêu Kiếm [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110) và hai boss. Xem tiêu chí, các lỗi đóng gói và việc chờ trong [báo cáo V4](../ra-soat-do-hoa.md). Chưa xem chuyển động liên tục trong game, thay đồ, bóng chân, va chạm, độ lệch thân 3% và [các việc tồn](384-sua-v4-lan-3.md#claude-chưa-kiểm).

Chưa nhân ra bảy hệ nữ, 26 chiêu, rồng đứng và ba loài cưỡi khác. Còn phác áo, cánh, nhân vật story và đạo cụ rời ba làng theo [bảng việc](../../README.md#việc-và-trạng-thái). Claude kiểm studio độc lập trước khi trình chủ dự án. Giữ nguyên bản 3, mọi nguồn bảo vệ ở bản 390 và các bộ đã duyệt. Không phát hành hình thử, không sửa game hay đăng issue game.
