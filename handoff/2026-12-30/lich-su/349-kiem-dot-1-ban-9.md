# Kiểm Cầu đá, chibi và tuyệt kỹ bản 9 · 30/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Codex giao nhóm 1 và 2 theo [yêu cầu 348](348-sua-dot-1-lam-tiep.md). Claude kiểm theo Studio review rồi giao tiếp. Chưa duyệt hình.

## Cầu đá và chibi

- [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111) · [Toàn cảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-5/toan.jpg) · [Cọc bắc 400 px](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-5/coc.png) · [Năm chân cọc](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-5/nam-coc.png) · [Khoảng cách](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-5/coc.csv) · [GIF](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-5/di.gif). Câu 8, cọc bắc ở (2035,455). Đo năm tuyến rộng 235 px trong ghep.py, khoảng cách nhỏ nhất từ chân tới tim đường 142,11 px. Dời thêm ba cọc để đủ khoảng trống và tránh tán cây. Đã soi cả năm trên tuyết. Claude kiểm lại đường vẽ và lớp che khi chạy.
- [#106](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/106) · [Cá](../../../assets/imagegen/sheets/characters/ban-thu/chibi-30-7/npc-ngu-phu-0.png) · [Giày](../../../assets/imagegen/sheets/characters/ban-thu/chibi-30-7/npc-ngu-phu-1.png) · [Nắm tay](../../../assets/imagegen/sheets/characters/ban-thu/chibi-30-7/npc-thuong-nhan-0.png) · [Sa Hạt](../../../assets/imagegen/sheets/characters/ban-thu/chibi-30-7/quai-sa-hat-0.png). Trái cũ, phải mới, 6×. Script sua.py kiểm sai khác ngoài vùng sửa bằng 0, các PNG khác giống từng byte. Câu 12, kiểm kỹ đường cong phía phải ngón dưới. Đây là lần ba, nếu vẫn gãy thì chuyển chủ dự án quyết.

## Tuyệt kỹ [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Trong [bản 9](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/), chỉ xem các đầu ra nêu dưới đây. Những bảng cũ chép theo nguồn bản 8 không dùng để chấm.

- Câu 7, 10 · [Kiếm phải](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/co/kiem2-390-0.jpg) · [trái](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/co/kiem2-390-1.jpg). Mũi và nứt lam ở (190,543), boss dời 49 px, có cột sáng phía sau. Kiểm giao điểm mép vòng và hai mặt.
- Câu 6, 10 · [Bách Mạch](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/hoi.jpg) · [ngang 3×](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/truong/noi-1280.png) · [dọc 3×](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/truong/noi-390.png). [Prompt nguyên văn](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/truong/prompt-nhanh.txt) dùng sen.png bản 8 làm mẫu cho [hai nhánh ImageGen](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/truong/nhanh.png). Chỉ cắt, xoay, lật, thu đều. Kiểm đầu rễ mảnh sát vòng nữ và kim trên sen. Hai hướng có số hồi trong co/truong-*.jpg. Các việc còn lại ghép bằng script, không có prompt mới.

[Khung 600–1250 ms](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/tu-luc.jpg) · [Đo chín GIF](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/kiem-dot-1.txt). Đã kiểm 640×360 và 270×584, 2600 ms, nín 150 ms, dừng 90 ms, ngang chậm 10400 ms. Mỗi thư mục có soi-0.jpg ngang, soi-1.jpg dọc, bảng nam-nhip*.jpg hai hướng (Thương trong p2). Trong cham.jpg, mỗi cặp đặt khung GIF bên trái và mẫu bên phải.

- **Đao** · [Ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/dao/dao-ngang.gif) · [¼](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/dao/dao-ngang-1-4.gif) · [Dọc](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/dao/dao-doc.gif) · [So khung chạm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/dao/cham.jpg). Câu 3, 8, 10, 11. Xem lửa chân trời khung 10–17, khe sáng 22–23 và bốn dải thu máu 1900–2300 ms. Dọc, các dải gần nhau dễ lẫn với boss.

- **Quyền** · [Ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/quyen/ngang.gif) · [¼](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/quyen/ngang-cham.gif) · [Dọc](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/quyen/doc.gif) · [So khung chạm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/quyen/cham.jpg). Câu 3, 8, 11. Khung 25 nắm đấm cách boss khoảng 104 px ở ngang 640. Kiểm tay người và thần tướng cùng chạm 1480 ms, đá trồi có lớp đất và nền dọc màu hổ phách.

- **Thương** · [Ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/thuong/thuong-ngang.gif) · [¼](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/thuong/thuong-ngang-cham.gif) · [Dọc](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/thuong/thuong-doc.gif) · [So khung chạm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/thuong/cham.jpg). Câu 3, 4, 7, 11. Kiểm rồng qua năm dáng, nền tím, mũi thương dọc lúc thu và miệng rồng lúc chạm 1400 ms. Chưa đo tự động khoảng hở mặt 20 px và mũi 15 px từng khung. Dùng chuyen-dong.py, bỏ qua phim MKV cũ.

Đã xem bảng khung và ảnh so chạm. Chưa xem chạy liên tục ở hai tốc độ, chưa kiểm game chính, thay đồ câu 9 hay clip làng. Claude kiểm các điểm trên trước khi kết luận.

## Việc tiếp theo

- Nhóm 3 chưa làm trong lượt này. Giữ [D ba làng và A2 sáu hệ](../viec-sau-duyet.md), rồi [L và M](../do-hoa-con-thieu.md) theo [thứ tự và nơi lưu](348-sua-dot-1-lam-tiep.md#thứ-tự). Cung, Quạt, Bút chờ đợt 1 đạt, Trượng chờ rễ đạt. Giữ các việc bị chặn và chờ duyệt trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
- [Hai lựa chọn của chủ dự án](348-sua-dot-1-lam-tiep.md#chủ-dự-án-quyết) vẫn chờ, dùng map bản 5 ở trên. Sau duyệt map mới xin sửa Giếng và Hang ở [game #388](https://github.com/giathanh/van-hon-van-dao/issues/388).
- Không ghi đè ba thư mục thử mới hoặc [các bản được bảo vệ](348-sua-dot-1-lam-tiep.md#không-được-ghi-đè). Chưa có lệnh merge V4. Không thay bộ đang dùng, ghi duyệt hay ship hình.
