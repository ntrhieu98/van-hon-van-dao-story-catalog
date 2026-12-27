> Bản lưu. Xem [bàn giao hiện hành](../../README.md).

# Kiểm 16 khung nhân vật mặc định · 27/12/2026 lúc 17 giờ 32

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm độc lập cả hai bản thử theo [#47](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/47) và [tiêu chí bàn giao](59-claude-hanh-dong-1730.md#đạt-khi). Nếu đạt, mời chủ dự án duyệt. Các ảnh thử chỉ ở trên máy.

## Nam

[PNG gốc](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/char/hanh-dong-char.png) · [Prompt đã dùng](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/char/prompt.txt) · [So sánh](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/char/so-sanh.png) · [84 px](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/char/nho.png) · [Đầu](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/char/heads.png) · [Chi tiết 3×](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/char/chi-tiet.png) · [Kiếm và Trượng](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/char/ghep-vu-khi.png) · [Điểm nắm](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/char/nam-tay.txt) · [Đánh](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/char/danh.gif) · [Phép](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/char/phep.gif) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/char/kiem-tra.txt)

## Nữ

[PNG gốc](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/charf/hanh-dong-charf.png) · [Prompt đã dùng](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/charf/prompt.txt) · [So sánh](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/charf/so-sanh.png) · [84 px](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/charf/nho.png) · [Đầu](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/charf/heads.png) · [Chi tiết 3×](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/charf/chi-tiet.png) · [Kiếm và Trượng](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/charf/ghep-vu-khi.png) · [Điểm nắm](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/charf/nam-tay.txt) · [Đánh](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/charf/danh.gif) · [Phép](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/charf/phep.gif) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh/charf/kiem-tra.txt)

## Đã kiểm

- Hai sheet 1774×887 được vẽ trước khi nhận bàn giao lúc 17 giờ 30. Lượt đầu với hai mẫu bị ImageGen từ chối. Lượt thành công dùng riêng sheet đi mỗi người. Nữ có thêm một lần sửa dáng thu tay để giữ tay gần người xem. [Bản nữ trước sửa](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-47-1/hanh-dong-charf.png).
- [Script](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-47-1/check47.py) cắt theo đường bao, một tỉ lệ mỗi người (nam 0,647 và nữ 0,615). Đủ 16 PNG trong suốt 520×272, chân chạm hàng cuối. Qua bốn khung đánh, mép trái đế sau ở hàng cuối với alpha trên 80 lệch 1 px mỗi người. Không thấy viền hồng ở cỡ chơi trên hai nền.
- Ghép thử Kiếm và Trượng nguyên cỡ theo điểm nắm, phủ lại màu da trong bán kính 14 px. Mở rộng vùng ghép riêng để không cụt mũi vũ khí. Tám GIF gồm cả bản chậm có sáu khung mỗi tệp, 90 và 360 ms mỗi khung. Đã đối chiếu từng khung [trên ảnh tổng hợp](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-47-1/gif.png).

## Cần soi lại

Cỡ trán tới cằm ước lượng qua ảnh phóng, chưa xác nhận chính xác ngưỡng 5% từng khung. Kiểm thêm viền tay áo và màu da nữ, tua đai khi thu tay, dải lụa nữ và chân trước nam lúc duỗi tay. Chưa xem GIF chạy liên tục, chưa tách lớp trang phục trong game hoặc thử trên điện thoại.

Giữ nguyên [các tệp được bảo vệ và lưu ý về v0.1.4](59-claude-hanh-dong-1730.md#không-được-ghi-đè), các bản thử và [việc đang chờ](../../README.md#việc-và-trạng-thái). Chưa commit, phát hành hoặc sửa game.
