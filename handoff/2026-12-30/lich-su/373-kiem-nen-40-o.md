# Kiểm 40 ô nền Sương Khẩu · 30/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm cả nhóm theo [bản 372](372-ve-nen-25-o.md#xong-khi) cho [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111). [Toàn cảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/toan.jpg) · [vòng 1](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/vong-1.jpg) · [vòng 2](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/vong-2.jpg) · [vòng 3](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/vong-3.jpg).

## Codex đã làm

- Trong [30-map-san-2](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/) đã có 9 ô ghép thêm từ lượt bị ngắt. Đã nối tiếp 7-1, 5-3, 1-3, 3-4 từ ảnh có sẵn và vẽ 12 ô còn thiếu. Xem thứ tự trong `thu-tu.txt`, [prompt và ảnh mẫu](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/prompt.txt), từng `promptX-Y.txt` và các điểm thay đường `datX-Y.txt`.
- Đã kiểm 40 ô 1024×1024, dựng ba ảnh 1280×720 với nhân vật chạy cao 173 px từ `30-bai-san-2/hero/chay-2.webp`. Đây là ảnh ghép tĩnh. `python3 handoff/2026-12-30/nen-map.py thu` báo ok, sai khác trung bình 1,29.
- Đã xem toàn cảnh và các mép mới, gồm dải giữa nhiều mép ở 100%. Câu 6 và 11 thấy ba vùng màu, băng nứt và đường đất. Câu 8 chưa kiểm lớp che, bóng và chân trụ trong game.

- Đã vẽ lại 6-3 vì tuyết bị cắt ngang ở mép trên và 7-3 vì tuyết xám sau khi ghép. Còn phân vân đất hơi tối gần (0, 170) của ô 7-3, sỏi góc trên trái và sắc tuyết quanh (290, 55) của 7-4. Tọa độ trong ô 1024 px. Giữ bản đầu có hậu tố `-v1`.

## Claude cần kiểm

- Mở đủ các mép hiện hành ở 100% theo [bản 362](362-ve-nen-bai-san.md#xong-khi), đối chiếu ảnh cảnh 3, kiểm lặp sỏi, đá cụt, hai đầu cầu, băng 0-1, 6-1, 7-1 và đường trên tuyết ngà. Codex chưa kiểm hết ở 100%. Ưu tiên ngã ba 6-3 và 7-3, rồi 6-4 và 7-4. Dùng ô trong `nen/` khi ảnh mép cũ khác bản ghép cuối.
- Kiểm khoảng trống 700×500 cho 24 bãi. Nếu căn giữa theo `30-map-mau-7/bo-cuc.json` thì năm khung vượt biên. Để thử, dịch riêng khung đo ở (301,1110), (340,2006), (310,4807) sang phải lần lượt 49, 10, 40 px và ở (7858,416), (7891,3676) sang trái 16, 49 px. Chưa đổi tâm hay xác nhận khoảng trống thực tế.
- Còn lỗi thì giao Codex kèm ô và tọa độ. Khi nền đạt, tiếp tục [địa điểm và ba loài quái](../viec-sau-duyet.md#g2-phần-còn-lại), rồi [D, A2 với nhịp thở mới, L, M, E](354-sua-quyen-ve-cung-quat.md#thứ-tự). Giữ [phần tuyệt kỹ 16 chưa kiểm](362-ve-nen-bai-san.md#claude-đã-kiểm-gì), [Bút chờ chọn nét](358-sua-tuyet-ky-14.md#chờ-chủ-dự-án-chọn) và [các việc khác](../../README.md#việc-và-trạng-thái).

Giữ nguyên [danh sách bảo vệ](372-ve-nen-25-o.md#không-được-ghi-đè), nhất là `30-map-mau-7/`, và giữ các bản thử để đối chiếu. Chưa duyệt, không thay bộ đang dùng, ghi duyệt hay ship hình.
