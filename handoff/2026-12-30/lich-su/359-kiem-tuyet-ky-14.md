# Kiểm ba tuyệt kỹ và màu da Bách Mạch bản 14 · 30/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm nhóm 1 của [bản 358](358-sua-tuyet-ky-14.md), [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110). Đối chiếu từng khung với [tiêu chí](358-sua-tuyet-ky-14.md#tiêu-chí) và Studio review trước khi ghi đạt. Nếu còn lỗi, ghi màn, khung và vị trí. Mép trăng là lần sửa thứ hai. Sau ba lần cùng lỗi thì giao Chủ dự án.

## Bản thử

Trong [thư mục 14](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/) có `dong.py` dựng lại và `kiem14.py` so theo thời gian. Mỗi thư mục con có `sua.jpg` (13 trên, 14 dưới theo từng cặp hàng), `kiem14-ngang.jpg`, `kiem14-doc.jpg` xếp liên tiếp từng khung, `khung.csv` và GIF. Hình chỉ có trên máy làm việc.

| Chiêu | Ngang | Dọc | Chậm ¼ ngang |
|---|---|---|---|
| [Quạt](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/quat/sua.jpg) | [Ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/quat/ngang.gif) | [Dọc](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/quat/doc.gif) | [Chậm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/quat/ngang-cham.gif) |
| [Cung](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/cung/sua.jpg) | [Ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/cung/ngang.gif) | [Dọc](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/cung/doc.gif) | [Chậm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/cung/ngang-cham.gif) |
| [Thương](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/thuong/sua.jpg) | [Ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/thuong/thuong-ngang.gif) | [Dọc](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/thuong/thuong-doc.gif) | [Chậm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/thuong/thuong-ngang-cham.gif) |
| [Bách Mạch](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/truong/sua.jpg) | [Ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/truong/ngang.gif) | [Dọc](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/truong/doc.gif) | [Chậm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/truong/ngang-cham.gif) |

## Điểm cần xem

- **Quạt, câu 3, 7, 8, 10, 11.** Hồ lan trước, cắt trăng theo đường cong liên tục, bù khe bằng nước hồ và viền bọt. Xem ảnh phóng 3 lần `mep-*.png`, nhất là dọc 13–17 và ngang 20–21. Sóng cao 20–56 px, bắt đầu đổ sau đứng hình. So 1.690 và 1.770 ms, chú ý bọt sát bóng boss ở màn dọc. Dời hoa dọc khỏi vùng giao chiến. Chỉ vẽ mới [bọt](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/quat/bot.png) bằng ImageGen với [prompt nguyên văn](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/quat/prompt-bot.txt) và [sóng mẫu](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-13/quat/song.png).
- **Cung, câu 3, 8, 10.** Bảy lưỡi lửa, thân tên đi trước, vệt đất co hai đầu từ 1.900 đến 2.200 ms. Cánh cung tan theo thớ, chọn trước các đường rơi cách tâm nhau ít nhất 24 px ở các khung xuất. Kiểm lại lông đuôi và mũi tên ngang 22–28, cánh cung ngang 51–56 và dọc 47–52. Chưa đo từng đoạn thẳng trên ảnh sau khi nén GIF.
- **Thương, câu 3, 8, 10.** Giữ mực 26–27, bỏ gốc sáng từ 1.590 ms và bỏ khoảng trống quanh tóc. Mép tan theo trục cong của thân từ 1.790 ms. Với alpha trên 30, mép trái dịch tối đa 96 px ngang và 46 px dọc mỗi bước, khung 40 còn 48 và 2 px sát phải. Đã lọc mảnh rời dọc 36. Các sợi chạm mép phải nối với phần đầu ngoài màn. Kiểm cảm giác đứt sợi ở 38–40 và mực sau người ở 30–35.
- **Bách Mạch, câu 6, 11.** Chỉ đổi bảng màu khi xuất. Mặt và tay dọc 20, 28, 35, 42 nhìn còn sắc da ấm. So với [năm nhịp](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-14/truong/nam-nhip-doc.jpg). Cả bốn chiêu dùng median cut, kmeans 3, không dithering.

Đã xem bảng khung, phóng các vùng nghi và kiểm thời lượng GIF 2.600 ms, ngang chậm 10.400 ms. Chưa xem phát liên tục hai tốc độ, chưa kiểm chuyển động trái, thay đồ, chạy trong game hay clip làng. Chưa tự chốt đạt.

## Việc tiếp theo và giới hạn

- Chờ Chủ dự án [chọn Bút tím hay mực](358-sua-tuyet-ky-14.md#chờ-chủ-dự-án-chọn) trước P2. Giữ kết quả Quyền, Đao, cổng Bút và các điểm Claude đã chấp nhận ở [bản 358](358-sua-tuyet-ky-14.md#claude-đã-kiểm-gì).
- Theo thứ tự giao kiểm sau nhóm 1, chưa làm [G2 nền 31 mảnh](../viec-sau-duyet.md#g2-phần-còn-lại) [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111). Giao lại Codex lượt sau, rồi địa điểm, cổng và G3 theo từng lượt. Giữ D, A2 với nhịp thở mới, L, M, E theo [nhóm 3](354-sua-quyen-ve-cung-quat.md#thứ-tự) và mọi việc chờ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
- Giữ nguyên bản 14 để đối chiếu, [các bộ cấm ghi đè và quyết định về Cầu đá](358-sua-tuyet-ky-14.md#không-được-ghi-đè). Không ghi duyệt, thay bộ đang dùng hay ship hình trước lệnh “merge V4”.
