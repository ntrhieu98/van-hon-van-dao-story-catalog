# Sửa cổ chân, vai áo và vài vệt sót của đợt 3 · 27/12/2026 lúc 04 giờ 22

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao lúc 04 giờ 14](../lich-su/28-codex-dot-3-0414.md) của [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17). **Sáu chỗ dọn đã sạch. Liềm và áo đen của Ách, áo tím 32 khung của Tịch Dao đã đạt.** Còn bốn chỗ dưới đây, xong thì gửi chủ dự án duyệt. Chủ dự án chưa duyệt hình nào ở đây.

[Ảnh chỉ lỗi, theo thứ tự bốn việc, kèm mẫu hài](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/dot-3-lan-0414-loi.png). Mọi đường dẫn dưới đây tính từ `assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/`. Lưu vào thư mục mới, khung không nhắc tới thì chép nguyên.

## Việc cần làm

| Nguồn | Lưu vào | Lỗi | Cách sửa |
|---|---|---|---|
| `liumy/buoc-chan-3` | `liumy/buoc-chan-4` | Cổ chân, chi tiết ở mục dưới | Script, theo mục dưới |
| `liumy/chan-dung-1` | `liumy/chan-dung-2` | Cả sáu ô còn mảng xanh chàm ở hai vai, sát tóc, ranh giới là đường chéo thẳng do mặt nạ cắt | Nới mặt nạ tới sát tóc và viền áo, rồi đổi màu như phần áo bên cạnh. Không chạm tóc, chỉ bạc, ngọc |
| `donthien/hanh-dong-1` | `donthien/hanh-dong-2` | Đánh 0: đốm hồng tím giữa bàn tay trên và mũ, quanh cột 185–195, hàng 85–105. Có sẵn từ bản gốc | Đổi sang màu vải đen ngay dưới đốm, giữ ngón tay và viền mũ |
| `thienco/hanh-dong-1` | `thienco/hanh-dong-2` | Vệt trắng xám của lòng tay áo cũ còn lọt giữa lông: đánh 0 và 1, niệm 0, 1 và 2. Rõ nhất ở niệm 2, quanh cột 205, hàng 105–135 | Đổi vệt nằm lọt trong lông sang màu lông tối ngay cạnh. Giữ mép vải trắng thật của tay áo và gấu |

## Cổ chân Tịch Dao

Hình hài đã đúng. Lỗi nằm ở phần nối giữa hài và ống quần hoặc gấu váy:

- **Trái 0, 2, xuống 0, 2, lên 0, 2:** giữa da và ống quần có một ống xám đen phẳng, ở trái 0 và 2 còn cắt chéo ngang mu bàn chân. Trông như tất cao hoặc phần ủng còn sót. Đổi cả ống này thành da cổ chân, liền từ miệng hài lên ống quần. Lấy tông và bóng của cổ chân trong `liumy/hanh-dong-1/frames/cast-liumy-attack-0.png`; chân xa tối hơn chân gần, sát ống quần có một viền bóng tối.
- **Mọi khung đi:** viền quanh cổ chân là chấm đỏ xen kẽ. Đổi thành nét nâu đen liền như viền của `cast-liumy-attack-0`.
- **Trái 1:** hài sau đen bóng, khác hẳn hài trước xám xanh, lại có vạch đen rời cạnh gấu váy. Đưa về cùng màu hài trước, tối hơn một chút, xóa vạch rời.
- **Trái 3:** xóa đốm hồng trên mu bàn chân sau.
- **Lên 3:** cổ chân của bàn chân nhấc đang là một khoanh vàng, xám, vàng. Đổi thành một đoạn da liền từ gấu váy tới gót hài.
- Lật bốn khung trái sang phải. Vị trí, góc bàn chân và khổ 158 × 246 giữ nguyên.

Ưu tiên script. Nếu tô không ra hình cổ chân thì dùng ImageGen cho riêng vùng chân của khung đó, dán trái 0 phóng to và `cast-liumy-attack-0` làm mẫu, rồi chỉ ghép phần dưới gấu váy:

