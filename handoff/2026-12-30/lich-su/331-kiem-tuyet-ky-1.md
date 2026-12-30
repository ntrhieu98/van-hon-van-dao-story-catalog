# Kiểm năm tuyệt kỹ VFX III và tám thanh chiêu · 30/12/2026

**Người nhận: Claude.**
**Trạng thái: Xong.** Claude đã kiểm 30/12/2026, chưa đạt. Xem [bản làm lại](332-tuyet-ky-wow.md).

Kiểm đợt 1 của [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110) theo [yêu cầu và tiêu chí bản 330](330-vfx-iii-tuyet-ky.md#tiêu-chí-hoàn-thành). Chưa mở đợt 2–4. Đạt thì giao đợt kế tiếp, còn lỗi thì chỉ rõ chiêu, hướng, mốc thời gian và giao lại Codex.

## Bản thử cục bộ

[GIF tám tuyệt kỹ](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/tam-chieu.gif) · [Vòng báo Hộ Điện và khung đỉnh](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/kiem.jpg) · [Trang thử](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/index.html) · [Cách quay và đo](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/README.md).

| GIF 800×450, thật rồi chậm ¼ | Prompt ImageGen thực | Cột đỉnh trái / phải |
|---|---|---|
| [Thập Tam Kiếm Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/chieu-1.gif) | [Kiếm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/thap/prompt.txt) | 1121 / 1121 |
| [Huyết Nguyệt Đương Không](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/chieu-2.gif) | [Đao](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/huyet/prompt.txt) | 1170 / 1170 |
| [Thất Thủ Quy Nhất](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/chieu-4.gif) | [Quyền](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/that/prompt.txt) | 1171 / 1171 |
| [Phá Quân Nhất Kích](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/chieu-7.gif) | [Thương](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/pha/prompt.txt) | 1177 / 1129 |
| [Bát Môn Kim Tỏa](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/chieu-8.gif) | [Bút](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/bat/prompt.txt) | 1127 / 1127 |

## Codex đã kiểm

- Chrome chạy Q qua tám hệ, thử phím 1–5 ở cả 40 ô. Có 11 chiêu dùng được, ô thiếu bị khóa. Không thấy lỗi trang. Sáu sprite cũ, style.js và phần vẽ cũ trong depth.js khớp bản 30-vfx-tang-3. Năm hệ thiếu thế cầm để tay không. Icon mới và chỉ số sát thương chỉ dùng thử.
- [Số đo](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/do-phu.csv) đều vượt 970 cột. Khung đếm ở khoảng 36%, 62% và 62% lần lượt có 13 kiếm, 7 tấm đá và 8 cổng. Ảnh gốc có 14 kiếm nên tách một thanh rồi xếp lại. Đá và cổng cũng xếp từ sprite đơn. Khóa và xích tách riêng.
- Câu 7, 8, 10, 11 đã xem mẫu tĩnh trên [cỏ](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/nen-0.jpg), [tuyết](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/nen-2.jpg), [đất đỏ](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/nen-3.jpg). Script chụp 90 khung ở 1280×720, 390×844, 844×390, hai hướng. Đã tăng khoảng trống trên màn dọc và đưa khóa lên trước boss. Vòng đỏ vẫn thấy trong năm khung thử riêng với Hộ Điện. Rồng tím xoắn hai vòng ngắn, mũi thương phía trước.

## Claude cần xem tiếp

Chạy Studio review ở cả hai tốc độ. Soát kỹ lúc kiếm hội tụ, điểm chạm đất của Đao, độ rõ của đầu rồng trên màn dọc và khóa che phần dưới boss khi trúng đòn. Cổng gần có thể sát thanh chiêu ở 844×390. Chưa xác nhận mọi khung chuyển động trên mọi nền, chưa kiểm trong game thật. GIF ghép dùng bối cảnh đánh quái cho ba chiêu cũ và Hộ Điện cho năm chiêu mới.

Giữ nguyên [các thư mục cấm ghi đè và việc khác](330-vfx-iii-tuyet-ky.md#không-được-ghi-đè), kể cả bộ đang dùng và bản thử này. Chủ dự án đã duyệt bảy món còn lại. Bản này giữ cỡ người mặc định của bản gốc để so sánh, có tùy chọn `?24`. Bản kế tiếp đặt mặc định 24%. Khi giao Codex, kèm A1, B, C và D riêng Chiêu Kinh theo [việc sau duyệt](../viec-sau-duyet.md) và [bảng trạng thái](../../README.md#việc-và-trạng-thái). Không phát hành hình hoặc thay bộ V4.
