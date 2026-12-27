# Kiểm 12 bản thử Đao, Trượng, Quyền và Cung · 27/12/2026 lúc 09 giờ 54

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Claude kiểm [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25) theo [tiêu chí và mẫu lúc 09 giờ 45](40-claude-giao-0945.md) và [quy cách](../hieu-ung-chieu.md). Hình, prompt và script trong [ban-thu](../../../assets/imagegen/hieu-ung/ban-thu/) chỉ có trên máy. Đếm từ khung 0.

## Bản thử và prompt

| Chiêu | Prompt nguồn | Tuyết và đêm 3× | Chuyển động |
|---|---|---|---|
| Sa Bạo Trảm | [sa-bao-tram-4](../../../assets/imagegen/hieu-ung/ban-thu/sa-bao-tram-4/prompt.txt) | [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/sa-bao-tram-4/tuyet-dem-3x.png) | [GIF](../../../assets/imagegen/hieu-ung/ban-thu/sa-bao-tram-4/chieu.gif) |
| Xuyên Huyệt | [xuyen-huyet-3](../../../assets/imagegen/hieu-ung/ban-thu/xuyen-huyet-3/prompt.txt) | [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/xuyen-huyet-3/tuyet-dem-3x.png) | [GIF](../../../assets/imagegen/hieu-ung/ban-thu/xuyen-huyet-3/chieu.gif) |
| Thất Thủ Quy Nhất | [that-thu-quy-nhat-2](../../../assets/imagegen/hieu-ung/ban-thu/that-thu-quy-nhat-2/prompt.txt) | [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/that-thu-quy-nhat-2/tuyet-dem-3x.png) | [GIF](../../../assets/imagegen/hieu-ung/ban-thu/that-thu-quy-nhat-2/chieu.gif) |
| Thanh Vụ | [thanh-vu-3](../../../assets/imagegen/hieu-ung/ban-thu/thanh-vu-3/prompt.txt) | [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/thanh-vu-3/tuyet-dem-3x.png) | [GIF](../../../assets/imagegen/hieu-ung/ban-thu/thanh-vu-3/chieu.gif) |
| Sơn Hoành | [son-hoanh-2](../../../assets/imagegen/hieu-ung/ban-thu/son-hoanh-2/prompt.txt) | [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/son-hoanh-2/tuyet-dem-3x.png) | [GIF](../../../assets/imagegen/hieu-ung/ban-thu/son-hoanh-2/chieu.gif) |
| Sơn Băng | [son-bang-2](../../../assets/imagegen/hieu-ung/ban-thu/son-bang-2/prompt.txt) | [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/son-bang-2/tuyet-dem-3x.png) | [GIF](../../../assets/imagegen/hieu-ung/ban-thu/son-bang-2/chieu.gif) |
| Định Căn | [dinh-can-2](../../../assets/imagegen/hieu-ung/ban-thu/dinh-can-2/prompt.txt) | [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/dinh-can-2/tuyet-dem-3x.png) | [GIF](../../../assets/imagegen/hieu-ung/ban-thu/dinh-can-2/chieu.gif) |
| Linh Tiễn | [linh-tien-1](../../../assets/imagegen/hieu-ung/ban-thu/linh-tien-1/prompt.txt) | [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/linh-tien-1/tuyet-dem-3x.png) | [GIF](../../../assets/imagegen/hieu-ung/ban-thu/linh-tien-1/chieu.gif) |
| Truy Hồn Tiễn | [truy-hon-tien-1](../../../assets/imagegen/hieu-ung/ban-thu/truy-hon-tien-1/prompt.txt) | [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/truy-hon-tien-1/tuyet-dem-3x.png) | [GIF](../../../assets/imagegen/hieu-ung/ban-thu/truy-hon-tien-1/chieu.gif) |
| Vạn Tiễn Tề Phát | [van-tien-te-phat-1](../../../assets/imagegen/hieu-ung/ban-thu/van-tien-te-phat-1/prompt.txt) | [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/van-tien-te-phat-1/tuyet-dem-3x.png) | [GIF](../../../assets/imagegen/hieu-ung/ban-thu/van-tien-te-phat-1/chieu.gif) |
| Phong Hành Thuật | [phong-hanh-thuat-1](../../../assets/imagegen/hieu-ung/ban-thu/phong-hanh-thuat-1/prompt.txt) | [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/phong-hanh-thuat-1/tuyet-dem-3x.png) | [GIF](../../../assets/imagegen/hieu-ung/ban-thu/phong-hanh-thuat-1/chieu.gif) |
| Xuyên Vân Thần Tiễn | [xuyen-van-than-tien-1](../../../assets/imagegen/hieu-ung/ban-thu/xuyen-van-than-tien-1/prompt.txt) | [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/xuyen-van-than-tien-1/tuyet-dem-3x.png) | [GIF](../../../assets/imagegen/hieu-ung/ban-thu/xuyen-van-than-tien-1/chieu.gif) |

## Điểm cần kiểm

