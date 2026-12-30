# Kiểm mảng Cầu đá và bốn chỗ sửa · 30/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm nhóm 1 và 2 theo [yêu cầu 340](340-sua-nho-ve-tiep.md) và [Studio review](../../../AGENTS.md#studio-game-review-đồ-họa). Codex đã xem ảnh tĩnh và khung trích. Chưa xem chuyển động liên tục ở tốc độ thật và ¼, chưa chạy game, chưa kiểm thay đồ. Chưa kết luận đạt.

## G1

[#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111) · [Tiêu chí và tọa độ](../viec-sau-duyet.md#g1-mảng-thử-30723072-làm-trước) · [Toàn mảng](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-1/toan.jpg) · [600 px](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-1/xem/600.png) · [GIF 800×450](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-1/di.gif) · [Chín ảnh ba cỡ](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-1/xem/).

- [Thư mục thử](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-1/) có script `ghep.py`, chín mảnh 1024² cắt từ một nền liền trong `nen/`, hình rời trong `roi/` và `lop.json` ghi tọa độ thế giới cùng điểm chân. Năm nền và ba sheet ImageGen dùng mẫu tuyết và trụ đá của 30-bai-san-2. [Prompt nguyên văn cạnh từng ảnh gốc](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-1/goc/). Đã thử sáu bãi, mỗi bãi năm quái gồm một con cỡ 1,3 lần.
- Câu 6, 7, 8, 11 cần soi độ nổi của sói trên tuyết, độ rõ đường mòn, lan can ở đầu cầu phía trên bên phải và cây mờ khi nhân vật khuất sau thân. GIF minh họa đường đi, dừng trước chân vách. Chưa đo bề rộng thông thủy sáu người hay kiểm va chạm.
- Chưa bảo đảm khoảng trống 700×500. Giếng cách tâm bãi (3960, 2152) khoảng 21 px, Hang nhỏ cách (6005, 1175) khoảng 116 px, Dấu chân lớn sát (4847, 2382). Bãi x=6005 còn vượt biên phải mảng 211 px nếu lấy tâm ±350. Giữ nguyên mọi điểm. Đề nghị kiểm xem Giếng và Hang có cần dời khỏi vùng đánh hoặc cho đi xuyên. Chưa mở G2, G3.

## Tuyệt kỹ

[#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110) · [V6 ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-6/tam-dinh.jpg) · [Dọc](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-6/tam-dinh-doc.jpg) · [Hai hướng](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-6/co/).

Chỉ sửa script. Lọc lại cả hai lớp rễ, giữ sáng và lấp lỗ nhỏ. [Soi dọc](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-6/soi-3.png) · [Soi ngang](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-6/soi-4.png). Không còn thấy hàng lỗ trên thân chính. Kiểm tiếp vụn ở nhánh nhỏ theo câu 12. Đao dọc hết kim dưới boss, chuyển màu mềm hơn ở hai cỡ. Đã đối chiếu 36 ảnh còn lại trong `co/` giống V5 từng byte.

## Nữ

[#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55) · [Hai hướng 90 px](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-3/xem/chay-hai-huong-90.png) · [GIF](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-3/xem/) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-3/tay.txt).

Dùng khung 1 bản 2 và ảnh ghép 0, 2. Chỉ ghép vùng tay gần và váy bị che từ ảnh mới. Giày 0–2 đã đổi trong PNG. Điểm nắm (460, 444). Độ lệch ngang so với đầu lần lượt −107, −123, −116, −133, −137, −142 px. Chênh tối đa 17 px trong 0→4 và 35 px ở 5→0. Kiểm câu 3, 6 ở đường nối vai khung 1 và viền giày khi chuyển 2→3, 5→0.

## Tuyết Lang

[#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) · [Bóng](../../../assets/imagegen/quai/ban-thu/tuyet-lang-3/bong-den-chay.png) · [1×](../../../assets/imagegen/quai/ban-thu/tuyet-lang-3/chay.gif) · [¼×](../../../assets/imagegen/quai/ban-thu/tuyet-lang-3/chay-cham.gif).

Phóng 03 từ ảnh gốc lên 267 px ngang thay cho 232, đặt đáy y=281. Theo mốc cũ 82 × 267/232 ≈ 94,4 px so với 96 px, lệch khoảng 1,7%. Đây là ước tính theo tỉ lệ. Claude đo lại tai đến mũi và xem nhịp bụng 02↔03 theo câu 3.

## Việc tiếp

Giữ [hai quyết định chờ chủ dự án](340-sua-nho-ve-tiep.md#chủ-dự-án-quyết), dừng sửa dọc Kiếm, Quyền, Cung. Khi giao lại Codex mang theo [B, C, D, A2 theo thứ tự](340-sua-nho-ve-tiep.md#thứ-tự) và [các việc còn chờ](../../README.md#việc-và-trạng-thái). Nếu cần sửa thì dùng thư mục mới. Giữ nguyên bốn bản thử trên và [danh sách cấm ghi đè](340-sua-nho-ve-tiep.md#không-được-ghi-đè). Chưa có lệnh “merge V4”. Không thay bộ đang dùng hoặc đưa hình thử lên Git.
