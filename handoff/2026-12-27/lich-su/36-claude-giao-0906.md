# Sửa sáu chiêu Kiếm, Đao và vẽ năm chiêu Trượng · 27/12/2026 lúc 09 giờ 06

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Theo [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25). Làm việc 1 trước, vì việc 2 dùng cùng cách tách nền. Hết hạn mức giữa chừng thì giao Claude phần đã xong và ghi rõ phần còn lại. Đường dẫn hình tính từ `assets/imagegen/hieu-ung/ban-thu/`.

## Claude đã kiểm

- **Nhân vật đạt**, và được phát hành cùng bản bàn giao này. Đủ 384 PNG, 220 WebP đúng bản đã duyệt, Tần Mặc không đổi, hai catalog qua `--check`. Đã xem 220 WebP trên nền sáng và tối. Ở cỡ thẻ không thấy quầng sáng. Phóng to thì tóc và gấu áo của Tiêu Chiêu Nguyệt, Lạc Kinh Hồng, Tô Vấn, Cầm Vân Khanh còn ánh hồng tím mảnh. Đó là hình chủ dự án đã duyệt nên **không sửa** khi chưa có lệnh.
- **Đạt, không cần sửa:** `luu-van-thu-6`, `tat-phong-hoan-2`.
- **Đúng ý, còn lỗi nhỏ:** sáu chiêu ở việc 1. Hình chính, bốn pha và số lượng kiếm, lưỡi đao, đầu sói đều đúng.
- Chưa xem GIF chạy liên tục, chưa mở catalog bằng Chrome, chưa thử trong game.

## Việc 1: sửa sáu chiêu, chủ yếu bằng script

Xem [ảnh phóng to các lỗi A–F](../../../assets/imagegen/hieu-ung/ban-thu/kiem-dao-loi-0906.png).

**Lỗi chung là quầng tối bẩn quanh sao và mảnh vỡ trên nền sáng.** Script cũ nhân alpha 3,2 lần cho mọi điểm nên ánh sáng mờ thành khói đen. Dùng hàm `cut()` trong [`tach-nen.py`](../tach-nen.py) thay cho `extract()`: điểm mờ giữ alpha thấp và màu sáng, nét vẽ vẫn đục. Claude đã thử trên năm khung: tuyết sạch, nền đêm gần như không đổi. Xem [ảnh so sánh cũ và mới](../../../assets/imagegen/hieu-ung/ban-thu/tach-nen-so-sanh.png).

Hàm này làm trong các vật liệu tối, nên không dùng cho đá của Huyết Nham và mực của Bút.

| Lưu vào | Lỗi và cách sửa |
|---|---|
| `cuong-lang-dot-2` | **A.** Khung 1 và 2: đuôi bờm bên trái bị cắt thẳng đứng, có sẵn trong `gen.png`. Dùng ImageGen sửa riêng hai ô này cho bờm vuốt nhọn và cách mép ô ít nhất 8%, giữ nguyên đầu sói. Hoặc vuốt nhọn từng lọn bằng script, không làm mờ cả mép. Khung 1 và 2: sao đè lên mắt, dời sao xuống bờm. Cả tám khung: tách nền lại. |
| `sa-bao-tram-2` | **B.** Khung 1–5: sao cũ trên lưỡi đao có gai nâu đen. Tách nền lại, còn gai thì xóa sao cũ và giữ sao mới. |
| `phong-hoi-3` | **C.** Khung 0–7: chóp xám quanh sao cũ gần mũi, xóa sao cũ đó. Khung 5: xóa cặp cung mờ phía ngoài để còn đúng hai dải. Khung 7: xóa hai cung mờ, chỉ giữ mảnh băng. |
| `thanh-phong-bat-tuyet-3` | **D.** Khung 2–5: thân kiếm cũ màu xám trắng còn lòi ra cạnh kiếm xanh mới, trên nền đêm trông như hai kiếm lệch nhau. Đổi điểm sáng xám quanh mỗi kiếm sang màu dải gió bên cạnh. Khung 4–5: xóa gai xám trên kiếm trên cùng. |
| `huyet-nham-luyen-the-2` | **E.** Khung 6–7: đáy mảnh vỡ bị xén theo một đường ngang. Xóa vệt đất phẳng ở hai khung này, giữ các mảnh rời nguyên hình. Khung 0–5 giữ nguyên, không tách nền lại. |
| `ban-nguyet-2` | **F.** Khung 0: xóa hai đốm xám. Khung 6: quầng xám quanh mảnh dưới. Khung 7: sao trên thành khối tám gai, vẽ lại thành sao bốn cánh. |

## Việc 2: năm chiêu Trượng

Mỗi chiêu một `ve_hinh`, tối đa ba agent cùng lúc. Theo [quy cách và prompt mẫu](../hieu-ung-chieu.md). Hệ băng, hai màu xanh lam nhạt và trắng, ánh ngọc nhẹ. Nghề của Trượng là y thuật dùng châm, nên nét mềm và tròn, không sắc cạnh như Kiếm.

Điền vào `Sparkle`: `round translucent jade dew drops and slim polished ice needles; each drop holds one tiny crisp highlight`. Khi tan: `the dew bursts into small round beads`.

