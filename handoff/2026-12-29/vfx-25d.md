# Vệt chém và ba chiêu R · 29/12

Claude kiểm [#89](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/89) theo [tiêu chí và bản cũ](ba-chieu-mau.md). [Ghép 90 px ở khung 3 và 5](../../assets/imagegen/hieu-ung/ban-thu/map-29/lop.png). Mỗi thư mục có prompt.txt, gen.png, 8 WebP 256 px, so-sanh.png, tren-nen.png, chieu.gif và cham.gif ghép một lớp. Xem thêm lop-1.gif và lop-4.gif sau khi tách, dùng sau-* dưới người và truoc-* trên người.

| Chiêu và bản thử | Đậm | Tuyết | Cỏ | Cát | Đêm |
|---|---:|---:|---:|---:|---:|
| [Bán Nguyệt](../../assets/imagegen/hieu-ung/ban-thu/ban-nguyet-29/) | 7,8 | 72 | 72 | 58 | 78 |
| [Bách Mạch](../../assets/imagegen/hieu-ung/ban-thu/bach-mach-quy-nguyen-3/) | 27,8 | 90 | 85 | 89 | 64 |
| [Xuyên Vân](../../assets/imagegen/hieu-ung/ban-thu/xuyen-van-than-tien-3/) | 34,2 | 78 | 88 | 96 | 81 |
| [Vọng Nguyệt](../../assets/imagegen/hieu-ung/ban-thu/vong-nguyet-4/) | 20,4 | 72 | 92 | 94 | 80 |

Đã đo bằng do-tuong-phan.py, trắng RGB >235 dưới 5% vùng alpha >16. Đã xem khung ghép, chưa thử trong game. Bản tách lớp để lộ mặt và tay. Claude kiểm chuyển động, màu, độ rõ ở tốc độ thật và ¼, nhất là các điểm sau.

- Bán Nguyệt có mép xước và lõi sáng. Tia khung 3 chạm biên phải sheet, còn chìm trên cát. 1 giây để soi, cần thử nhanh khi gắn đòn Đao.
- Bách Mạch hết hai lượt, nền đêm 61 rồi 64 dưới mốc 65. Khung 2 có 12 đầu tròn, chưa thành kim. Khung 5 vẫn chỉ 11 hoa. Chưa đạt. Tiếp tục thử hai mẫu khác theo yêu cầu vẽ trước, kiểm chung sau.
- Xuyên Vân khung 2–5 che người khi ghép một lớp. Bản tách đặt toàn bộ sau lưng, cần thử dịch tâm ra trước người bắn. Đuôi chưa rõ ba lông.
- Vọng Nguyệt khung 4 chưa tách rõ ba vòng, khung 5 trăng chạm tóc, khung 7 còn đĩa nước. Hồng phân biệt với cam Đao, chưa đặt cạnh báo đỏ boss.

Không thay chieu, bản cũ, bản V4 hay tự duyệt.

## Demo sử dụng chiêu

[Mở HTML độc lập](../../assets/imagegen/hieu-ung/ban-thu/demo-skill-29/index.html) · [GIF 8 giây](../../assets/imagegen/hieu-ung/ban-thu/demo-skill-29/demo.gif). Đã thử trong Chrome và đối chiếu khung đỉnh bốn chiêu. Claude kiểm nhịp tay, quỹ đạo và độ che ở 1× và ¼. Dùng tạm động tác kiếm cho Đao và thi pháp tay không cho ba R. Đây là bản ghép ngoài game, chưa có mục tiêu hay phản hồi trúng đòn.

## Ưu tiên kiểm demo mới theo đoạn 0:33

Chủ dự án xác nhận [mốc 0:33](https://youtu.be/mdorwpFxHM8?t=33). Xem [video 15 giây](../../assets/imagegen/hieu-ung/ban-thu/demo-skill-33/demo.mp4) hoặc [bản tương tác](../../assets/imagegen/hieu-ung/ban-thu/demo-skill-33/index.html). Mở đầu là Kiếm Ảnh, tên thử cho chuyển động kiếm xuyên ngang. Bốn chiêu cũ tiếp theo cách nhau 3 giây. Dùng ảnh có sẵn và Canvas, không có prompt mới. Đã thử Chrome, soi khung tụ khí và trúng đòn, giảm lóe và đưa kiếm ra sau người. Claude kiểm 1× và ¼, chú ý vùng sáng trên sói, nhịp vòng khí sau va chạm và độ rõ tay. Va chạm và giật lùi đặt theo thời gian để minh họa, kể cả chiêu hỗ trợ. Chưa chạy trong game, chưa gắn vũ khí đúng từng hệ. Giữ nguyên demo cũ.
