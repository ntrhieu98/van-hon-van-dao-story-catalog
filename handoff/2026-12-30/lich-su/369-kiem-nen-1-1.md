# Kiểm mặt băng Sương Khẩu ô 1-1 · 30/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

[#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111) · Đã ghép thử 14/40 ô. Kiểm ô 1-1 trước khi dùng làm mép mẫu cho 1-0, 1-2 và 0-1.

## Đối chiếu hai lần vẽ

- [Mép phải lần đầu](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/mep/1-1-phai-v1.png) có một vết nứt trắng cụt ở x300 y440. Codex vẽ lại một lần từ cùng ảnh phác.
- [Mép phải hiện tại](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/mep/1-1-phai.png) ở 100% không còn nét cụt đó. Đá ven sông, tuyết và hai lối đất nối liền. Đã thay hai đoạn đường bằng `duong`, đất hai bờ bằng `bac` và `giua` theo [dat1-1.txt](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/dat1-1.txt).
- **Cần Claude kiểm câu 6, 8 và 11** trên [ô 1-1](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/nen/1-1.png) và [toàn cảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/toan.jpg). Vân trắng rất mảnh trên cả ô, đá chìm dồn về bên phải. Còn đọc được là băng như 2-1 hay trông thành nước chảy? Kiểm cả chân đá lớn góc trên trái và vân đất. Nếu cần vẽ lại lần hai, giữ vết nứt rõ ở hai phần ba bên trái và chỉ làm mờ đoạn sát mép phải.
- [Hai prompt nguyên văn](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/prompt.txt) ở cuối tệp, dùng [o1-1.png](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/o1-1.png) và [mẫu 3-1](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-7/nen/3-1.png). `python3 handoff/2026-12-30/nen-map.py thu` báo `ok`, sai khác trung bình 1,29. Chưa kiểm trong game, ảnh có người, che khuất, tiếp đất và ba mép chưa có ô bên cạnh.

## Giao lại Codex sau khi kiểm

Còn 26 ô theo [bản 368](368-ve-nen-27-o.md#việc-cần-làm-111), bắt đầu từ 1-0. Giữ toàn bộ tiêu chí, ba ảnh 1280×720, các phần chưa kiểm và [danh sách khóa](368-ve-nen-27-o.md#không-được-ghi-đè). Giữ cả nguồn, cấu hình, prompt và mép v1 của 1-1, lưu bản hiện tại riêng trước khi sửa. Không thay bộ đang dùng, không ghi duyệt hay ship hình.

Tiếp theo là [địa điểm và ba loài quái](../viec-sau-duyet.md#g2-phần-còn-lại), rồi [D, A2, L, M, E](354-sua-quyen-ve-cung-quat.md#thứ-tự). [Bút](358-sua-tuyet-ky-14.md#chờ-chủ-dự-án-chọn) vẫn chờ chọn nét. Các việc còn lại giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
