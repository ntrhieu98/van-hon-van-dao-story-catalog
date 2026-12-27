# Thêm lấp lánh cho Lưu Vân Thứ, vẽ ba chiêu Kiếm còn lại · 27/12/2026 lúc 07 giờ 53

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án trả lời về ba mẫu chiêu của [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25): **"Duyệt, trừ Lưu Vân Thứ: thêm lấp lánh"**. Thập Tam Kiếm Ảnh bản 3 và Huyết Nguyệt Đương Không bản 2 [đã duyệt](../../duyet.md), là chuẩn phong cách cho 37 chiêu còn lại. Lượt này làm trọn bộ Kiếm. Đường dẫn tính từ `assets/imagegen/hieu-ung/ban-thu/`.

## Việc 1: Lưu Vân Thứ, làm trước

Lấy `luu-van-thu-4/`, lưu vào `luu-van-thu-5/`. Không gọi ImageGen, chỉ dùng script.

Lỗi: ở cỡ thật 128 px, đốm sáng của `gen.png` chỉ còn 1–2 điểm ảnh mờ ở khung 4, 5 và 7. Khung 0–3 và 6 gần như không có đốm. Dáng nhát đâm, màu, mây và nhịp ba nhát đã đạt, giữ nguyên.

- **Đốm sáng:** vẽ thẳng ở cỡ 128 px, không thu nhỏ từ hình lớn. Mỗi đốm là sao bốn cánh sắc nét, lõi trắng, cánh xanh băng nhạt, rộng 7–11 px. Khung 0 và 1 có một đốm, khung 2–5 có hai hoặc ba, khung 6 có ba, khung 7 có hai.
- **Vị trí:** nằm trên mặt băng, mũi nhát đâm hoặc mảnh vỡ. Không đốm nào đứng yên một chỗ qua hai khung liền nhau.
- **Vệt bóng:** một vệt sáng hẹp 3–4 px chạy từ đuôi tới mũi của nhát dài nhất, khung 2 tới khung 5.
- **Vụn băng:** thêm bốn đến sáu hạt 2–3 px bay sau và quanh nhát đâm ở khung 3–6, có hạt sáng, hạt tối.
- Không quầng mờ, không làm cả hình sáng lên. Chiều cao phần thân băng không tăng, để không che quái.

## Việc 2: ba chiêu Kiếm còn lại

Theo [yêu cầu vẽ](../hieu-ung-chieu.md): phong cách, chất liệu băng tinh, khổ hình và prompt mẫu. Mỗi khung 192 px, GIF 0,6 giây. Ba chiêu độc lập nên giao mỗi chiêu một `ve_hinh`. Dán `thap-tam-kiem-anh-3/gen.png` làm mẫu chất liệu, không chép bố cục.

| Chiêu | Lưu vào | Điền vào `Effect` và `Direction` của prompt mẫu |
|---|---|---|
| Q · Phong Hồi | `phong-hoi-1` | `one long slender blade of sword light, a single faceted ice sword without a hilt, piercing straight through the centre and out the far side; behind it two curved ribbons of pale wind close together like a gate shutting. Clearly one large blade, never three thrusts in a row`. Hướng: `left to right` |
| W · Tật Phong Hoàn | `tat-phong-hoan-1` | `one flat tilted ring of sword energy, seen as a wide ellipse, its rim made of overlapping curved ice blades, spinning around an empty centre and widening from cell 3 to cell 6. Empty inside. No upright swords, no hilts, no flower`. Hướng: `outward along the ellipse, clockwise spin` |
| E · Thanh Phong Bất Tuyệt | `thanh-phong-bat-tuyet-1` | `exactly five thin ribbons of wind, each carrying one small translucent ice sword silhouette, circling an empty upright space where a standing person will be. The ribbons rise and cross at different heights, open in the middle. No column of light`. Hướng: `spiralling upward around the empty centre` |

- Sau khi thu về 192 px, đốm sáng nào nhỏ hơn 9 px hoặc bị mờ thì vẽ lại bằng script như Việc 1.
- W và E phải rỗng ở giữa, nhân vật cao khoảng 80 px đứng trong vẫn thấy rõ mặt và thân.

## Đạt khi

- [ ] Xem GIF Lưu Vân Thứ ở đúng cỡ 128 px, không phóng to, thấy đốm sáng nhấp nháy ở cả tám khung, trên cát, tuyết và đêm.
- [ ] Lưu Vân Thứ: ngoài đốm sáng, vệt bóng và vụn băng, hình giống từng điểm ảnh với bản 4.
- [ ] Đặt năm chiêu Kiếm cạnh nhau: cùng chất băng, nhưng che tên vẫn phân biệt được từng chiêu.
- [ ] Đủ bốn pha, khung 6–7 là mảnh vỡ sắc nét chứ không phải ảnh cũ nhạt đi. Vùng trắng dưới 15% ở mọi khung, không cắt mép, tâm không nhảy.
- [ ] Đúng năm dải gió ở Thanh Phong Bất Tuyệt.
- [ ] Mỗi thư mục có tám WebP, `gen.png`, `prompt.txt`, `chieu.gif`, `tren-nen.png`, `nen-trang.png` và `kiem-tra.txt`. Lưu Vân Thứ chép `gen.png` cũ.
- [ ] Thử xếp năm chiêu vào một atlas 2048×1024, ghi có vừa không. Dựng thêm `kiem-nam-chieu.png`: năm hàng, tám cột, cỡ thật, nền tối.

Xong thì giao Claude kiểm, kèm prompt đã dùng. Hết hạn mức giữa chừng thì ghi rõ phần đã xong. Bộ Kiếm đạt thì lượt sau tới Đao, từng vũ khí một.

## Vẫn chờ chủ dự án, không được làm

Bước chân 13 người, chi tiết đợt 3 và dây câu **chưa coi là đã duyệt**: câu trả lời trên được đưa ra khi hỏi về ba chiêu. Claude đang hỏi lại. Chi tiết và danh sách bản thử ở [bản mời duyệt lúc 04 giờ 32](31-claude-moi-duyet-0432.md). Các việc chờ khác ở [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Giữ từ các bản trước

- Không ghi đè sheet chính, `frames/`, `review/`, `chan-dung/`, WebP đang dùng, Muse, `world-v3/`, Tần Mặc và mọi bản thử cũ, kể cả hai chiêu đã duyệt. Không commit hình.
- Yêu cầu [đặt chân ở hàng 214 của khung 256 px](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png) cho Huyết Nguyệt: Claude đưa vào đề xuất issue game, chờ lệnh đăng.
- Các bản vẽ từ 02 giờ 36 chưa sao lưu. Chưa chiêu nào chạy trong game hay trên điện thoại.

## Claude đã kiểm lượt này

Mở 24 khung của ba mẫu ở cỡ phóng 2× và 1×, cùng ảnh trên ba nền. Thập Tam và Huyết Nguyệt còn đốm sáng rõ sau khi thu nhỏ, Lưu Vân Thứ thì không. Chưa xem GIF chạy.
