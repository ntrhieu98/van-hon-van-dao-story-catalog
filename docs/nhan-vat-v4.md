# Vẽ và kiểm nhân vật V4

V4 là hướng nâng cấp hình nhân vật, V3 là bản dự phòng, theo [quyết định về V4](adr/0001-thu-phong-cach-nhan-vat-v4.md). Giữ riêng bản thử và bộ đang dùng. Chỉ chủ dự án duyệt hình. Mẫu nam đứng bốn hướng đã duyệt nằm trong `assets/imagegen/sheets/characters/ban-thu/v4-nam-4/`, là chuẩn nét và màu cho mọi hình V4 sau, kể cả quái và boss.

Áp dụng [yêu cầu đồ họa V4](do-hoa-v4.md) cho toàn cảnh, gồm độ nét trong game, nhịp giao tranh và tiêu chí nghiệm thu.

## Giữ khả năng quay về V3

Giữ V3 pixel art và V4 painted thành hai bộ riêng. Giữ nguyên các sheet, khung đã cắt và gói phát hành V3 khi nâng cấp V4. Trước khi chuyển phiên bản, lưu riêng danh sách tệp và mã SHA-256 của từng bộ. Khi cần quay lại, giải nén bộ V3 vào thư mục riêng, đối chiếu mã rồi mới chọn bộ sử dụng. Nút đổi phiên bản trong demo chỉ thay ảnh xem trước.

## Tạo hình và màu

> **Người chơi đổi hướng ngày 29/12/2026.** Chủ dự án muốn nhân vật to hơn, có nét chibi vừa phải và màu không nhạt. Người chơi theo [bản vẽ mới](../handoff/2026-12-29/ve-lai-nhan-vat.md): 3,5 đầu, một góc nhìn, ít dáng. Tỉ lệ 5,5–6 đầu và câu "tránh chibi" bên dưới chỉ còn cho NPC, tới khi mẫu mới được duyệt.

Vẽ 2D bán hiện thực với nét viền thanh, tóc chia lọn, vải có nếp và độ bóng nhẹ, kim loại bắt sáng. Giữ gương mặt có thần thái, tránh tỉ lệ chibi, pixel thô và hiệu ứng giả 3D. Nhân vật trong game cao 5,5–6 đầu. Tranh lớn guofeng cao 7,5–8 đầu. Đo từ đỉnh sọ dưới trâm tới cằm. Chủ dự án chốt tỉ lệ này ngày 27/12/2026 theo bản thử `v4-nam-1`.

Giữ màu nhận diện, trang phục và phụ kiện đúng truyện và mẫu đã duyệt. Dùng bảng sau để thống nhất ánh sáng và chất liệu.

| Ngọc sáng | Kem ngà | Vàng ấm | Lam ngọc | Đỏ son | Viền mực |
|---|---|---|---|---|---|
| `#58D6B0` | `#FFF3D6` | `#EAB85C` | `#398EAC` | `#D95748` | `#292536` |

### Đồng bộ nét và màu toàn bộ V4

Chủ dự án chốt ngày 28/12/2026: quái và boss vẽ mềm, nét mảnh như nhân vật nam, cả bộ V4 nhất quán một cách phối màu. Mẫu gốc luôn là `v4-nam-4/`. Không lấy Sa Hạt hay hình quái viền đậm làm mẫu nét.

