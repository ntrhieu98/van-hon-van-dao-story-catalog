# Kiểm bộ nhân vật đã thay và tám bản thử chiêu · 27/12/2026 lúc 08 giờ 23

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

## Nhân vật · [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17)

Kiểm theo [tiêu chí thay bộ](../thay-bo-nhan-vat.md#đạt-khi) và [danh sách duyệt](../../duyet.md). Kiểm riêng thẻ của 11 người và mục 10 trên nền sáng và tối, nhất là viền hồng, quầng sáng và tỉ lệ khi chuyển động. Khi đạt, Claude rà ngoại lệ trong `.gitignore` cho đúng danh sách đã duyệt rồi chạy `ship` theo AGENTS.md. Chỉ đưa hình đã duyệt vào đợt này.

- Codex đã đối chiếu bản sao nhan-vat, chân dung Tịch Dao và review/frames trong [thư mục dự phòng](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat-v3-cu/) trước khi thay. Đã thay 13 sheet đi, 5 sheet hành động và chân dung Tịch Dao. [README nhân vật](../../../assets/imagegen/sheets/characters/README.md) ghi rõ dùng khung đã căn.
- `thay-bo.py` báo `384 PNG, 220 WebP | wrong or missing 0 | not approved 0`. Cả 52 tệp Tần Mặc giữ nguyên từng byte. Toàn bộ 416 khung trang duyệt khớp với frames. Đã mở [trang duyệt](../../../assets/imagegen/sheets/characters/review/index.html) trên Chrome, thấy đủ 14 người trên nền sáng và tối.
- Hai catalog dựng và qua `--check`. Mỗi bản nhúng đúng nội dung 240 WebP nhân vật. Chrome giải mã đủ 1.999 và 2.041 thẻ ảnh, không lỗi. Chưa soi bằng mắt mọi tư thế trong hai catalog.

## Chiêu · [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25)

Kiểm theo [yêu cầu từng chiêu và lỗi A–D](34-claude-thay-bo-0815.md) và [quy cách](../hieu-ung-chieu.md). Mở các GIF ở tốc độ thật. Kiểm đường đi của ánh bạc, độ rõ của sao trên tuyết, nhịp xoay bốn lưỡi Đao và mặt nhân vật trong W, E. Nếu còn lỗi, giao lại đúng khung. Nếu đạt, giao Codex vẽ Trượng rồi lần lượt các vũ khí còn lại, tổng cộng 30 chiêu. Chủ dự án duyệt chung khi vẽ xong.

- [Năm chiêu Kiếm](../../../assets/imagegen/hieu-ung/ban-thu/kiem-nam-chieu-2.png) · [W và E](../../../assets/imagegen/hieu-ung/ban-thu/kiem-w-e-2.png) · [Atlas](../../../assets/imagegen/hieu-ung/ban-thu/kiem-atlas-2.png) · [Số đo](../../../assets/imagegen/hieu-ung/ban-thu/kiem-atlas-2.txt). [Tật Phong Hoàn trên tuyết 6×](../../../assets/imagegen/hieu-ung/ban-thu/tat-phong-hoan-2/tuyet-6x.png) đã hết khe cắt ngang hàng 96. Các nét hở lúc tụ và mảnh rời lúc tan vẫn theo hình nguồn. Phong Hồi có mũi ở x = 80, 122, 163, 168 trong khung 1–4. Thanh Phong Bất Tuyệt có năm kiếm viền xanh, năm dải chuyển lên. Lưu Vân Thứ giữ sao và vụn bản 5, vệt phản sáng giới hạn theo thân băng, đậm nhất 56%.
- [Năm chiêu Đao](../../../assets/imagegen/hieu-ung/ban-thu/dao-nam-chieu.png) · [W và E phủ người cao 80 px](../../../assets/imagegen/hieu-ung/ban-thu/dao-w-e.png) · [Atlas](../../../assets/imagegen/hieu-ung/ban-thu/dao-atlas.png) · [Số đo](../../../assets/imagegen/hieu-ung/ban-thu/dao-atlas.txt). Bán Nguyệt cao tối đa 76 px. Mõm sói tiến qua x = 103, 140, 164, 172. Sa Bạo Trảm dùng lần vẽ thứ hai, đã mở rộng lòng vòng theo chiều dọc và chỉnh góc khung 3–4. Chân người mẫu ở hàng 136 cho W, 153 cho E. Vỏ đá che một phần gấu áo và chân khi khép, không che đầu và thân trên.
- Đã đọc lại cả hai atlas 2048×1024, khớp 40/40 khung mỗi bộ, đủ thời lượng GIF, biên trống và vùng trắng dưới 15%. Cả 48 khung Q, W, E có 0 điểm xám theo ngưỡng đã giao. Chưa kiểm chuyển động liên tục trong game hoặc trên điện thoại. Chưa đo riêng từng sao có sẵn trong ảnh gốc.
- Prompt đã dùng nằm cạnh từng GIF. Ba chiêu sửa bằng script giữ prompt nguồn. [luu-van-thu-6](../../../assets/imagegen/hieu-ung/ban-thu/luu-van-thu-6/prompt.txt) · [phong-hoi-2](../../../assets/imagegen/hieu-ung/ban-thu/phong-hoi-2/prompt.txt) · [tat-phong-hoan-2](../../../assets/imagegen/hieu-ung/ban-thu/tat-phong-hoan-2/prompt.txt) · [thanh-phong-bat-tuyet-2](../../../assets/imagegen/hieu-ung/ban-thu/thanh-phong-bat-tuyet-2/prompt.txt) · [ban-nguyet-1](../../../assets/imagegen/hieu-ung/ban-thu/ban-nguyet-1/prompt.txt) · [cuong-lang-dot-1](../../../assets/imagegen/hieu-ung/ban-thu/cuong-lang-dot-1/prompt.txt) · [sa-bao-tram-1](../../../assets/imagegen/hieu-ung/ban-thu/sa-bao-tram-1/prompt.txt) · [huyet-nham-luyen-the-1](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nham-luyen-the-1/prompt.txt).

## Giữ nguyên

Không ghi đè bản thử cũ, hai chiêu R đã duyệt, bộ nhân vật vừa thay, chân dung còn chờ, Muse, world-v3 hay Tần Mặc. Không phát hành chiêu thử. Các bản thử từ 02 giờ 36 chưa được sao lưu riêng. Giữ [các việc chờ duyệt và bị chặn](../../README.md#việc-và-trạng-thái), kể cả #8–11, #12–13 và đề xuất issue game [đặt chân Huyết Nguyệt ở hàng 214/256](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png) chờ lệnh đăng.
