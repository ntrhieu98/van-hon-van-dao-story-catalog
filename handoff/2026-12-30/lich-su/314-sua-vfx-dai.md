# Vá sáu chiêu mở rộng, bước cuối trước khi mời duyệt · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

[#103](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/103) · [Bản Codex giao](313-kiem-vfx-dai.md) · [Bản 312](312-kiem-quang-truong.md) · [Bảng việc còn lại](../../README.md#việc-và-trạng-thái)

Claude đã kiểm sáu chiêu, nền quảng trường, 11 mốc và hai hồn thú. Nền và hồn thú **đạt**. Sáu chiêu đẹp và rõ hơn bản cũ, **còn năm lỗi nhỏ, sửa bằng script**, không gọi ImageGen. Xong thì Claude mời chủ dự án duyệt một lần.

## Việc cần làm

Lưu ở `assets/imagegen/hieu-ung/ban-thu/30-vfx-dai-2/`. Claude đã chạy [script](../sua-vfx.py) trên một bản sao và xem lại trong Chrome ở cả hai cỡ người.

```sh
B=assets/imagegen/hieu-ung/ban-thu
rsync -a --exclude '*.zip' --exclude '*.mp4' --exclude '*.gif' --exclude '*.jpg' $B/30-vfx-dai/ $B/30-vfx-dai-2/
python3 handoff/2026-12-30/sua-vfx.py $B/30-vfx-dai-2
```

| Lỗi trong `30-vfx-dai` | Script sửa thế nào |
|---|---|
| Sa Bạo Trảm, 32–72%, hai hướng: vòng lửa vỡ thành từng khúc vuông như gạch | Gốc mỗi lưỡi lửa vuốt nhọn thay vì cắt phẳng |
| Sa Bạo Trảm, quay trái, 46–65%, cỡ 24%: vòng lửa đứt ngang ở mép trái, có lúc bị thắt lại | Bề dày vòng đổi đều theo góc, nửa sau không còn bị xoắn |
| Vọng Nguyệt, 8–24%: quầng hồng nhuộm cả ngực áo | Giảm quầng còn 16%, giữ cánh sen |
| Phong Hồi, 47–72%: rồng nhìn tới trước nhưng trôi lùi | Rồng dừng rồi tan tại chỗ, chỉ kiếm quay về |
| Xuyên Vân, 24%: hiện mũi tên mờ thứ hai phía trước mũi tên chính | Lớp khung cũ chỉ hiện từ lúc chạm |

Script cũng giữ đầu phượng và rồng trong màn hình khi quay trái ở cỡ 24%; trước đó đầu phượng ra khỏi mép từ 40%.

Nộp thêm: `so-sanh.jpg` (trái `30-vfx-dai`, phải bản mới), `nhip.jpg`, `trai.jpg` cho cả sáu chiêu, `doc.jpg`, `ngang.jpg`, `luc-thuc.mp4`, `cham.mp4`, `luc-thuc.gif`, ZIP mới và README ghi bản `-2`.

**Đạt khi:**

- [ ] Script báo `OK`, trang không báo lỗi.
- [ ] Vòng Sa Bạo Trảm liền ở mọi khung, hai hướng, hai cỡ người.
- [ ] Vọng Nguyệt lúc tụ vẫn thấy áo trắng và đai xanh.
- [ ] Trên màn hình dọc và ngang, sáu chiêu không che kín mặt người.
- [ ] MP4, GIF giải mã hết; ZIP mở được.

## Kết quả kiểm

| Phần | Studio review | Kết quả |
|---|---|---|
| Bán Nguyệt, Bách Mạch | 3, 7, 10, 11 | **Đạt.** Đủ nhịp tụ, phóng, chạm, tan; phượng và sen nằm sau người, mặt không bị che |
| Sa Bạo Trảm, Vọng Nguyệt, Phong Hồi | 3, 10, 11 | **Chưa đạt**, xem bảng trên. Đạt trên bản sao đã vá |
| Xuyên Vân | 3, 4 | Phần tên **đạt** sau khi vá. Dáng giương cung vẫn thiếu, chờ B7 theo [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) |
| 11 mốc, hai cỡ người, [#103](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/103) | 7, 8, 12 | **Đạt.** Mốc nào cũng thấy rõ mặt và vũ khí, không đè kín NPC |
| Nền quảng trường, [#105](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/105) | 8, 12 | **Đạt.** Đứng ở bốn mép không thấy vết nối hay đổi màu; ngoài mảng mềm nét dần, đúng như dự kiến khi mới vẽ một mảng |
| Hạc và hồ ly, [#104](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/104) | 7, 12 | **Đạt.** Phóng 200% trên nền tối và sáng: kẽ sạch, lông, tua, chân còn nguyên. Mười hình khác giống hệt bản trước |
| Tốc độ | | Khoảng 60 khung hình/giây khi tung từng chiêu ở 1366×768, đo trên bản chưa vá, Chrome chạy ẩn trên máy của chủ dự án |

**Chưa kiểm:** game thật, FPS trên điện thoại, nhiều người cùng tung chiêu, cảnh báo boss, ban đêm, thay áo, vùng sát thương. Claude chưa kiểm sáu chiêu đã vá trên màn hình dọc. Đề nghị của Codex về chế độ giảm hiệu ứng đồng đội: ghi lại, bàn khi tích hợp vào game.

## Không được ghi đè

`30-vfx-dai/`, `30-hud-rong-2/`, `30-hud-rong/`, `30-hud-3/`, `chibi-30-3/` và [danh sách bản 309](309-sua-chieu-va-hac.md#không-được-ghi-đè). Không sửa story, catalog hay bộ đang dùng. Không commit hay `ship` hình, không tự duyệt. Chưa vẽ tám mảng nền còn lại.

## Xong thì

Giao lại Claude kèm kết quả từng tiêu chí. Đạt thì Claude mời chủ dự án chọn một lần, theo [danh sách bản 311](311-sua-du-canh-rong.md#xong-thì), thêm một câu: giữ hay bỏ phượng và rồng, vì hai hình này là đề xuất mỹ thuật, chưa có trong truyện.
