# Kiểm viền tay, cổ tay Bút và Bách Mạch · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Claude kiểm độc lập theo [bản 277](277-claude-sua-vien-tay-va-bach-mach.md) và [Studio game](../../../AGENTS.md#studio-game-review-đồ-họa). Bản thử cục bộ, chưa duyệt. Lượt này chỉ ghép lớp bằng script, không có prompt mới. [Nguồn hình và prompt cũ](276-codex-kiem-ong-tay-chuoi-va-hai-r.md).

## A. Áo vải

[#98](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/98) · Kiểm câu 9 và 12. So vai, dưới khuỷu Thương và Trượng, hai cạnh bọc tay Kiếm và Đao, vòng bạc và chỗ nối bàn tay ở cả tám thế.

29-17 · [Thương 6×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-17/thuong-tay-6x-xam.png) · [Đao 6×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-17/dao-tay-6x-sang.png) · [Bút 6×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-17/but-tay-6x-toi.png) · [Kiểm tra và ảnh cận](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-17/kiem.md) · [90 px](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-17/so-90.png) · [3×](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-17/so-3x.png) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-17/check.txt).

Lấy viền và màu từ ảnh gốc 29-16. Đã đối chiếu tám ảnh với các lớp ghép lại. Cả bảy lớp vũ khí và toàn bộ thế Quạt trùng 29-16. Ảnh cận Đao và Thương đã tách rõ mép bọc tay và nếp khuỷu. Soi thêm đường nối khuỷu tay phải của Bút vì chỗ này đi qua hai lớp.

## B. Hai áo bào

[#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91) · Bạch Vân 29-13 [7×](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-13/tay-7x.png) · [90 px](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-13/game.png) · [Đo](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-13/check.txt) · Tử Vân 29-10 [7×](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-10/tay-7x.png) · [90 px](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-10/game.png) · [Đo](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-10/check.txt).

Dựng cả hai bằng `python3 assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-13/build.py`. Đặt mép cửa tay từ ảnh tay không lên cổ tay và thêm bóng nâu ngay dưới viền. Đã xem cận, ghép lại 14 bộ từ bốn lớp. So với 29-12 và 29-9, sáu món còn lại cùng tay không từng áo trùng từng byte. Bút Bạch Vân đổi 719 px trong x 626–668, y 650–670. Bút Tử Vân đổi 439 px trong x 630–668, y 650–686. Kiểm câu 4 và 9 trên ba nền, nhất là độ cong dưới dải xanh và hai đầu vòng vàng.

## C. Bách Mạch

[#89](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/89) · [Tám khung](../../../assets/imagegen/hieu-ung/ban-thu/bach-mach-quy-nguyen-6/co.png) · [Bốn nền](../../../assets/imagegen/hieu-ung/ban-thu/bach-mach-quy-nguyen-6/tren-map.png) · [1 giây](../../../assets/imagegen/hieu-ung/ban-thu/bach-mach-quy-nguyen-6/map-1.gif) · [Chậm ¼](../../../assets/imagegen/hieu-ung/ban-thu/bach-mach-quy-nguyen-6/map-4.gif) · [Đo](../../../assets/imagegen/hieu-ung/ban-thu/bach-mach-quy-nguyen-6/do.txt).

Bản 6 ghép theo tâm 12 hoa. Đoạn trống ngắn nhất dọc ống cong là 12,53 px. Khung 4 thay hạt giữa bằng nụ tại tâm hoa, kim rút 10 px và ngắn đi để không chạm mép. Khung 5 còn ống vàng phía sau hoa. Khung 6–7 giữ bản 4. Đã kiểm lớp, tám khung trên cỏ, khung 2, 4, 5 trên bốn nền và thời lượng GIF 1 giây, 4 giây. Chưa xem GIF chạy trực tiếp.

Kiểm câu 7, 10 và 11. Khung 2 đọc được vòng và các ống riêng, kim còn mảnh trên cỏ. Xem kỹ đoạn chuyển 4–6, nhất là lớp trước của khung 6 còn chồng 25 điểm ảnh ở chân theo mẫu cũ.

## Còn chờ

- Chưa kiểm trong game, thay đồ khi đi và đánh. Chỉ mở [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) đi phải tám khung Áo vải khi A qua kiểm. Sau đó mới thử rig theo điều kiện trong AGENTS.md.
- A và B qua kiểm thì mời duyệt chung ba áo. C qua kiểm thì mời duyệt cùng Vọng Nguyệt 6 và Xuyên Vân 4 đã qua kiểm. Nêu đuôi bốn phiến và mũi vàng nhỏ ở khung 4–6 của Xuyên Vân.
- Giữ [toàn bộ việc chờ của bản 277](277-claude-sua-vien-tay-va-bach-mach.md#còn-chờ) và [bảng trạng thái](../../README.md#việc-và-trạng-thái), gồm B5 ba hướng đi chưa duyệt, Bán Nguyệt chờ xem chuyển động, tóc và giày hai áo bào cùng Bút và cỡ vũ khí B5, V4 chờ duyệt B6.
- Không ghi đè bốn thư mục thử mới hoặc [các bản được giữ ở 277](277-claude-sua-vien-tay-va-bach-mach.md#không-được-ghi-đè). Không thay bộ đang dùng, tự duyệt hay ship hình.
