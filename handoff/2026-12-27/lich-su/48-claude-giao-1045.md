# Xếp lại Bát Môn Kim Tỏa và dọn hai vết ở Tinh La · 27/12/2026 lúc 10 giờ 45

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Theo [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25). Cả hai việc đều dùng nguồn cũ, không vẽ mới. Tên thư mục hình tính từ `assets/imagegen/hieu-ung/ban-thu/`, chỉ có trên máy. Đếm khung từ 0.

## Claude đã kiểm 14 bản thử

- **Đạt, giữ nguyên, 12 chiêu:** `khap-huyet-dieu-3`, `vong-nguyet-3`, `dinh-can-5`, `doan-huyen-3`, `van-tien-te-phat-4`, `pha-giap-thu-2`, `tuyet-lac-lien-thu-2`, `pha-quan-nhat-kich-2`, `thiet-bich-tran-2`, `thien-la-vong-1`, `tu-mon-1`, `huu-mon-1`. Tổng cộng 38 trên 40 chiêu.
- **Chưa đạt:** `bat-mon-kim-toa-1`, `tinh-la-1`. Hình gốc của cả hai dùng được, chỉ sửa bước xử lý.
- Chấp nhận các vết nhỏ, sẽ ghi cho chủ dự án: Đoạn Huyền khung 4–5 dải khói trái trên hở một đoạn ngắn; Phá Giáp khung 3 tấm giáp hơi giống lưỡi liềm; Định Căn khung 6 mảnh núi mỏng; Tử Môn khung 6 còn dải mực lớn.
- Kiểm trên ảnh tĩnh phóng to, nền tuyết, nền đêm và có nhân vật. Chưa xem GIF chạy liên tục, chưa thử trong game.

## Việc 1: `bat-mon-kim-toa-2`

Lỗi của bản 1:

- Cổng sau giữa bị nâng 55 px, treo lơ lửng trên đầu nhân vật và tách khỏi vòng. `gen.png` vốn có vòng tám cổng đúng.
- Khung 5 chỉ còn bảy xích, vì xích sau giữa bị xóa.
- Khung 6: tám cổng bị cắt bằng cùng một lưới vạch chéo, nhìn ra vết cắt thẳng. Nét mực vỡ có sẵn trong ô cuối của `gen.png` lại bị bỏ.

Cách sửa: xoay vòng cổng nửa bước để không cổng nào nằm chính giữa phía sau. Claude đã xếp thử, [ảnh](../../../assets/imagegen/hieu-ung/ban-thu/thu-xep-bat-mon.png) cho thấy mặt và thân nhân vật trống hoàn toàn. Script `thu-xep-bat-mon.py` tách từng cổng từ ô thứ ba của `gen.png` và đặt theo danh sách `P`, tỷ lệ 0,485. Đường vàng trong ảnh chỉ đánh dấu hướng xích.

| Cổng, lấy từ `gen.png` | Tâm x, chân y trong khung 256 px |
|---|---|
| Sau trái, sau phải | 86, 137 · 170, 137 |
| Trái, phải (hàng trên) | 45, 158 · 211, 158 |
| Trái, phải (hàng dưới, dùng lại cổng trái và phải) | 45, 197 · 211, 197 |
| Trước trái, trước phải | 87, 221 · 169, 221 |

- Bỏ cổng sau giữa và cổng trước giữa. Giữ bước tách nền và mép tím sáng của bản 1.
- Khung 0: tám vết mực ở đúng tám chân cổng. Khung 1: bốn cổng phía sau và hàng trên mọc lên, bốn cổng còn lại vẫn là vết mực. Khung 2: đủ tám cổng.
- Xích: lấy đoạn xích ngang từ ô thứ năm của `gen.png`, cắt theo độ dài rồi xoay ở cỡ gốc trước khi thu nhỏ, không co kéo. Gốc xích ở chân cổng, điểm gặp ở (128, 172). Khung 3 xích dài nửa đường, khung 4 gặp nhau, khung 5 có ổ khóa với tâm khoảng (128, 178). Xích nằm trước cổng sau và nằm sau cổng trước.
- Khung 6: thay mỗi cổng bằng cụm nét mực vỡ ở ô cuối của `gen.png`, đặt quanh vị trí cổng, cộng các đoạn xích rời của ô thứ bảy. Bỏ hẳn lưới cắt `split`.
- Khung 7: vài mắt xích và vàng lá như ô cuối của `gen.png`, không để chấm mực vụn 1–2 px.

## Việc 2: `tinh-la-2`

Xuất lại từ `tinh-la-1`, chỉ sửa ba chỗ rồi giữ nguyên mọi khung khác:

- Khung 3: xóa mảng xám tím bán trong suốt ngay trên hạt vàng bên phải phía trên, quanh (80–85, 52–56).
- Khung 3: phần cuối vệt mực phía dưới, quanh (68–78, 84–88), nhòe xám. Cho mực đậm hẳn hoặc cắt ngắn vệt thành đầu nhọn.
- Khung 5: hạt trên và hạt dưới ở mép phải vẫn nối nhau. Xóa đoạn mực nối để cả bảy hạt rời nhau.

## Đạt khi

- [ ] Bát Môn khung 2–5: đếm được đúng tám cổng trên một vòng liền, không cổng nào treo riêng. Khung 4–5: đúng tám xích, một ổ khóa ở khung 5.
- [ ] Phủ lên nhân vật cao 80 px: mặt và thân không bị cổng che, ổ khóa chỉ che bàn chân và gấu áo.
- [ ] Bát Môn khung 6: nét mực vỡ tự nhiên, không vết cắt thẳng lặp lại.
- [ ] Tinh La: không còn mảng xám khi phóng 3 lần trên tuyết, khung 5 có bảy hạt rời.
- [ ] Cả hai rõ trên tuyết và nền đêm, lề ít nhất 8%, trắng dưới 15%, tám khung khác nhau.
- [ ] Mỗi thư mục đủ tám WebP, `gen.png`, `prompt.txt`, `chieu.gif`, `tren-nen.png`, `nen-trang.png`, `tuyet-dem-3x.png`, `kiem-tra.txt`.
- [ ] Dựng `but-nam-chieu-2.png`, `but-atlas-2.png` 2048×1024 và `but-w-e-r-2.png`.

Xong thì giao Claude kiểm. Không commit. Hai chiêu này đạt là đủ 40, khi đó Claude mời chủ dự án duyệt chung một lần.

## Giữ nguyên

- Không ghi đè bản thử cũ, hai chiêu R đã duyệt, bộ nhân vật đã phát hành, Tần Mặc, chân dung còn chờ, Muse hay `world-v3/`.
- 26 chiêu đạt từ trước: `luu-thuy-2`, `hoi-ma-thuong-1` và [24 chiêu trong bản 10 giờ 31](46-claude-giao-1031.md#giữ-nguyên) (22 mã liệt kê ở đó, cộng hai chiêu R đã duyệt).
- Các việc chờ khác ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), gồm ánh hồng tím mảnh ở bốn nhân vật.
- Claude giữ hai đề xuất issue game, chờ lệnh đăng: [đặt chân Huyết Nguyệt ở hàng 214/256](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png), và đặt Sơn Băng ở phía trước người đánh vì vách đá che người nếu đặt đúng tâm.
- Bản thử tới 10 giờ 10 đã sao lưu ở repo riêng tư, bản `drafts-2026-12-27-dot-3-chieu` và `drafts-2026-12-27-chieu-2`. Bản vẽ sau đó chưa sao lưu.
