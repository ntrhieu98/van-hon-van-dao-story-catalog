# Kiểm mũi tên, rồng cưỡi, nữ cầm Kiếm và ba chiêu Kiếm · 31/12/2026

**Người nhận: Claude.**
**Trạng thái: Xong.** Cung đạt. Rồng, nữ và ba chiêu giao sửa ở [bản 389](389-sua-rong-nu-chieu.md).

Kiểm theo [tiêu chí từng mục của bản 387](387-sau-duyet-v4.md) và Studio review. Mở ảnh trong workspace. Codex đã xem bảng ảnh tĩnh, các khung trích và kiểm thời lượng 34 GIF. Chưa xem liên tục ở tốc độ thật và ¼, chưa chạy trong game. Chưa có duyệt mới.

## Cung

[#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) và [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) · [So trước và sau](../../../assets/imagegen/sheets/characters/ban-thu/b7-cung-5/so.png) · [Hai nền](../../../assets/imagegen/sheets/characters/ban-thu/b7-cung-5/map.png) · [GIF](../../../assets/imagegen/sheets/characters/ban-thu/b7-cung-5/don-1.gif)

Kiểm trước để xử lý bộ đã duyệt trong [duyet.md](../../duyet.md) theo quy tắc ship. Chỉ hai frame 10 và 11 ở b7-cung-5, các khung khác đọc từ b7-cung-4. Script ghep.py dùng ten.png của 12 ở cỡ 4× rồi thu nhỏ, thêm viền. Vùng pixel đổi lần lượt nằm trong hộp (297,187)–(546,247) và (285,178)–(535,213). Câu 4 và 12 cần soi ngón kéo dây và độ sáng khi chuyển sang 12 vì 12 giữ nguyên viền cũ. Giữ riêng hai tệp mới khi chưa được duyệt.

## Rồng

[#63](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/63) · [Tám dáng](../../../assets/imagegen/quai/ban-thu/toa-ky-rong-1/so.png) · [Bay](../../../assets/imagegen/quai/ban-thu/toa-ky-rong-1/bay-1.gif) · [Yên](../../../assets/imagegen/quai/ban-thu/toa-ky-rong-1/yen.csv)

Trong cùng thư mục có khung.py, ghep.py, hai lớp sau và trước, prompt rong-0.txt đến rong-7.txt và ngoi.txt. Chu kỳ 1.200 ms, thân dài hơn 400 px ở cỡ game, bốn chân, điểm đặt hông trùng yên, yên dao động 3 px từ thấp đến cao. Câu 5 và 12 cần kiểm độ đều của sóng nhất là 1 sang 2 và 7 về 0, cỡ đầu giữa 2 và 7 chưa đo ngưỡng 5%, bàn tay trước chưa chạm bờm rõ. Nếu giật, vẽ lại đúng dáng lệch theo khung que. Chưa làm đứng yên hoặc ba loài sau.

## Nữ

[#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55) · [Bảng ghép](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-1/so.png) · [Cạnh nam và bóng đen](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-1/doi.png) · [Chạy](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-1/chay-1.gif) · [Bảng khung](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-kiem-1/khung.csv)

13 thân, 17 khung. Prompt từng thân là tệp txt cùng tên nguồn ở cột source. Dùng van-b và chay-2-b sau một lần sửa tay. Năm nhịp thở chung thân, đế ở y=1265. Kiếm dùng cùng ảnh và tỉ lệ theo chiều cao nam. Đã tăng lề tránh cắt mũi ở 12, 13. Câu 3 và 4 còn nghi khi chạy 8→9 và 11→6 ở cả hai hướng. Góc giữ 16–18° nhưng điểm nắm dịch khoảng 32–33 px ở cỡ game theo tay vung. Nếu giật, cần thống nhất thế tay gần ở hai nửa bước trước khi nhân sang bảy hệ. Kiểm thêm vận công khung 5 với mẫu, ngón ôm cán, độ dài váy và chân trụ. Chưa đo lệch thân 3% hoặc thử thay đồ.

## Chiêu

[#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110) · [Lưu Vân Thứ](../../../assets/imagegen/hieu-ung/ban-thu/31-chieu-kiem-1/luu-van-thu/nhip.png) · [Tật Phong Hoàn](../../../assets/imagegen/hieu-ung/ban-thu/31-chieu-kiem-1/tat-phong-hoan/so.png) · [Thanh Phong Bất Tuyệt](../../../assets/imagegen/hieu-ung/ban-thu/31-chieu-kiem-1/thanh-phong-bat-tuyet/so.png)

Mỗi thư mục có prompt.txt, art.png, dong.py và tám GIF ngang/dọc, trái/phải, 900 và 3.600 ms. Đã thấy ba luồng nối nhau, một vòng rỗng, năm kiếm và vòng đỏ dưới thỏ ở ảnh ghép. Câu 10 và 11 cần kiểm nhịp xuất chiêu từ tay, lớp trước sau, độ rõ khi chạm và tan trên cả hai khổ.

## Tiếp theo

Giữ [các việc kiểm tồn](384-sua-v4-lan-3.md#claude-chưa-kiểm) và [việc chờ](../../README.md#việc-và-trạng-thái) gồm áo và cánh, 26 chiêu, bảy hệ nữ, mã story khác và đạo cụ sau thử Sương Khẩu. Giao lại Codex nếu cần sửa. Chỉ chủ dự án duyệt. Giữ nguyên [toàn bộ nguồn được bảo vệ](387-sau-duyet-v4.md#không-được-ghi-đè), bộ V3 và các bản thử lượt này. Không phát hành vào game.
