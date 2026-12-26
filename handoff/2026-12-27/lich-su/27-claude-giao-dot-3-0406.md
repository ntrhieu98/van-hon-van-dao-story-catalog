# Đợt 3: chi tiết của Ách, Vân Hạc, Tịch Dao · 27/12/2026 lúc 04 giờ 06

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao lúc 03 giờ 59](26-codex-nhom-3-ban-3-0359.md). **Bước chân cả 13 người đã đạt, dây câu của chín người đã sạch.** Còn đợt 3 của [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17) và vài mảnh vụn. Xong lượt này thì Claude gửi chủ dự án duyệt một lần. Chủ dự án chưa duyệt hình nào ở đây.

Mọi đường dẫn dưới đây tính từ `assets/imagegen/sheets/characters/`. Bản mới lưu trong `ban-thu/13-nhan-vat/`.

## Việc 1: dọn mảnh vụn, chỉ dùng script

[Ảnh sáu chỗ cần dọn, theo thứ tự bảng](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/dot-3-don-nho.png). Khung không có trong bảng chép nguyên.

| Nguồn | Lưu vào | Khung | Cách sửa |
|---|---|---|---|
| `charf/buoc-chan-3` | `charf/buoc-chan-4` | Xuống 1 và 3 | Xóa mảnh vàng hồng rời dưới dải lụa bên phải, quanh cột 132–136, hàng 170–177. Ở xuống 3 mảnh dính viền váy: giữ viền váy |
| `char/buoc-chan-3` | `char/buoc-chan-4` | Trái 3, rồi lật sang phải 3 | Đổi mảng đỏ tía ở mép trước ống ủng, cột 73–80, hàng 224–234, về màu ống ủng bên cạnh |
| `char/buoc-chan-3` | `char/buoc-chan-4` | Xuống 0 | Bỏ móc đen lởm chởm dưới cổ tay áo bên trái màn hình, cho viền vạt áo chạy liền |
| `day-cau-1` | `day-cau-2`, đủ 18 khung | `langhau` life 0 và 1 | Trả lại viền tối và thân cần sát đầu cần bị xóa lẫn với dây. Xóa vài điểm mờ còn sót dưới cần |

## Việc 2: Ách, `donthien`, chỉ dùng script

[Hiện trạng: hàng đầu là khung đi, bốn hàng sau là khung hành động](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/dot-3-hien-trang-donthien.png). Lưu 16 khung hành động vào `donthien/hanh-dong-1/`. Nguồn là `review/frames/cast-donthien-*`, riêng `life-0` và `life-1` lấy từ `day-cau-2`.

- **Thêm liềm trên lưng** cho `cast` 0–3 và `meditate` 0–3. Cắt liềm và đoạn cán lộ trên vai từ `donthien2/buoc-chan-3`, khung **phải 1**, vì khung hành động cũng quay sang phải. Đặt **dưới** lớp thân, ló ra sau mũ và vai như khung đi, cùng một vị trí so với đầu ở cả bốn khung mỗi hàng. Cán phải khuất hẳn vào thân, không đứt lơ lửng.
- Khổ khung không đủ chỗ cho liềm thì nới khung và giữ nguyên vị trí chân so với tâm khung. Ghi khổ cũ và mới vào `prompt.txt`.
- **Đổi áo nâu về đen** như khung đi, ở cả 16 khung. Chỉ đổi vải tối; giữ mặt nạ, tay, xương vàng, cần câu, cây và đất. Trung bình của điểm ảnh tối (kênh lớn nhất dưới 130) hiện là RGB 50, 31, 32, khung đi là 51, 40, 38. [khop-mau.py](../khop-mau.py) đổi cả hình, nên chỉ áp dụng trong mặt nạ vải.
- Hàng câu cá và trồng cây không đeo liềm, giữ nguyên vì #17 không yêu cầu.

## Việc 3: Vân Hạc, `thienco`, dùng ImageGen

[Hiện trạng](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/dot-3-hien-trang-thienco.png). Truyện ghi "đạo bào trắng viền đen như lông hạc". Khung đi có cổ, cổ tay và gấu áo tua lông đen, còn khung hành động là viền trơn có hoa văn. Lưu 16 khung vào `thienco/hanh-dong-1/`.