| Chiêu | Lưu vào | Cỡ, thời lượng | Điền vào `Effect` | `Direction` |
|---|---|---|---|---|
| Thường · Lạc Diệp | `lac-diep-1` | 128 px, 400 ms | `exactly three slim ice needles fanning out from one point at the left, each trailing one small jade leaf. Cell 2: three short points close together; cell 3: needles at 45% of the cell width, fan half open; cell 4: tips at 65%; cells 5 and 6: tips at 82%, fan fully open, about 50 degrees wide. Exactly three needles and three leaves` | `left to right, spreading` |
| Q · Xuyên Huyệt | `xuyen-huyet-1` | 192 px, 600 ms | `one single long ice needle driving straight right into one bright acupoint dot at 70% of the cell width, then one thin ring locks shut around the dot. Cell 2: needle tip at 30%; cell 3: at 50%; cell 4: tip touches the dot; cell 5: an open ring, two arcs, around the dot; cell 6: the ring closed with four small lock marks. One needle, one ring, no magic circle, no writing` | `left to right` |
| W · Thanh Vụ | `thanh-vu-1` | 192 px, 600 ms | `a low bank of pale jade mist creeping along the ground, whose front edge curls into three hooked claw shapes made of mist. The mist stays in the lower 45% of the cell and spreads from the centre to both sides, wider in every cell from 2 to 5; the claws rise and curl in cells 4 and 5 and rake down in cell 6. Drawn as crisp layered brush curls, not blurred smoke. No lotus, no plus sign, no skull, no hand` | `outward along the ground` |
| E · Hồi Xuân Liên Châm | `hoi-xuan-lien-cham-1` | 192 px, 600 ms | `eight slim ice needles standing in a wide ring around an empty centre, joined tip to tip by one glowing thread that draws the outline of an open flower. Cell 2: four needles, no thread; cell 3: eight needles; cell 4: the thread links half of them; cells 5 and 6: the whole flower outline is closed and dew runs along the thread. The centre stays empty for a standing person. No column of light, no plus sign` | `around the ring, then gently upward` |
| R · Bách Mạch Quy Nguyên | `bach-mach-quy-nguyen-1` | 256 px, 1000 ms | `a wide web of glowing meridian lines like tree roots, with about twelve ice needles at the ends of the branches. Cells 1 and 2: roots grow outward from a small ring; cells 3 and 4: roots reach full width with a needle at every end; cell 5: needles are pulled halfway back along the roots; cell 6: every needle tip bursts into a small crisp dew flower. Keep an empty oval, 25% of the cell wide and 40% high, in the middle. No dragon, no lightning, no human body` | `outward, then back to the centre` |

- Dán `thap-tam-kiem-anh-3/gen.png` để lấy độ hoàn thiện của nét, không chép bố cục hay chất băng sắc cạnh.
- Mọi hình chính cách mép ô ít nhất 8%, để không bị cắt như bờm sói.
- Thanh Vụ thấp dưới thắt lưng nhân vật cao 80 px. Hồi Xuân và Bách Mạch vẫn thấy rõ mặt và thân người đứng giữa.
- Sương mờ dễ thành khói xám: tách nền bằng `cut()` rồi xem trên tuyết trước khi thêm sao.

## Đạt khi

- [ ] Hết lỗi A–F khi phóng 3 lần trên nền tuyết và nền đêm.
- [ ] Trên tuyết không còn quầng tối quanh sao, mảnh vỡ và nét vẽ. Số đo: mỗi khung có dưới 5 điểm alpha 40–200, chênh RGB dưới 25 và kênh sáng nhất dưới 200.
- [ ] Trượng đúng ba châm, một châm, ba móng vuốt sương, tám châm và khoảng mười hai châm. Che tên vẫn đoán được chiêu.
- [ ] Khung 1–5 khác nhau rõ, khung 6–7 là hạt và mảnh sắc nét, vùng trắng dưới 15%, không cắt mép.
- [ ] Mỗi thư mục mới có tám WebP, `gen.png` hoặc ghi rõ nguồn, `prompt.txt`, `chieu.gif`, `tren-nen.png`, `nen-trang.png` và `kiem-tra.txt`.
- [ ] Dựng lại bảng năm chiêu và atlas 2048×1024 cho Kiếm, Đao và Trượng. Trượng thêm một ảnh W và E phủ lên nhân vật.

Xong thì giao Claude kiểm, kèm prompt đã dùng. Không commit.

## Giữ nguyên

- Không ghi đè bản thử cũ, hai chiêu R đã duyệt, bộ nhân vật, chân dung còn chờ, Muse, `world-v3/` hay Tần Mặc. Không commit hình chưa duyệt.
- Trượng đạt thì tới Quyền, Cung, Quạt, Thương, Bút. Chủ dự án duyệt chung khi vẽ xong.
- Các việc chờ khác ở [bảng trạng thái](../../README.md#việc-và-trạng-thái).
- Claude giữ đề xuất issue game [đặt chân Huyết Nguyệt ở hàng 214/256](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png), chờ lệnh đăng.
- Các bản thử từ 02 giờ 36 chưa sao lưu.
