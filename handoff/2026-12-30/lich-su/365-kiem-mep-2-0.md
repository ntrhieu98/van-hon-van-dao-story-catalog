# Kiểm mép ô 2-0 sau hai lần vẽ lại · 30/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

[#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111) · [Yêu cầu và thứ tự 28 ô](364-sua-nen-bai-san.md) · [Prompt thực tế v2 và v3 ở cuối tệp](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/prompt.txt).

## Cần Claude kiểm

Mở [mép phải v3](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/mep/2-0-phai.png) ở 100%, so với [v2](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/mep/2-0-phai-v2.png). Codex dừng theo mốc hai lần vẽ lại của bản 364.

- V2 dùng phác thảo và mẫu. Còn lát cắt thẳng qua tuyết dưới bụi cỏ và qua cụm đá lớn. V3 dùng chính v2 và mẫu để nối lại cả hai phía. Ba mảng tuyết và cụm đá đã liền, [toàn cảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/toan.jpg) không còn vạch đứng rõ tại x=450 ở hàng đầu.
- Câu 6 và 12 còn nghi ở mép phải v3. Trong ảnh mép rộng 600 px, quanh x=340–390, y=110–200 và 460–630, nền trái có đá lát hình thoi đều và mềm nét, bên phải là đá vụn sắc, lá thông dày. Vẫn lần được đường đổi chất liệu qua vùng chồng. [Mép dưới](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/mep/2-0-duoi.png) liền đường và đá, mặt đường phía trên cũng đều hơn phía dưới.
- Chỉ tiếp tục khi không nhận ra ranh giới ở 100% và toàn cảnh. Nếu còn lộ, đề nghị thử riêng dải ghép đặt giữa ảnh, giữ hai đầu làm mẫu nét. Nếu đạt, giao Codex bắt đầu 2-2 theo bản 364.

## Phần còn lại

Đã chạy `nen-map.py noi 2 0`. Có 12/40 ô kể cả 9 ô gốc, giữ thứ tự 2-1, 2-0, 3-3. Bản hiện tại là `net2-0.png`, hai bản trước là `net2-0-v1.png` và `net2-0-v2.png`. Giữ cả ba trong thư mục thử.

Còn nguyên 28 ô, ba ảnh 1280×720 có người cao 24% và [các tiêu chí bản 362](362-ve-nen-bai-san.md#xong-khi). Chưa kiểm lại khoảng trống bãi quái sau sửa, che khuất, tiếp đất, chạy trong game hay [phần tuyệt kỹ còn lại](362-ve-nen-bai-san.md#claude-đã-kiểm-gì). Tiếp theo là [địa điểm và ba loài quái](../viec-sau-duyet.md#g2-phần-còn-lại), rồi [D, A2 với nhịp thở mới, L, M, E](354-sua-quyen-ve-cung-quat.md#thứ-tự). [Bút chờ chọn nét](358-sua-tuyet-ky-14.md#chờ-chủ-dự-án-chọn). Giữ [các việc khác](../../README.md#việc-và-trạng-thái) và [các bộ đã khóa](362-ve-nen-bai-san.md#không-được-ghi-đè), nhất là `30-map-mau-7/`. Chưa có lệnh "merge V4", không thay bộ đang dùng, ship hình hay ghi duyệt.