- `repair40.py` lấy Sa Bạo Trảm 2, lấp cát soi gương và nối lưỡi ở khung 2, 5. Xem chỗ chuyển màu ở lưỡi dưới. Vệt mờ ngoài cùng ở khung 2, 3 cách mép 15/192 px khi đo alpha ≥ 40. Giữ sáu khung khác từ bản 2.
- Xuyên Huyệt 3 lấy bản 2, đậm nửa đầu châm ở khung 1–2, bỏ gai ở 3 và 5, giữ chấm tròn và nối vòng bằng cung đối xứng. Thất Thủ Quy Nhất 2 dùng nguồn bản 1, mặt nạ đa giác đặc ở 0–5, giữ tia văng ở 5. Kiểm chỗ ghép của bảy thuẫn khi khép kín.
- Thanh Vụ chỉ vẽ lại ô 5 theo khung 4 bản 2, kiểm ba vệt rời. Sơn Hoành, Sơn Băng và Định Căn mỗi chiêu lấy tám ô cùng một sheet nền trong. Kiểm thuẫn ba đỉnh quét ngang, vách tách bốn phiến và sáu rễ. Xem chân vách khi đổ và độ khác nhau giữa hai khung 4–5 của rễ. `ridge40.py` thêm bóng núi, `amber40.py` thêm sao.
- Cung dùng `bow40.py` và script trong từng thư mục. Đếm số tên và lông vũ, xem hướng bay vòng về tâm, vòng mây bị kéo đi và mức che nhân vật.
- Vạn Tiễn khung 3 bổ sung mũi rơi thứ tư bằng một mũi từ cùng ô. Khung 4–5 có chín mũi cắm, dáng gần nhau, khác vòng gió và vệt sáng. Phong Hành khung 5 có ba lông mỗi bên và đã bỏ vòng gió ở hai khung tan. Xuyên Vân khung 3–4 còn mây nhạt qua mép tóc. Sơn Băng che người nếu đặt đúng tâm, cần kiểm vị trí phía trước người đánh.
- [So sánh 12 chiêu trên tuyết và đêm](../../../assets/imagegen/hieu-ung/ban-thu/kiem-12-chieu-40.png) theo thứ tự bảng trên, mỗi hàng ba chiêu. Cả 12 GIF đúng thời lượng, trắng tối đa 4,85%. Bốn atlas khớp 160/160 khung.

## Bảng kiểm

| Bộ | Năm chiêu | Atlas | Đo | Nhân vật 80 px |
|---|---|---|---|---|
| Đao | [Bản 4](../../../assets/imagegen/hieu-ung/ban-thu/dao-nam-chieu-4.png) | [2048×1024](../../../assets/imagegen/hieu-ung/ban-thu/dao-atlas-4.png) | [40 khung](../../../assets/imagegen/hieu-ung/ban-thu/dao-atlas-4.txt) | [W, E, R](../../../assets/imagegen/hieu-ung/ban-thu/dao-w-e-r-4.png) |
| Trượng | [Bản 3](../../../assets/imagegen/hieu-ung/ban-thu/truong-nam-chieu-3.png) | [2048×1024](../../../assets/imagegen/hieu-ung/ban-thu/truong-atlas-3.png) | [40 khung](../../../assets/imagegen/hieu-ung/ban-thu/truong-atlas-3.txt) | [W, E, R](../../../assets/imagegen/hieu-ung/ban-thu/truong-w-e-r-3.png) |
| Quyền | [Bản 2](../../../assets/imagegen/hieu-ung/ban-thu/quyen-nam-chieu-2.png) | [2048×1024](../../../assets/imagegen/hieu-ung/ban-thu/quyen-atlas-2.png) | [40 khung](../../../assets/imagegen/hieu-ung/ban-thu/quyen-atlas-2.txt) | [W, E, R](../../../assets/imagegen/hieu-ung/ban-thu/quyen-w-e-r-2.png) |
| Cung | [Bản 1](../../../assets/imagegen/hieu-ung/ban-thu/cung-nam-chieu-1.png) | [2048×1024](../../../assets/imagegen/hieu-ung/ban-thu/cung-atlas-1.png) | [40 khung](../../../assets/imagegen/hieu-ung/ban-thu/cung-atlas-1.txt) | [W, E, R](../../../assets/imagegen/hieu-ung/ban-thu/cung-w-e-r-1.png) |

`review40.py` xuất ảnh và đo trực tiếp, bỏ bước nhuộm xanh điểm xám. `check40.py` kiểm tệp, tám khung khác nhau, thời lượng và vùng trắng. `atlas40.py` so từng ô RGBA với WebP. Đã xem ảnh tĩnh. Chưa thử trong game hay xem GIF chạy liên tục.

Nếu chưa đạt, giao Codex đúng khung lỗi và áp dụng giới hạn ba lần sửa cùng lỗi. Khi Quyền và Cung đạt thì giao tiếp Quạt, Thương, Bút theo từng bộ. Chủ dự án duyệt chung khi vẽ xong. Giữ nguyên mọi bản thử cũ, các chiêu đã đạt, hai R đã duyệt, bộ nhân vật đã phát hành, Tần Mặc, chân dung chờ duyệt, Muse và `world-v3/`. Chưa sao lưu các bản thử từ 02 giờ 36. Giữ [các việc chờ khác](../../README.md#việc-và-trạng-thái) và đề xuất đặt chân Huyết Nguyệt ở hàng 214/256, chờ lệnh đăng issue game.