~~~text
Edit image 1, one pixel art walking frame. Image 2 is the same woman with the correct feet. Change ONLY the ankles: replace the flat dark gray tube between each slipper and the trouser cuff with bare warm skin, shaded like the ankle in image 2, with one continuous dark brown outline. Keep both black slippers, their exact position, angle and size, the trousers, the robe, the pose and the flat #FF00FF background. No socks, boots, straps, red pixels, text or shadow.
~~~

## Đạt khi

- [ ] Ở 6×, cổ chân cả 16 khung đi là da liền, không còn ống xám, đường cắt chéo, chấm đỏ hay khoanh màu. Đặt cạnh `cast-liumy-attack-0` trông cùng một đôi chân.
- [ ] Ngoài vùng dưới gấu váy, khung đi giống từng điểm ảnh với `buoc-chan-3`. Số đổi chân ngang không dưới 54, hàng phải là ảnh lật đúng của hàng trái.
- [ ] Vai áo cả sáu chân dung một màu tím liền, tóc và ngọc không đổi.
- [ ] Ách đánh 0 hết đốm hồng, Vân Hạc hết vệt trắng trong lông. Các khung khác của hai thư mục giống từng điểm ảnh với nguồn.
- [ ] Mỗi thư mục có đủ PNG, sheet, `prompt.txt` và `so-sanh.png`; khung đi có thêm `bon-huong.gif` và ảnh vùng giày 6×.

Bốn việc độc lập nhưng đều nhỏ. Nên làm cổ chân trái 0 cho đạt trước rồi mới làm các khung còn lại.

## Đã chốt đạt, không sửa thêm

- `char/buoc-chan-4/`, `charf/buoc-chan-4/`, `day-cau-2/`, `liumy/hanh-dong-1/`. Các bộ khác giữ theo [danh sách lúc 04 giờ 06](../lich-su/27-claude-giao-dot-3-0406.md#đã-chốt-đạt-không-sửa-thêm).
- Bỏ qua vì không thấy ở cỡ thật: cổ tay nhỏ của Vân Hạc ở thiền 1, 3 và đánh 0 gần như trơn, viền cổ khuất sau râu; cổ tay áo Ách ở thiền 1 hơi nâu; ngọc bội Tịch Dao ánh xanh khi đi, đen khi hành động.

## Claude đã kiểm và chưa kiểm

- Ba subagent xem ba nhân vật. Claude tự mở sáu chỗ dọn ở 8×, 16 khung của Ách và Vân Hạc, chân dung, vùng giày ở 6× và phần lớn khung hành động của Tịch Dao.
- So điểm ảnh: người chơi nam, người chơi nữ và dây câu chỉ đổi đúng bảy khung được giao; hàng phải của ba bộ đi là ảnh lật đúng; khổ và đáy của 48 khung hành động không đổi.
- [do-lech-khung.py](../do-lech-khung.py): cao lệch tối đa 4 px, sáng tối đa 110%. Đổi chân ngang: nam 62, nữ 28, Tịch Dao 59, không giảm. Áo Tịch Dao 271° ở khung đi và hành động, 270° ở chân dung.
- Chưa chạy `side` của `kiem-nhan-vat.py`, chưa xem GIF chạy, chưa đo độ cao mắt, chưa đóng atlas, chưa kiểm trong game, trên điện thoại và lớp trang phục. Các bản từ 02 giờ 36 chưa sao lưu.

## Giữ từ các bản trước

- Không ghi đè sheet chính, `frames/`, `review/`, `chan-dung/`, WebP đang dùng, Muse, `world-v3/`, Tần Mặc và mọi bản thử cũ. Không commit hình chưa duyệt. Chưa vẽ 37 chiêu còn lại, chưa thay đợt 1 vào bộ đang dùng.
- Các phần khác, gồm yêu cầu đặt chân của Huyết Nguyệt và việc chờ chủ dự án, giữ theo [bản lúc 04 giờ 06](../lich-su/27-claude-giao-dot-3-0406.md#giữ-từ-các-bản-trước) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).
- Khi bốn việc trên đạt, Claude chạy [anh-duyet.py](../anh-duyet.py) để dựng ảnh duyệt từ bản mới nhất, rồi gửi chủ dự án một lần: bước chân 13 người, dây câu, chi tiết đợt 3 và ba mẫu chiêu của [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25).

Xong thì giao Claude kiểm, kèm prompt đã dùng. Hết hạn mức giữa chừng thì ghi rõ phần đã xong.