Ảnh 1 là `nhan-vat/cast-thienco.png`, ảnh 2 là sheet của `thienco/buoc-chan-3`:

~~~text
Edit image 1, a 4 by 4 pixel art action sprite sheet. Keep the exact grid, all 16 poses, body size, face, long white beard and hair, crown, hands, belt, jade pendant, white robe, boots, props, colors, spacing and flat #FF00FF background. Make ONLY this correction:
The smooth black trim on the collar, sleeve cuffs and robe hems becomes black crane feather trim, exactly like the collar, cuffs and hem in the front view of image 2: short overlapping black feathers with a soft ragged outer edge, same width as the current trim, dark charcoal with faint gray feather lines. All 16 figures get the same feather trim.
Change nothing else. No fur on the white cloth, no feathers on the hair, no text, grid lines, ground shadow, glow or effects. Do not crop hair, sleeves, fishing rod or footwear.
~~~

- Làm một khung `cast-0` cho đạt trước, rồi mới làm cả sheet.
- Chỉ lấy vùng viền cổ, cổ tay và gấu của hình mới, ghép vào khung gốc bằng mặt nạ. Mặt, tóc, tay, ngọc và dáng phải là của khung gốc. `life-0` và `life-1` ghép lên bản trong `day-cau-2`.

## Việc 4: Tịch Dao, `liumy`

[Hiện trạng](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/dot-3-hien-trang-liumy.png) · [Giày ở hàng trái và hàng lên](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/dot-3-giay-liumy.png)

