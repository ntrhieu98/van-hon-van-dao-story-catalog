# Vá VFX III và vẽ lại khung lắp tên · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

[#103](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/103) · [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) · [Bản VFX III](316-vfx-tang.md) · [Bản cung và VFX II](315-vfx-cung.md) · [Bảng việc còn lại](../../README.md#việc-và-trạng-thái)

Claude đã kiểm VFX II và III trong Chrome, sáu chiêu, hai hướng, hai cỡ người, màn hình rộng, dọc và ngang. VFX III phủ rộng và có chiều sâu hơn II, **làm tiếp từ bản III**. Còn hai việc; chỉ việc 1 cần ImageGen.

Lưu cả hai ở `assets/imagegen/hieu-ung/ban-thu/30-vfx-tang-2/`:

```sh
B=assets/imagegen/hieu-ung/ban-thu
rsync -a --exclude .claude --exclude '*.zip' --exclude '*.mp4' --exclude '*.gif' --exclude '*.jpg' $B/30-vfx-tang/ $B/30-vfx-tang-2/
python3 handoff/2026-12-30/sua-vfx-2.py $B/30-vfx-tang-2
```

## Việc 1: vẽ lại khung lắp tên, #62

Khung kéo căng (`ban-1`) và khung buông (`ban-2`) **đạt, giữ nguyên**. Khung lắp tên (`ban-0`, 0–160 ms, cả hai hướng) **chưa đạt** câu 4, thấy rõ trong [sheet](../../../assets/imagegen/hieu-ung/ban-thu/30-vfx-tang/ban/goc.png), hình bên trái:

- Dây gập ở giữa thân tên, còn tay phải nằm lùi phía sau và không chạm dây. Không có gì kéo mà dây vẫn cong.
- Tên ngắn, mũi chưa tới cung.
- Dưới bàn tay phải có thêm một que nâu thừa.

Vẽ một hình, lấy riêng hình đó thay `ban-0`. Ảnh đính kèm: (1) hình giữa của sheet, cắt riêng, làm mẫu người, cung và cỡ; (2) `hero/dung-0.webp` làm mẫu mặt và áo.

```text
Edit image 1. Keep the same young man, face, hair, robe, boots, crouched stance, foot positions, head size, golden dragon bow, extended left arm and left hand gripping the bow center exactly as they are, same scale and same position in the frame. Image 2 is the identity and costume reference only.
Change only the right arm, the bowstring and the arrow, to show the moment BEFORE full draw. The right hand is in front of the middle of the chest, thumb and fingers closed on the bowstring together with the tail of the arrow. The bowstring is two straight thin golden lines: from the upper bow tip to the right fingertips, and from the right fingertips to the lower bow tip. The only bend in the string is exactly at the right fingertips. One single long straight arrow, same length as in image 1, starts at the right fingertips, lies horizontal, crosses the bow just above the left fist, and its golden head points RIGHT, beyond the bow. The right elbow is bent and points back LEFT at chest height.
Exactly one arrow, one bow, one string, two hands. No second stick, no quiver, no aura, no particles, no shadow, no ground, no text. Transparent background, nothing cropped at the edges.
```

Cắt bằng `ban/cat.py`, giữ đúng gốc và tỉ lệ của `ban-1`. Ba hình hiện có khoảng 50.000 điểm mờ dưới 16% quanh người, còn `dung-0` chỉ có khoảng 4.000: khi xuất lại cả ba, đưa alpha dưới 16 về 0. Cập nhật dòng 0 của `khop.csv`.

**Đạt khi:**

- [ ] Phóng to 3 lần: chỗ gập của dây nằm đúng ở ngón tay phải, một mũi tên, mũi vượt qua cung, không có que thừa.
- [ ] Chồng `ban-0` lên `ban-1`: hai chân, đầu, cung và tay trái lệch không quá 3 px trên khung 1120 × 720.
- [ ] Chạy 0 → 160 → 520 ms ở ¼×, hai hướng: chỉ tay phải, dây và tên chuyển động, người không giật.

## Việc 2: vá hiệu ứng bằng script, #103

[Script](../sua-vfx-2.py) ở trên đã chạy thử trên một bản sao. Claude đã xem lại sáu chiêu ở cỡ 24%, màn hình dọc và ngang; cỡ 18,6% mới xem mốc 50%, hướng phải.

| Lỗi trong `30-vfx-tang` | Câu | Script sửa thế nào |
|---|---|---|
| Bán Nguyệt, Xuyên Vân, Phong Hồi, 14–54%: tám tia thẳng tỏa sau lưng, đè lên khung máu và bản đồ nhỏ, chỉ ngược hướng đánh | 10 | Ngắn còn 46%, chỉ hiện lúc tụ, tan trước khi chạm |
| Ba chiêu trên: đĩa màu đặc quanh chân, đỏ như vùng cảnh báo của boss, dù chiêu đánh thẳng | 10 | Còn ánh hắt nhẹ. Ba chiêu quanh người vẫn giữ đĩa, giảm bớt |
| Phong Hồi, 54–80%: dải sáng rối thành nút ở xa, tan trước khi về tới kiếm | 3 | Một tia sáng bay vòng về đúng mũi kiếm |
| Phong Hồi, 22–24%: hình cái nơ cạnh tay | 11 | Dải lụa mở dần theo độ dài |
| Xuyên Vân, 80–97%: vệt vàng dưới chân còn sáng rồi tắt phụt | 11 | Tan hết trước 96% |
| Bán Nguyệt, quay phải, cỡ 24%: đầu phượng chui sau bản đồ nhỏ và ô chọn vùng | 10 | Hạ phượng xuống dưới hai khung đó |
| Sa Bạo Trảm, 30–70%: hàng que dựng trong vòng, trông như hàng rào | 8 | Bỏ; ở Bách Mạch và Vọng Nguyệt giảm nửa độ đậm |
| Màn hình dọc: Vọng Nguyệt có nét rối như cành khô, đầu tên Xuyên Vân bị cuộn dây che, Bán Nguyệt có hai dải phẳng đè phượng | 8, 11 | Ẩn vòng mảnh khi màn hình hẹp, thu dải theo bề rộng |
| Cung lúc nghỉ dài 0,78 thân người, lúc bắn 0,90 | 4 | Cung nghỉ lên 0,90 |

Nộp thêm: `so-sanh.jpg` (trái `30-vfx-tang`, phải bản mới), `nhip.jpg`, `trai.jpg`, `doc.jpg`, `ngang.jpg`, `ban/dong-tac.jpg`, `ban/keo-day.gif`, `luc-thuc.mp4`, `cham.mp4`, `luc-thuc.gif`, `do-phu.csv` đo lại, ZIP mới, README ghi tên bản `-2`.

**Đạt khi:**

- [ ] Script báo `OK`, trang không báo lỗi.
- [ ] Đủ các dòng trong bảng trên, hai hướng, hai cỡ người, màn hình dọc và ngang.
- [ ] Lúc đỉnh vẫn phủ rộng hơn VFX II ở cả sáu chiêu; mặt người và người đứng gần không bị che.
- [ ] MP4, GIF giải mã hết; ZIP mở được.

## Đã đạt, không cần sửa

- Nhịp tụ, phóng, chạm, tan và lớp trước sau của cả sáu chiêu.
- Vòng Sa Bạo Trảm liền ở mọi khung đã xem. Vọng Nguyệt lúc tụ vẫn thấy áo trắng và đai xanh.
- Kéo dây sát má và mở tay đúng lúc tên rời dây, hai hướng. Chân đứng cùng mốc với dáng nghỉ.

**Ghi lại, chưa sửa lần này:** cánh cung không cong thêm khi kéo căng; cung lúc nghỉ ngả cam, lúc bắn ngả vàng nhạt. Sửa khi vẽ bộ bắn cung chính thức cho người mới.

**Chưa kiểm:** game thật, FPS của VFX III, điện thoại thật, nhiều người cùng tung chiêu, cảnh báo boss, ban đêm, thay áo, vùng sát thương.

## Không được ghi đè

`30-vfx-tang/`, `30-vfx-cung/`, `30-vfx-dai/` và [danh sách bản 314](314-sua-vfx-dai.md#không-được-ghi-đè). Không sửa story, catalog hay bộ đang dùng. Không commit hay `ship` hình, không tự duyệt.

## Xong thì

Giao lại Claude kèm kết quả từng tiêu chí và prompt đã dùng. Đạt thì Claude mời chủ dự án chọn một lần theo [bản 314](314-sua-vfx-dai.md#xong-thì).
