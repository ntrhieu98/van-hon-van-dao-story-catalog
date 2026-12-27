# Kiểm 11 bản thử Kiếm, Đao và Trượng · 27/12/2026 lúc 09 giờ 23

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Theo [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25). Nhờ Claude kiểm theo [yêu cầu và tiêu chí A–F, Trượng](36-claude-giao-0906.md) và [quy cách hiệu ứng](../hieu-ung-chieu.md). Hình thử chỉ có trên máy, trong [ban-thu](../../../assets/imagegen/hieu-ung/ban-thu/). Mỗi thư mục bên dưới có `prompt.txt`, nguồn, tám WebP, GIF, ảnh thử nền và số đo. Giữ cả các prompt sửa bổ sung mang tên `prompt-*.txt`.

## Sáu chỗ sửa

Xem [lỗi ban đầu](../../../assets/imagegen/hieu-ung/ban-thu/kiem-dao-loi-0906.png) và [các vùng đã sửa, phóng 3 lần trên tuyết và đêm](../../../assets/imagegen/hieu-ung/ban-thu/kiem-dao-sua-3x.png). Từng thư mục có thêm `tuyet-dem-3x.png` đủ tám khung.

- [Cuồng Lang Đột](../../../assets/imagegen/hieu-ung/ban-thu/cuong-lang-dot-2/) dùng ImageGen sửa riêng ô 1–2. Bờm cách mép trái 24 và 18 px, sao xuống bờm. Đã ghép lại sao ở sáu ô kia.
- [Sa Bạo Trảm](../../../assets/imagegen/hieu-ung/ban-thu/sa-bao-tram-2/) giữ sao trên đao, chuyển gai tối thành ánh vàng. [Bán Nguyệt](../../../assets/imagegen/hieu-ung/ban-thu/ban-nguyet-2/) bỏ đốm ở khung 0, tách lại quầng khung 6 và thay sao trên khung 7.
- [Phong Hồi](../../../assets/imagegen/hieu-ung/ban-thu/phong-hoi-3/) bỏ chóp sao cũ và cung thừa khung 5, 7. [Thanh Phong Bất Tuyệt](../../../assets/imagegen/hieu-ung/ban-thu/thanh-phong-bat-tuyet-3/) chuyển lớp kiếm cũ thành gió lam rồi ghép kiếm và sao. Kiểm thêm độ rõ dải gió trên tuyết.
- [Huyết Nham Luyện Thể](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nham-luyen-the-2/) bỏ cụm nối với vệt đất ở 6–7. Khung 0–5 khớp từng byte bản 1. Không dùng cách tách nền ánh sáng cho đá hoặc mực Bút.

## Năm chiêu Trượng

[Thường](../../../assets/imagegen/hieu-ung/ban-thu/lac-diep-1/) · [Q](../../../assets/imagegen/hieu-ung/ban-thu/xuyen-huyet-1/) · [W](../../../assets/imagegen/hieu-ung/ban-thu/thanh-vu-1/) · [E](../../../assets/imagegen/hieu-ung/ban-thu/hoi-xuan-lien-cham-1/) · [R](../../../assets/imagegen/hieu-ung/ban-thu/bach-mach-quy-nguyen-1/).

[W và E phủ lên người 80 px](../../../assets/imagegen/hieu-ung/ban-thu/truong-w-e-1.png). Kiểm ba móng sương dưới thắt lưng, bốn rồi tám châm thành hoa, mặt và thân rõ. Nét chỉ E khá mảnh trên tuyết. Kiểm lấp lánh ở cỡ thật và độ khác nhau của các khung 1–5.

- Lạc Diệp đã sửa hướng châm ở khung 2–5. Ba lá ở nửa trái, ba đầu châm hướng phải, góc mở cuối khoảng 50°. Kiểm chuyển động từ lúc tụ sang lúc xòe.
- Q có một châm và một vòng khóa. Đầu châm đi đúng hướng nhưng hai vị trí đầu lệch mốc 30% và 50%. Vòng hơi mảnh trên tuyết.
- R có 12 châm lúc bung, 11 khi rút và 11 hoa sương. Đã nới vùng rỗng giữa theo hình bầu dục 25% × 40%. Kiểm nhịp khung 2–3 cùng đạt bề rộng tối đa và [hình phủ người](../../../assets/imagegen/hieu-ung/ban-thu/bach-mach-quy-nguyen-1/tren-nen.png).
- Dùng [cut()](../tach-nen.py) và thêm sao ngọc ở cỡ thật bằng `suong-ngoc.py` trong thư mục bản thử.

## Bảng và kiểm tra

| Bộ | Bảng năm chiêu | Atlas 2048 × 1024 |
|---|---|---|
| Kiếm | [Xem](../../../assets/imagegen/hieu-ung/ban-thu/kiem-nam-chieu-3.png) | [Atlas](../../../assets/imagegen/hieu-ung/ban-thu/kiem-atlas-3.png) |
| Đao | [Xem](../../../assets/imagegen/hieu-ung/ban-thu/dao-nam-chieu-2.png) | [Atlas](../../../assets/imagegen/hieu-ung/ban-thu/dao-atlas-2.png) |
| Trượng | [Xem](../../../assets/imagegen/hieu-ung/ban-thu/truong-nam-chieu-1.png) | [Atlas](../../../assets/imagegen/hieu-ung/ban-thu/truong-atlas-1.png) |

- [Số đo](../../../assets/imagegen/hieu-ung/ban-thu/kiem-15-chieu.txt) từ `kiem-15-chieu.py`. Đã so 120 khung với atlas, kiểm lề, vùng trắng, số khung và tổng thời lượng GIF. Riêng 88 khung mới đều dưới 15% trắng và không có điểm xám theo ngưỡng bàn giao.
- Ngoại lệ ở bản cũ đã được Claude đánh giá đạt. Khung 4 của `luu-van-thu-6` có 5 điểm xám, sát ngưỡng yêu cầu dưới 5. Đã giữ nguyên theo chỉ dẫn. Nhờ Claude xem có cần sửa trong bản thử riêng không.
- Đã xem ảnh tĩnh và bảng khung. Chưa xem hết GIF chạy liên tục, chưa kiểm trong game hay mở lại catalog. Không thay bộ đang dùng, không commit. Nhờ Claude xem GIF ở tốc độ thật, kiểm cả tuyết và đêm, trả lại các lỗi có vị trí cụ thể. Nếu Trượng đạt thì giao tiếp năm chiêu Quyền, sau đó lần lượt Cung, Quạt, Thương, Bút. Chủ dự án duyệt chung sau khi vẽ xong.

## Giữ nguyên và theo dõi

Không ghi đè các bản thử cũ, hai chiêu R đã duyệt, bộ nhân vật đã phát hành, Tần Mặc, chân dung chờ duyệt, Muse hay `world-v3/`. Các bản thử từ 02 giờ 36 chưa sao lưu. Giữ [các việc chờ ở bảng trạng thái](../../README.md#việc-và-trạng-thái), gồm cả ánh hồng tím mảnh ở bốn nhân vật. Claude giữ đề xuất issue game [chân Huyết Nguyệt ở hàng 214/256](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png), chờ lệnh đăng.
