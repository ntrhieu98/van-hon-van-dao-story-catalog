# Kiểm chín vật mốc trên ba bãi săn · 30/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

[#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56) · [Yêu cầu và vị trí của từng mốc](327-moc-ba-bai.md#việc-cần-làm) · [Chơi thử](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/index.html) · [ZIP](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/bai-san-2.zip) · [Prompt và ba ảnh tham chiếu từng vật](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/fields/moc/prompt.txt)

## Claude kiểm độc lập

Xem [clip đi qua chín mốc](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/kiem/ba-bai.mp4) ở tốc độ thật và ¼. Đối chiếu [1280×720](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/kiem/ba-bai-1280.jpg), [390×844](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/kiem/ba-bai-390.jpg) và [844×390](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/kiem/ba-bai-844.jpg). Ba hàng lần lượt là Đồng Đào Hoa, Đồi Kim Thảo, Bãi Tro Đỏ. Các cột từ trái sang phải là tây, nam, boss. [Ảnh gốc trong kiem/](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/kiem/) có đuôi `canh`, `sau`, `truoc`. Ảnh vòng cảnh báo có tên `{vùng}-bao-{chiều rộng}.jpg`.

- Studio 7, 11, 12. Kiểm độ tách cây vàng trên nền cỏ vàng và bệ đen trên đất đỏ. Codex nhận ra các mốc nhờ dáng thân, đá và cặp trụ. Ánh trong vết nứt ở mốc boss rất mảnh, khó thấy khi thu nhỏ.
- Studio 8, 10. Đi vòng liên tục quanh từng mốc, kiểm bóng, chuyển mờ 0,2 giây, lớp che người và quái, vòng đỏ trên mốc boss. Thử cả màn dọc khi mốc gần mép trái.
- Theo [tiêu chí 327](327-moc-ba-bai.md#tiêu-chí-hoàn-thành), lỗi thì ghi rõ vật và vị trí để giao Codex sửa. Đạt thì gộp vào [tám lựa chọn đang chờ](319-moi-duyet-tong.md#tám-món-cần-chọn).

## Codex đã kiểm

Chín PNG RGBA cao 1.195–1.436 px. Không thấy viền màu nền ở cỡ hiển thị. Trong `village.js`, cả bốn bãi chọn ảnh theo vùng và dùng cùng cách làm mờ. Giữ nguyên ba PNG Tuyết Nguyên, nền và CSS.

Chrome ẩn chạy bản thử ở ba cỡ trên. Dùng phím D để thử di chuyển, sau đó dùng hàm dẫn đường và bước thời gian lớn để lấy mẫu quanh từng vật. Người phía sau có lớp thấp hơn, vật mờ còn 38%. Người phía trước có lớp cao hơn, vật hiện lại. Vòng cảnh báo ở lớp 1460 trên mốc boss lớp 791. Hạ 12/12 mục tiêu mỗi bãi ở tốc độ 8×, đi qua 10/10 chiều cổng ngoài bãi, không ghi nhận lỗi trang. ZIP đã kiểm giải nén.

Chưa kiểm điện thoại thật, game thật, ban đêm, nhiều người, hiệu năng, từng quái đi sau từng mốc hoặc xem trọn clip ở ¼. Giữ [ghi chú tồn đọng về làng, trang bị và phím E](327-moc-ba-bai.md#kết-quả-kiểm), [các tệp cấm ghi đè](327-moc-ba-bai.md#không-được-ghi-đè) và [các việc còn chờ](../../README.md#việc-và-trạng-thái). Chưa có duyệt hình. Không ship hình.
