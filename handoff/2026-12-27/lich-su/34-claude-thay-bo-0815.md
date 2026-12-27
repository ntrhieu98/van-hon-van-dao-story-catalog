# Thay bộ 13 nhân vật, sửa bốn chiêu Kiếm, vẽ bốn chiêu Đao · 27/12/2026 lúc 08 giờ 15

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Làm đúng thứ tự ba việc. Hết hạn mức giữa chừng thì giao Claude phần đã xong và ghi rõ phần còn lại. Đường dẫn của việc 2 và 3 tính từ `assets/imagegen/hieu-ung/ban-thu/`.

## Việc 1: đưa hình 13 nhân vật đã duyệt vào bộ đang dùng

Làm theo [hướng dẫn thay bộ](../thay-bo-nhan-vat.md), [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17). Chủ dự án [đã duyệt](../../duyet.md) các hình này. Chỉ chép và nén, không vẽ lại. Claude vừa chạy script ở chế độ so sánh: tìm đủ 384 PNG và 220 WebP nguồn, không có tệp lạ.

## Việc 2: sửa bốn chiêu Kiếm

Theo [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25). Bốn chiêu đã đúng ý và phân biệt được với nhau, còn lỗi dưới đây. Xem [ảnh phóng to các lỗi](../../../assets/imagegen/hieu-ung/ban-thu/kiem-loi-0811.png), phần A tới D. Mỗi chiêu lưu vào thư mục mới, giữ bản cũ.

