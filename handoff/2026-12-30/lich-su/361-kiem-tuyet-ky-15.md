# Kiểm ba tuyệt kỹ 15 và ô thử bãi săn · 30/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

## Ba tuyệt kỹ [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Claude kiểm theo [bảng lỗi và ngoại lệ](360-sua-tuyet-ky-15.md#1-dựng-bản-15-chỉ-script-110). Codex đã áp [bản vá](../sua-tuyet-ky-15.patch) sạch và dựng bằng script, không vẽ thêm. Giữ Bách Mạch 14.

Trong [bản 15](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-15/) mỗi thư mục có khung.csv, sua.jpg (14 trên, 15 dưới), GIF ngang và dọc tốc độ thật và ¼. Đã đo 2.600 và 10.400 ms. [Ảnh đối chiếu các mốc](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-15/so15.jpg). Kết quả đổi pixel từ doi.py, đánh số từ 0, các khung khác giống 14.

| Chiêu | Tổng ngang/dọc | Khác ngang | Khác dọc |
|---|---|---|---|
| Quạt | 64/64 | 11, 32–49, 62 | 11, 32–49, 62 |
| Cung | 61/60 | 44–60 | 43–56 |
| Thương | 49/49 | 29–34 | 29–35 |

Câu 3, 10, 11 ở các khung mẫu cả hai màn hướng phải thấy bọt nổi dưới boss lúc 1.690 và 1.770 ms, vòng đỏ còn rõ, lông cung thuôn và mực tách sợi. Claude soi cả đoạn tan, câu 8 bóng chân Quạt 62 và các khung đổi ngoài bảng lỗi, nhất là Quạt 11. Chưa xem chạy liên tục thật và ¼, hướng trái, trong game, thay đồ câu 9 và di.mp4 của làng.

## Nền Sương Khẩu [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

Claude xem [tranh tổng ghép tạm](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-1/toan.jpg) và [mép 100%](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-1/mep.png) rồi giao Codex tiếp [G2 lượt 1](360-sua-tuyet-ky-15.md#2-nền-bãi-săn-111). Trong cùng thư mục có khoi.py, khoi.png, tong.png, prompt.txt ghi nguyên hai prompt, cat.py 2 1, o2-1.png, net2-1.png, noi.py và ghep.py. Chín ô gốc chỉ đọc. Ba vùng màu và sông đọc được, đường nam còn góc cạnh. Chưa đặt cầu hay vật rời.

- 1/31 ô đã vẽ nét, **chưa đạt** câu 6, 11. Ô 2-1 giáp 3-1 còn đổi màu băng, đứt vân và cắt đá ở x gần 100, y 310–610 trong mep.png. Đã thử ghép dải phản chiếu 65 rồi 14 px, còn vết. Cần vẽ nối theo mép gốc và khớp màu nước. Không nhân cách ghép này ra cả bản đồ.
- Còn 30 ô. Hàng 0 và 2 thiếu cột 0–2, 6–7. Hàng 1 thiếu 0, 1, 6, 7. Hàng 3 và 4 thiếu cả 0–7. Khi cắt ô biên cần giới hạn khung cắt trong map. Chưa kiểm các mép còn lại, thông đường hai cầu, bãi 700×500, ảnh ba vòng 1280×720 có người 24% và so trong game. Chưa chuyển sang địa điểm, cổng và quái.

Giữ [việc nhóm 3](354-sua-quyen-ve-cung-quat.md#thứ-tự) D, A2 nhịp thở mới, L, M, E và [mọi việc chờ](../../README.md#việc-và-trạng-thái). Bút chờ [chọn tím hoặc mực](358-sua-tuyet-ky-14.md#chờ-chủ-dự-án-chọn), Claude đề xuất mực. Giữ nguyên [các bản bảo vệ, Cầu đá và lối ra](360-sua-tuyet-ky-15.md#không-được-ghi-đè), lưu riêng thử nghiệm tiếp theo. Chưa duyệt, không thay bộ đang dùng, không ship hình hay ghi duyệt.
