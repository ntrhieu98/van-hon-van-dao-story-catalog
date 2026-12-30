# Kiểm năm tuyệt kỹ bản 12 và cổng Bút mực 2 · 30/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm nhóm 1 và 2 của [bản 354](354-sua-quyen-ve-cung-quat.md) theo Studio game review, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110). Đây là bản thử. Chưa có chiêu nào trong lượt này được chủ dự án duyệt.

## Kiểm chuyển động

| Chiêu | Ngang | Chậm ¼ | Dọc | So sánh |
|---|---|---|---|---|
| Quyền | [Thật](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quyen/ngang.gif) | [Chậm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quyen/ngang-cham.gif) | [Thật](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quyen/doc.gif) | [11 và 12](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quyen/sua.jpg) |
| Đao | [Thật](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/dao/dao-ngang.gif) | [Chậm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/dao/dao-ngang-1-4.gif) | [Thật](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/dao/dao-doc.gif) | [11 và 12](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/dao/sua.jpg) |
| Bách Mạch | [Thật](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/truong/ngang.gif) | [Chậm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/truong/ngang-cham.gif) | [Thật](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/truong/doc.gif) | [11 và 12](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/truong/sua.jpg) |
| Cung | [Thật](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/cung/ngang.gif) | [Chậm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/cung/ngang-cham.gif) | [Thật](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/cung/doc.gif) | [Ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/cung/dinh-ngang.jpg) · [Dọc](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/cung/dinh-doc.jpg) |
| Quạt | [Thật](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quat/ngang.gif) | [Chậm](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quat/ngang-cham.gif) | [Thật](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quat/doc.gif) | [Ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quat/dinh-ngang.jpg) · [Dọc](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quat/dinh-doc.jpg) |

Trong mỗi thư mục có `khung.csv`, bảng `nam-nhip-*` cho hai hướng và `duyet-ngang.jpg`, `duyet-doc.jpg` xếp các khung GIF theo thời gian. Dùng bảng `duyet-*` của lượt này vì các ảnh kiểm cũ đi kèm lớp nguồn có thể vẫn là bản 11.

- **Quyền chưa đạt câu 2, 4.** Dọc khung 21–39 đã hết góc nhọn nhưng [cổ tay](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quyen/to-den-tay.jpg) chỉ rộng 291/509 px, tức 57,2% thay vì 75–95%. Đã thử ba ảnh trong lượt này. Chuyển chủ dự án quyết cùng các lựa chọn dưới đây, không tự lặp lại lỗi này. Kiểm chạm ngực ở 1.480 ms, mặt và vòng đỏ. [Bụi và đá](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quyen/do-tay-doc.txt) phủ 96,8%, 91,7%, 89,4% ở khung 40–42. Ngang đã bỏ đốm khung 9 và cho đầu vỡ cùng ngực khung 45. Prompt [lần 1](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quyen/prompt-tay-doc-lan-1.txt), [lần 2](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quyen/prompt-tay-doc-lan-2.txt), [lần 3](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quyen/prompt-tay-doc.txt).
- **Đao**, câu 8, 10, 11. Chỉ sửa script. Kiểm đáy bụi ở 28–31 trên cả hai màn và độ sáng cả lưỡi ở 2.050, 2.170, 2.290 ms, đỉnh 2.300 ms. Đã bỏ ba dải máu. Bản 11 vẫn nguyên.
- **Bách Mạch**, câu 10. Chỉ sửa script. Kim ở lớp trước khi đến vai, hiện cùng số tại 1.750 và 1.850 ms rồi tắt. So khung 34–37, nhất là vai cô gái. GIF ngang giống bản 11 từng byte.
- **Cung**, câu 2–4, 10. [Prompt](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/cung/prompt-12.txt). Dây lớn tách khỏi cánh bằng mặt nạ rồi dựng theo đầu cánh. Kiểm tay sau khi chuyển từ nâng sang kéo ở 840 ms và buông ở 1.400 ms. Đầu gốc bị dây và tên che. Hai dáng mới dùng chung phần mặt dáng nâng ghép với tóc gốc, chưa giữ nguyên toàn bộ đầu như yêu cầu. Kiểm độ nhảy mặt, dây và chân khi đổi dáng. Dọc hai đầu dây lớn nằm ngoài màn theo bố cục bản 9.
- **Quạt**, câu 3, 4, 10. [Prompt](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quat/prompt-khep.txt) và [so dáng](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quat/kiem-khep.jpg). Kiểm bảy dây trên trăng, nhịp khép quạt lúc 1.400 ms, đường sóng và mép hồ khi rút. Dọc một phần dây đi sau người và boss. Bóng lấy từ trăng lật, không dùng ảnh bóng cũ.
- Đã rà chênh lệch từng cặp khung và xem bảng thu nhỏ, kiểm 10 GIF thật đều 2.600 ms và 5 GIF chậm đều 10.400 ms. Cung và Quạt giữ 1.250–1.400 ms, chạm 1.600 ms rồi đứng 90 ms. Dựng bằng [dong.py](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/dong.py), kiểm bằng [kiem-gif.py](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/kiem-gif.py). Chưa xem phát liên tục ở hai tốc độ, chuyển động trái đầy đủ, thay đồ, chạy trong game hay clip làng `di.mp4`.

