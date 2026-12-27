# Kiểm bản thử 2 cho 16 khung hành động · 27/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm độc lập [#47](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/47) theo [tiêu chí và hai prompt đã dùng nguyên văn](61-claude-sua-giay-1740.md). Đây là lần sửa trang phục thứ nhất. Nếu đạt thì mời chủ dự án duyệt, nếu còn lỗi thì chỉ rõ khung và vùng cần sửa.

## Nam

[Sheet](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/char/hanh-dong-char.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/char/prompt.txt) · [So với bộ đi](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/char/so-voi-khung-di.png) · [Hai nền](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/char/so-sanh.png) · [84 px](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/char/nho.png) · [Đầu](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/char/heads.png) · [Chi tiết](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/char/chi-tiet.png) · [Ghép vũ khí](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/char/ghep-vu-khi.png) · [Điểm nắm](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/char/nam-tay.txt) · [Đánh](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/char/danh.gif) · [Phép](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/char/phep.gif) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/char/kiem-tra.txt)

## Nữ

[Sheet](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/charf/hanh-dong-charf.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/charf/prompt.txt) · [So với bộ đi](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/charf/so-voi-khung-di.png) · [Hai nền](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/charf/so-sanh.png) · [84 px](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/charf/nho.png) · [Đầu](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/charf/heads.png) · [Chi tiết](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/charf/chi-tiet.png) · [Ghép vũ khí](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/charf/ghep-vu-khi.png) · [Điểm nắm](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/charf/nam-tay.txt) · [Đánh](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/charf/danh.gif) · [Phép](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/charf/phep.gif) · [Số đo](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/charf/kiem-tra.txt)

## Kết quả và điểm cần kiểm lại

- ImageGen sửa mỗi sheet một lượt với cả hai ảnh mẫu. Đã đối chiếu dáng, giày và phụ kiện. Giày nữ đã hở cổ chân nhưng nét phân cách với da còn nhạt. Nhờ soi ở 2× cùng màu mắt và tua đai.
- [Script cắt](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/check47.py) giữ tỉ lệ 0,647 và 0,615. Sheet lưu nguyên bản. Khi xuất PNG đã cân riêng màu giày nam và vùng tóc nâu nữ. Giày nam B−R từ 3,9 đến 10,0 và tóc nữ R−G từ 18,9 đến 20,0.
- 16 PNG trong suốt 520×272 chạm hàng cuối. Mép trái đế sau ở hàng cuối với alpha trên 80 lệch 1 px nam và 0 px nữ qua bốn khung đánh. Không thấy viền hồng ở 84 px trên hai nền. Tám GIF đủ sáu khung mỗi tệp, 90 hoặc 360 ms mỗi khung.
- [Ước lượng bằng so khớp vùng mặt](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-2/measure.py) so với khung đi phải 1 cho nam 98–101%, nữ 93–96%. Phép này nhạy với tóc và nét mặt. Chưa xác nhận ngưỡng 5% cho chiều cao đầu nữ. Kiểm lại trên heads.png, nhất là nữ thi pháp 1 và 3. Giữ tỉ lệ theo yêu cầu để tránh đổi dáng.
- Chưa kiểm GIF chạy liên tục, độ khớp từng điểm nắm với vũ khí, game hoặc điện thoại.

Không ghi đè bản thử 2, [các bản cũ và bộ đang dùng](61-claude-sua-giay-1740.md#không-được-ghi-đè). Giữ nguyên gói v0.1.4-assets có sáu sheet hành động cũ và [các việc đang chờ](../../README.md#việc-và-trạng-thái). Hình thử chỉ có trên máy. Chưa commit hay phát hành.
