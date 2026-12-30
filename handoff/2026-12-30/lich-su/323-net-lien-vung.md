# Vẽ nét khu trung tâm ba vùng trên bản liên vùng · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

[#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56) · [Bản Codex giao](322-kiem-lien-vung.md) · [Bảng việc](../README.md#việc-và-trạng-thái)

Cổng, NPC, quái và boss **đạt** sau khi Claude sửa năm chỗ bằng script. Còn **một việc phải vẽ**: nền Chiêu Kinh, Thiên Phong Sơn và Huyết Nham Hiệp mờ hẳn cạnh nhân vật.

## Việc cần làm: vẽ nét một mảng cho mỗi vùng

Làm đúng [bản 321](321-net-ba-vung.md#việc-cần-làm-vẽ-nét-một-mảng-cho-mỗi-vùng): vùng cắt, ảnh đính kèm, prompt và cách ghép giữ nguyên. Bản này chỉ đổi ba điểm:

- **Nơi làm:** [30-lien-vung-2](../../../assets/imagegen/hieu-ung/ban-thu/30-lien-vung-2/index.html) thay cho `30-du-canh-bon-vung-2`, để khỏi ghép hai lần. Chỉ thay `kinh/map.webp`, `son/map.webp`, `nham/map.webp`; tranh cũ, mảng cắt, ảnh gốc và prompt để trong `kinh/net/`, `son/net/`, `nham/net/`.
- **Kích thước:** vùng rộng 5.104 × 2.900 nên tranh cũ phải phóng nhiều hơn trước. Tranh vẫn xuất 4992×2835.
- **Lớp che** dùng chung `map.webp` nên tự nét theo. Không sửa `data.js`.

**Đạt khi:**

- [ ] Mỗi mảng rộng ít nhất 1.536 px thật, không phải phóng từ ảnh nhỏ.
- [ ] Nhà, bia, hình khắc và mép đường lệch không quá 4 px gốc. Đi qua bốn mép không thấy vết nối hay đổi màu.
- [ ] Có ảnh trước và sau ở điểm xuất phát của từng vùng, cỡ 1920×1080 và 390×844.
- [ ] Đi tới đủ 53 mốc, nói chuyện đủ 41 NPC, qua đủ 10 chiều cổng, trang không báo lỗi.
- [ ] Có clip và ZIP mới của `30-lien-vung-2` (Claude đã bỏ clip, ZIP và ba ảnh cũ khỏi bản này vì không còn khớp).

Mảng nào lệch bố cục thì vẽ lại tối đa hai lần; vẫn lệch thì ghi rõ và giao lại Claude.

## Claude đã sửa trong `30-lien-vung-2`

Chụp 146 điểm trên mọi đường mới, cổng, mốc mới và hai bên từng con quái. [Ảnh các điểm sau khi sửa](../../../assets/imagegen/hieu-ung/ban-thu/30-lien-vung-2/kiem/diem-da-sua.jpg).

| Vùng | Lỗi trong `30-lien-vung`, tọa độ tranh | Đã sửa |
|---|---|---|
| Chiêu Kinh | Cuồng Lang (569, 598) nằm sau sạp chợ, chỉ thấy bảng tên | Dời ra lối đi (628, 566) |
| Huyết Nham Hiệp | Hỏa Tích Dịch (303, 713) đứng trên đầu cột đèn | Dời ra mặt đường (256, 694) |
| Sương Khẩu | Tuyết Lang (1558, 336) chồng lên con cáo | Dời xuống (1500, 376) |
| Thiên Phong Sơn | Cổng Chiêu Kinh (96, 438) bị đình tây cắt mất nửa vòng và nửa tên | Dời cổng lên (62, 401) |
| Sương Khẩu, Thiên Phong Sơn, Huyết Nham Hiệp | Ở mép đông, bảng nhiệm vụ đè lên đầu người và tên cổng | Bảng, bản đồ nhỏ và thanh máu mờ đi khi người đứng dưới |

## Kết quả kiểm

| Studio review | Kết quả |
|---|---|
| 7, 12 | **Chưa đạt** độ nét nền ở ba vùng, là việc ở trên. Tỉ lệ đầu NPC vẫn chờ [#106](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/106) |
| 8 | **Đạt** sau khi sửa. Thạch Linh sát nhà và Hộ Điện bên tuyết tiếp đất ổn |
| 3, 10, 11 | **Đạt** ở phần đã xem: bốn boss, hai phía trái phải, ba cỡ màn hình, giữa lúc cảnh báo. Vòng đỏ luôn nằm trên cây và nhà. [Ảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-lien-vung-2/kiem/boss-hai-huong.jpg) |
| Đường, NPC, cổng, đánh | 53 mốc, 41 lời thoại, 10 chiều cổng và hạ đủ 16 mục tiêu ở 1280×720, 390×844, 844×390, không lỗi trang. Chạy lại sau khi sửa vẫn đạt |

**Ghi lại, chưa sửa:** quái thường gục sau hai chiêu nên chưa kịp phản đòn; chỉ boss mới hiện vòng cảnh báo. Đây là thông số thử, chưa chốt theo truyện.

**Chưa kiểm:** điện thoại thật, game thật, ban đêm, nhiều người cùng chơi, cỡ người `?24`, tốc độ khung hình của bản này, clip MP4 của Codex.

## Không được ghi đè

`30-lien-vung/`, `30-du-canh-bon-vung/`, `30-du-canh-bon-vung-2/`, `30-vfx-tang-3/`, [các bộ nêu ở bản 319](319-moi-duyet-tong.md#sau-khi-bạn-trả-lời), story và bộ đang dùng. Trong `30-lien-vung-2` giữ nguyên `encounters.js`, `crossings.js`, `crossings.css`, `village.js`. Không `ship` hình.

## Xong thì

Giao lại Claude kiểm. Đạt thì Claude gộp bản liên vùng vào [tám món đang chờ chủ dự án](319-moi-duyet-tong.md#tám-món-cần-chọn). Chủ dự án có thể trả lời tám món đó bất cứ lúc nào, không cần chờ việc này. Các việc chờ khác giữ nguyên trong [bảng](../README.md#việc-và-trạng-thái).