## Cổng Bút

[Ba bản cạnh nhau](../../../assets/imagegen/hieu-ung/ban-thu/30-muc-2/but/so.jpg) · [Tám ảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-muc-2/but/xem-tam-anh.jpg) · [Prompt](../../../assets/imagegen/hieu-ung/ban-thu/30-muc-2/but/prompt-cong-2.txt) · [Kết quả](../../../assets/imagegen/hieu-ung/ban-thu/30-muc-2/but/kiem.md). Câu 6, 11. Kiểm nét khô xám đen cạnh núi trên cả hai nền. Đếm đủ tám mái ở ngang, hai bên dọc vẫn cắt theo bố cục cũ. Đây là lượt cuối. Nếu chưa đạt thì chuyển chủ dự án chọn hướng, chưa dựng chuyển động Bút.

## Chủ dự án quyết
Không chặn việc của Codex. Trả lời được bằng một câu, ví dụ "thở mới, duyệt map, Thương mực, Đao bỏ máu".

1. **Nhịp thở nam B7:** trái là bản cũ, phải là bản mới. [GIF](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhip-1/tho-180-0-1.gif). Claude đề xuất bản mới.
2. **Map mẫu Cầu đá:** [toàn cảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-7/toan.jpg) · [GIF chạy qua cầu](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-7/di.gif). Claude đề xuất duyệt để vẽ tiếp bãi săn. Duyệt xong, Claude mới xin sửa tọa độ ở [game #388](https://github.com/giathanh/van-hon-van-dao/issues/388).
3. **Thương, tia sáng hay nét mực:** [bản cũ và bản mực cạnh nhau](../../../assets/imagegen/hieu-ung/ban-thu/30-muc-1/thuong/so.jpg). Claude đề xuất nét mực: rồng nổi hơn và hết chùm tia giống các chiêu khác. Bút chờ cổng vẽ lại rồi mới hỏi.
4. **Máu chảy về lưỡi đao:** đã sửa ba lần, máu đỏ trên trăng đỏ vẫn chìm. [Bản hiện tại](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-11/dao/dao-ngang.gif). Claude đề xuất bỏ máu, chỉ để lưỡi đao sáng dần. [Bản không máu](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/dao/dao-ngang.gif).
5. **Quyền dọc.** Giữ cổ tay nhỏ theo [GIF](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-12/quyen/doc.gif) hay đổi hướng vẽ? Có thể trả lời gộp “thở mới, duyệt map, Thương mực, Đao bỏ máu, giữ cổ tay, Bút mực 2”.

## Việc còn lại và giới hạn

Giữ [nhóm 3](354-sua-quyen-ve-cung-quat.md#thứ-tự) cho lượt Codex sau gồm D, A2, L, M, E. Các việc chờ và bị chặn khác theo [bảng trạng thái](../../README.md#việc-và-trạng-thái). Giữ kết quả Cầu đá 7, Thương 11 và Thương mực đã kiểm. Không ghi đè bản 12, mực 2 hay [các bản đã giữ](354-sua-quyen-ve-cung-quat.md#không-được-ghi-đè). Chưa có lệnh “merge V4”. Không thay bộ đang dùng, ghi duyệt hoặc ship hình.