1. **Giày trước.** 12 khung hành động lộ chân và hàng đi xuống đều mang hài đen đế thấp. Hàng trái và hàng lên của `liumy/buoc-chan-2` lại là ủng cổ cao buộc dây. Đổi ủng thành hài đen như `cast-liumy-attack-0`, thấy một chút mu bàn chân. Giữ nguyên vị trí, góc và độ sáng gần xa của từng bàn chân. Dùng ImageGen nếu script không ra hình hài, rồi chỉ ghép vùng dưới gấu váy. Lật trái sang phải.
2. **Áo tím thẫm sau cùng, bằng script.** Chủ dự án đã chốt tím thẫm. Đổi hue của vải áo sang 270–275° ở 16 khung đi, 16 khung hành động và sáu chân dung trong `chan-dung/portrait-liumy.png`. Hue hiện tại đo được: khung đi 263°, khung hành động 261°, chân dung 248°.
3. Giữ độ đậm và độ sáng của sprite. Áo chân dung đang là xanh chàm đậm hơn, nên chỉnh thêm độ đậm cho cùng màu với sprite; màu trung bình của áo sprite khoảng RGB 58, 38, 72.
4. Không đổi tóc bạc, chỉ bạc, đai, đàn, ngọc trai đen, da, giày, cần câu, cây và nền hồng của sheet chân dung. Cách làm mặt nạ và lưu ý viền: mục "Áo Tịch Dao" của [bàn giao gốc](07-claude-giao-13-0052.md#thứ-tự-làm).

Lưu vào `liumy/buoc-chan-3/`, `liumy/hanh-dong-1/` và `liumy/chan-dung-1/`. `life-0` và `life-1` lấy từ `day-cau-2`.

## Người chơi nữ: đốm hồng đã hết

Claude đo 12 khung xuống, trái, lên của `charf/buoc-chan-3`: không còn điểm ảnh hồng tím nào ở nửa trên. Không cần sửa thêm.

## Đạt khi

- [ ] Mỗi dòng trong bảng việc 1 hết lỗi ở 3×, điểm ảnh ngoài chỗ sửa không đổi so với nguồn.
- [ ] Ách có liềm ở đủ tám khung niệm chú và ngồi thiền, không nhảy vị trí giữa các khung cùng hàng, không che mặt hay tay.
- [ ] Áo Ách ở khung đi và khung hành động đặt cạnh nhau trông cùng một màu đen.
- [ ] Vân Hạc có viền lông ở cả 16 khung, cùng kiểu với khung đi xuống. Mặt, tay, ngọc bội không đổi.
- [ ] Tịch Dao mang hài ở mọi khung. Áo tím thẫm cùng màu ở khung đi, khung hành động và chân dung, không ngả hồng ở viền.
- [ ] Cỡ người và vị trí chân của khung hành động không đổi, độ cao mắt lệch không quá 5% so với khung đi.
- [ ] [do-lech-khung.py](../do-lech-khung.py) cho ba bộ đi mới: cao lệch không quá 4 px, sáng không quá 112%. Số đổi chân ngang của `liumy` không giảm quá 5 điểm so với `buoc-chan-2`.
- [ ] Mỗi thư mục có đủ PNG, sheet, `prompt.txt` và `so-sanh.png` trước và sau ở 3×; bộ đi có thêm `bon-huong.gif`. Thêm một ảnh gộp ba người ở cỡ 75 px, khung đi cạnh khung hành động.

Việc 2, 3, 4 độc lập nên chia được cho ba subagent. Việc 1 làm trước vì việc 2–4 dùng `day-cau-2`.

## Đã chốt đạt, không sửa thêm

- Dáng đi: `thienco/buoc-chan-3`, `donthien2/buoc-chan-3`. `char` và `charf` đạt sau khi dọn mảnh vụn. Chín người còn lại theo [danh sách lúc 03 giờ 42](23-claude-giao-sua-0342.md#đã-chốt-đạt-không-sửa-thêm); riêng `liumy` chỉ đổi giày và màu áo như trên.
- Chiêu: `huyet-nguyet-duong-khong-2/`, `thap-tam-kiem-anh-3/`, `luu-van-thu-4/`.
- Bỏ qua vì không thấy ở cỡ thật: `char` xuống 2 dải xanh hơi ngắn và còn vệt nâu mờ cạnh nút; `char` trái 0 hai ống ủng gần cùng độ tối; `donthien2` lên 2 có mảng tối ở mép đai, trái 1 và 3 ủng hơi xanh; `thienco` xuống 2 có vài điểm mờ trong khe tay, trái 1 và 3 đuôi đai hơi đỏ.

## Claude đã kiểm và chưa kiểm

- Hai subagent xem ba hàng của bốn người. Claude tự mở hàng trái của cả bốn, hàng xuống của `char` và `charf`, hàng lên của `donthien2` và `charf`. Chạy lại `do-lech-khung.py`: cao lệch tối đa 2 px, sáng tối đa 112%. So từng điểm ảnh với bản 2: chỉ đúng các khung được giao là thay đổi, 16 khung phải đúng là ảnh lật.
- Dây câu: so 18 khung với nguồn. Khổ ảnh giữ nguyên, phần đổi chỉ nằm ở vùng dây và phao. Đã phóng to đầu cần của ba người, vòng dây và giày `chudat`, giày `tuyetvu`; tay `namcung` xem ở 2,5×.
- Chưa chạy lại `kiem-nhan-vat.py`, nên số đổi chân ngang là số Codex ghi. Chưa xem GIF chạy, chưa đóng atlas, chưa kiểm trong game, trên điện thoại, lớp trang phục của `char`, `charf`. Các bản từ 02 giờ 36 chưa sao lưu.

## Giữ từ các bản trước

- Không ghi đè sheet chính, `frames/`, `review/`, `chan-dung/`, WebP đang dùng, Muse, `world-v3/`, Tần Mặc và mọi bản thử cũ. Không commit hình chưa duyệt. Chưa vẽ 37 chiêu còn lại.
- Sau khi chủ dự án duyệt chiêu, ghi yêu cầu [đặt chân ở hàng 214 của khung 256 px](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png) cho Huyết Nguyệt vào đề xuất issue game, rồi chờ lệnh đăng.
- Đợt 1, sao lưu cũ và các việc chờ chủ dự án: giữ theo [danh sách lúc 02 giờ 06](15-claude-ve-lai-0206.md#giữ-từ-các-bản-trước) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

Xong thì giao Claude kiểm, kèm prompt đã dùng. Hết hạn mức giữa chừng thì ghi rõ phần đã xong.