| Lưu vào | Cách làm | Lỗi và cách sửa |
|---|---|---|
| `tat-phong-hoan-2` | Script | **A.** Khung 0 và 1 bị cắt ngang ở hàng 96, hai bên vành hở một khe thẳng. Nguyên nhân: `lap-lanh-qwe.py` dời từng cột theo số nguyên rồi xóa các hàng `96-lift` tới 96. Dựng lại từ `truoc-lap-lanh/`: độ dời bằng 0 ở hàng 96, tăng dần lên phía trên, nội suy mượt, không xóa hàng nào. Khung 0, 3 và 7 còn sao cũ màu xám nằm cạnh sao mới: xóa sao cũ. |
| `phong-hoi-2` | ImageGen | **B.** Khung 2–5 gần như đứng hình: kiếm dài bằng nhau, hai dải gió đứng yên. Vẽ lại theo [kế hoạch từng khung](#kế-hoạch-khung-của-phong-hồi). |
| `thanh-phong-bat-tuyet-2` | Script | **C.** Trên tuyết, bóng kiếm thành vệt xám, không nhận ra kiếm. Tô thân kiếm xanh băng nhạt, đục hẳn, thêm nét xanh đậm 1 px quanh lưỡi và chắn tay của cả năm kiếm. Khung 2–5 các dải không đi lên: dời cả năm dải theo chiều dọc +6, +3, 0, −3 px, số dương là xuống. Đặt sao sau khi dời. Khung 4–5 xóa quầng xám quanh kiếm trên cùng. |
| `luu-van-thu-6` | Script | **D.** Vệt bóng là gạch trắng xiên như vết xước, khung 4 lòi ra ngoài lưỡi, khung 5 không có. Cắt vệt theo thân nhát dài nhất, độ đậm 50–60% để còn thấy màu băng, chạy đều từ đuôi ở khung 2 tới mũi ở khung 5. Sao và vụn băng giữ nguyên bản 5. |

**Rìa xám, cả ba chiêu Q, W, E:** điểm bán trong suốt có màu gần xám làm hình trông bẩn trên tuyết. Khi tách nền, điểm nào có alpha từ 40 tới 200 và chênh lệch RGB dưới 25 thì đổi sang xanh đậm cùng tông, giữ alpha. Hai chiêu R đã duyệt chỉ có 0–3 điểm như vậy mỗi khung, còn Tật Phong Hoàn 1 có 15–35.

### Kế hoạch khung của Phong Hồi

Dùng lại prompt của `phong-hoi-1`, thay đoạn `Top row … Bottom row …` bằng đoạn này:

```text
Exact cell plan. The blade tip and the ribbons must be in a clearly different place in every cell.
Cell 1: a short ice point at the far left, 20% of the cell wide; two faint wind curls far apart above and below.
Cell 2: the point grows to 35% of the cell; the ribbons are wide open, near the top and bottom of the cell.
Cell 3: the blade flies right, its tip at 60% of the cell width; the ribbons are still wide open behind it.
Cell 4: the tip reaches 78%; the ribbons swing halfway toward the blade.
Cell 5: the tip reaches 88% and the blade tail has left the left third of the cell; the ribbons almost touch behind the tail.
Cell 6: the ribbons snap shut into one closed crescent gate behind the blade, and the first cracks open along the blade. Still exactly two ribbons, no rays bursting forward, no X shape.
Cell 7: the blade is gone; 8 to 10 separate faceted ice chips travel right with two short wind remnants.
Cell 8: 4 or 5 small sharp chips near the right side.
```

## Việc 3: bốn chiêu Đao còn lại

Mỗi chiêu một `ve_hinh`, tối đa ba agent cùng lúc. Theo [quy cách và prompt mẫu](../hieu-ung-chieu.md), đã thêm luật chuyển động và rìa xám. Dán `huyet-nguyet-duong-khong-2/gen.png` làm mẫu chất liệu vàng nóng chảy và tàn lửa, không chép bố cục. Màu hỏa: đỏ cam và vàng nhạt.

| Chiêu | Lưu vào | Cỡ, thời lượng | Điền vào `Effect` | `Direction` |
|---|---|---|---|---|
| Thường · Bán Nguyệt | `ban-nguyet-1` | 128 px, 400 ms | `one single thick crescent saber slash, a bold half-moon of molten gold with a clean sharp outer edge and a dry-brush tail. The crescent is drawn as a sweep: a short upper arc in cell 2, half the arc in cell 3, the full half-moon in cells 4 and 5, its tail already breaking off in cell 6. Few, large shapes. Exactly one crescent, no spiral, no moon disc, no flames` | `sweeping from top to bottom, bulging to the right` |
| Q · Cuồng Lang Đột | `cuong-lang-dot-1` | 192 px, 600 ms | `the head and shoulders of one snarling wolf made of molten gold and fire, seen in side profile facing right, open jaws with clear fangs, pointed ears laid back, mane streaming behind as brush strokes of flame. The wolf lunges: small and low at the left in cell 2, leaping through the centre in cells 3 and 4, jaws snapping shut at the right in cells 5 and 6. Exactly one wolf head, no legs, no real animal fur` | `left to right` |
| W · Sa Bạo Trảm | `sa-bao-tram-1` | 192 px, 600 ms | `one low wide whirlwind of red desert sand seen as a tilted ellipse, with exactly four curved golden saber blades caught in its rim and circling clockwise, each blade a quarter turn apart and advancing about 30 degrees per cell. Empty inside. No tall tornado funnel, no hilts, no hands` | `outward along the ellipse, clockwise spin` |
| E · Huyết Nham Luyện Thể | `huyet-nham-luyen-the-1` | 192 px, 600 ms | `a protective shell of dark volcanic rock plates with glowing red-orange cracks, closing around an empty upright space where a standing person will be. Six to eight separate curved plates rise from the ground in cells 1 to 3 and lock into an open egg-shaped shell at left, right and below in cells 4 and 5; the cracks pulse from the bottom to the top. The front middle stays open and empty. No body, no armour, no column of light` | `inward and upward around the empty centre` |

- W và E rỗng ở giữa: đặt nhân vật cao 80 px vào vẫn thấy rõ mặt và thân. E là chiêu hồi phục khi còn dưới nửa sinh lực, nên trông như được đá che chở, không như bị thiêu.
- Bán Nguyệt đánh liên tục: thân hình cao không quá 60% khung.
- Mỗi bước vẽ xong thì thu về cỡ thật, xem trên cát, tuyết và đêm trước khi thêm sao. Sao rộng 7–11 px ở 128 và 9–11 px ở 192. Tan bằng vảy vàng cháy dở rơi xuống.

## Đạt khi

- [ ] Việc 1: đủ mục "Đạt khi" của [hướng dẫn thay bộ](../thay-bo-nhan-vat.md#đạt-khi).
- [ ] Kiếm: hết lỗi A tới D. Vành Tật Phong Hoàn liền ở cả tám khung khi phóng 6 lần trên nền tuyết.
- [ ] Mỗi khung Q, W, E của Kiếm và Đao có dưới 5 điểm xám bán trong suốt.
- [ ] Phong Hồi và Cuồng Lang Đột: đầu mũi hoặc mõm tiến sang phải ở từng khung 1–4, nhìn ra được khi lật từng khung.
- [ ] Đao: một lưỡi liềm, một đầu sói, bốn lưỡi đao ở khung 2–5, vỏ đá hở ở giữa. Che tên vẫn đoán được chiêu.
- [ ] Đủ bốn pha, khung 6–7 là mảnh vỡ sắc nét, vùng trắng dưới 15%, không cắt mép, tâm không nhảy.
- [ ] Mỗi thư mục mới có tám WebP, `gen.png`, `prompt.txt`, `chieu.gif`, `tren-nen.png`, `nen-trang.png` và `kiem-tra.txt`.
- [ ] Dựng `kiem-nam-chieu-2.png` và `dao-nam-chieu.png`, năm hàng tám cột ở cỡ thật. Xếp lại atlas 2048×1024 cho từng vũ khí. Đao thêm một ảnh W và E phủ lên nhân vật.

Xong thì giao Claude kiểm, kèm prompt đã dùng. Không commit.

## Claude đã kiểm

- Đã xem 32 khung của bốn bản thử ở cỡ phóng 3× và 4×, trên nền tối và nền tuyết, cùng bảng năm chiêu ở cỡ thật. Vùng trắng cao nhất 5%, không khung nào chạm mép.
- Lưu Vân Thứ 5: không mất điểm ảnh nào của bản 4, sao thấy rõ ở cỡ 128 px trên cả ba nền. Yêu cầu "thêm lấp lánh" đã đạt, chỉ còn vệt bóng.
- Thanh Phong Bất Tuyệt đúng năm dải, năm kiếm ở khung 2–5. Mặt và thân nhân vật rõ trong W và E.
- Chưa xem GIF chạy liên tục, chưa thử trong game hay trên điện thoại.

## Giữ từ các bản trước

- Các việc chờ khác ở [bảng trạng thái](../../README.md#việc-và-trạng-thái). Bộ Kiếm và Đao đạt thì tới Trượng, từng vũ khí một. Chủ dự án duyệt chung khi vẽ xong.
- Ngoài đúng các tệp mà việc 1 liệt kê, không ghi đè sheet chính, `frames/`, `review/`, chân dung, WebP đang dùng, Muse, `world-v3/`, Tần Mặc, bản thử cũ hay hai mẫu chiêu đã duyệt. Không commit hình.
- Claude giữ đề xuất issue game [đặt chân Huyết Nguyệt ở hàng 214/256](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png), chờ lệnh đăng.
- Các bản vẽ từ 02 giờ 36 chưa sao lưu.