| Phần | Luật |
|---|---|
| Viền | Mảnh, màu chàm khói `#292536`, nhạt dần ở phía sáng. Không viền đen hoặc nâu đen dày |
| Bóng | Màu gốc của vật ngả lạnh về chàm, chuyển mềm. Không mảng cel cứng, không đen đặc |
| Sáng | Từ trên bên trái, ngả kem ngà `#FFF3D6` |
| Viền sáng của người | Mảnh, lạnh `#9AD8E8`, chỉ ở mép trên bên trái của tóc và vai, theo [bảng màu tông lạnh](../assets/imagegen/mau/bang-mau.md#đã-chốt) |
| Màu riêng | Mỗi con, mỗi món giữ màu nhận diện. Thân dịu, màu rực chỉ ở điểm nhấn: mắt, ngọc, lửa, khe nứt |
| Màu nhấn | Ưu tiên ngọc, vàng, lam, đỏ trong bảng trên. Hiệu ứng theo màu hệ đã có |

Chủ dự án chốt thêm ngày 29/12/2026: toàn game theo [tông lạnh, cô tịch, tương phản cao](../assets/imagegen/mau/bang-mau.md#đã-chốt). Áo thiên về trắng ngà, đen mực, lam trầm, mỗi món vẫn giữ một màu nhấn riêng. Áp dụng cho bộ hình bắt đầu vẽ từ ngày này.

Nền bản đồ dịu hơn nhân vật và quái, không viền quanh mảng đất. Quái nổi trên nền bằng sáng tối, không bằng cách tô đậm viền. Hiệu ứng nền đen không có viền mực. Kiểm người và quái bằng [script đo nét và màu](../handoff/2026-12-28/do-net-mau.py), rồi đặt cạnh nam trên cùng nền để xem bằng mắt.

## Mẫu nam mặc định

Giữ áo trắng kem nhiều lớp thêu mây lam ngọc, đai xanh đậm, hạt ngọc lục bảo và tua vàng. Tóc đen dài cài trâm bạc. Giày thấp xanh xám tách rõ khỏi phần quấn chân đen.

Tranh guofeng toàn thân dọc 2:3 đặt nhân vật trên đỉnh núi giữa biển mây lúc bình minh, có linh khí ngọc nhẹ. Xuất thêm bản trong suốt cho giao diện. Giữ riêng hiệu ứng phép, hào quang, bóng đất và hạt sáng khỏi sprite gameplay.

## Nhất quán giữa giao diện và chuyển động

- Dùng cùng mẫu tạo hình đã duyệt cho tranh lớn, ảnh tách nền UI và mọi bộ khung của nhân vật. Đặt các bản cạnh nhau để đối chiếu khuôn mặt, màu tóc, cổ áo, hoa văn, giày, trâm và mặt đai. Tranh lớn và gameplay có tỉ lệ riêng. Khi so hình gốc với bản tách nền UI, căn theo mắt và đế giày để phát hiện nét vẽ hoặc phụ kiện bị đổi.
- Khung UI gỗ ngọc, viền vàng thanh và icon vẽ tay theo [chuẩn UI của game](https://github.com/giathanh/van-hon-van-dao/issues/56). Khi đổi trạng thái nút, giữ nguyên vị trí biểu tượng. Icon chiêu, hiệu ứng và động tác phải cùng thể hiện đúng hệ, màu và thời điểm ra chiêu.
- Ghi bên trái và phải theo cơ thể nhân vật. Xoay qua bốn hướng để kiểm trâm, hạt ngọc, tua đai và tay cầm vũ khí. Phụ kiện có thể bị che theo góc nhìn, nhưng không tự đổi bên hoặc biến mất giữa hai khung cùng góc.
- Xem liền mạch các đoạn đứng → đi → dừng, đi → ra đòn → đứng, đứng → thi pháp → đứng và trúng đòn → hồi phục hoặc gục. Kiểm ở tốc độ thường và ¼. Không để nhân vật nhảy vị trí, đổi cỡ, trượt chân, đổi tay hay đổi trang phục tại điểm nối.
- Khi có bản tích hợp, đối chiếu với GIF trên cùng cảnh. Kiểm thời điểm tay chạm mục tiêu hoặc phát phép với hiệu ứng và phản hồi UI. Ghi riêng phần mới kiểm bằng ảnh tĩnh, GIF và phần đã chạy trong game.

## Nhịp GIF thử nghiệm

Thời lượng tính cho một lượt ở một hướng. Ra đòn và thi pháp dùng nhịp thay đổi theo động tác. Giữ tổng thời lượng khi phân bổ thời gian từng khung.

| Động tác | Hướng | Khung mỗi hướng | Tổng khung | Thời lượng | Điểm cần thấy |
|---|---:|---:|---:|---:|---|
| Đứng | 4 | 4 | 16 | 1.600 ms | Nhịp thở, tóc và áo lay nhẹ |
| Đi | 4 | 8 | 32 | 640 ms | Chuyển trọng tâm, hai bên đổi bước rõ, tay chân đối pha |
| Ra đòn thường | Phải | 6 | 6 | 420 ms, [chia theo vũ khí](../assets/imagegen/mau/README.md#ra-đòn-và-vận-công) | Lấy đà, tăng tốc, chạm, thu về |
| Thi pháp | Phải | 6 | 6 | 720 ms | Tụ khí, kết ấn, phát chiêu |
| Trúng đòn | Phải | 3 | 3 | 270 ms | Giật lùi, mất thăng bằng, hồi phục |
| Gục | Phải | 6 | 6 | 900 ms | Khuỵu chân, ngã, nằm gục. Game thêm linh khí |

## Kiểm trước khi trình duyệt

- Giữ PNG gốc. Sheet nhân vật dùng nền phẳng `#FF00FF`, chừa lề, không chữ hay bóng đổ. Sau tách nền, kiểm trên nền sáng, tối và ảnh bản đồ thật. Không còn viền hồng nhìn thấy, khung thiếu, chi tiết cụt hoặc sai trang phục và phụ kiện.
- So với dáng chuẩn cùng nhân vật, cỡ đầu lệch tối đa 3%, chiều cao khi đứng lệch tối đa 2%. Giữ đường chân và điểm neo nhất quán. Chân trụ lệch tối đa 2 px trên sprite xuất trong thời gian bám đất.
- Nhân vật người chơi để tay trống, lưu vị trí nắm và kiểm ghép vũ khí. Đạo Ảnh giữ vũ khí theo truyện. Kiểm tay cầm ở cả hai hướng.
- Xuất GIF ở cỡ người đứng cao 90 px, tốc độ thường và ¼. Giữ cùng tỉ lệ khi nhân vật cúi hoặc ngã. Kiểm chỗ nối vòng của dáng đứng và đi.
- Vẽ, kiểm và sửa trước khi trình duyệt. Nếu cùng lỗi vẫn còn sau ba lần sửa, báo chủ dự án quyết định và lưu bản thử kèm vị trí lỗi.

## Mốc duyệt

1. Nam mặc định đứng bốn hướng và một tranh lớn. Đối chiếu V3 với V4 ở cỡ gốc và 90 px trên nền sáng, tối và bản đồ thật.
2. Đứng và đi đủ bốn hướng.
3. Ra đòn, thi pháp, trúng đòn và gục.
4. Kiểm đủ 69 khung, GIF và ảnh đối chiếu V3 với V4.
5. Sau khi chủ dự án duyệt mẫu nam, tiếp tục với nữ mặc định rồi 12 Đạo Ảnh.
