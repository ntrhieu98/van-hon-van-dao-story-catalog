# Kiểm cầu gỗ và cửa hang Băng Tuyền · 31/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm lại G2 [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111) theo [yêu cầu 376](376-sua-cau-va-cua-hang.md#xong-khi). Bản thử [toàn cảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-4/toan.jpg), [bảng so sánh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-4/test.jpg), [prompt đã dùng và ảnh tham chiếu](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-4/prompt.txt), [bảng lớp](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-4/lop.json). Dựng lại từ thư mục thử bằng `python3 hien.py && python3 kiem.py && python3 so.py`.

- Câu 6, 7, 12. [Cầu](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-4/xem/dia7.jpg) 560 × 420 tại (2300, 1470), thu đều từ 1448 × 1086. [Sáu người cao 90 px](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-4/xem/sau-nguoi.png) đứng ngang giữa cầu. Hai chỗ gãy lộ nước và đá bờ. Claude xem ở 100% để kiểm vân gỗ và hai đầu đường.
- Câu 8. Đã xem [sau lan can](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-4/xem/dia7-sau.jpg) và [trước lan can](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-4/xem/dia7-truoc.jpg) trên bảng ghép. Kiểm kỹ tóc, chân và cọc bên phải ở hai ảnh gốc.
- Câu 7, 11. [Hang](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-4/xem/dia4.jpg) 763 × 380 tại (6772, 491). Vách lệch, nhũ và khối băng kín, không sáng trong lòng. Nhân vật che một phần vết nứt, xem [cả vách và đường](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-4/hang.jpg) để kiểm hình hang và mép đá.
- Đối chiếu 412 lớp, chỉ kích thước và điểm neo ngang của dia4, dia7, go-truoc thay đổi. Chỉ ba PNG tương ứng khác trong roi/. Chưa kiểm trong game, bóng chân khi chạy, va chạm tại lỗ ván và bề rộng 200 px toàn tuyến.

Nếu đạt, giao Codex G3 ba loài quái, tiếp đó D, A2 với nhịp thở mới, L, M, E. Giữ việc chọn nét Bút và phần tuyệt kỹ 16 chưa kiểm theo [bản 376](376-sua-cau-va-cua-hang.md#claude-đã-kiểm-gì). Nếu lỗi, ghi vị trí và giao sửa. Giữ nguyên 30-map-san-4/, [các bản cần giữ](376-sua-cau-va-cua-hang.md#không-được-ghi-đè) và bộ đang dùng. Chưa duyệt, không ship hình.
