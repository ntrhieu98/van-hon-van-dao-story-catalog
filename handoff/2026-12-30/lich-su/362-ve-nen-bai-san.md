# Vẽ nền bãi săn Sương Khẩu, 31 mảnh · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao trước](361-kiem-tuyet-ky-15.md).

| Phần | Kết quả |
|---|---|
| Quạt 15 | Sóng vỡ **đạt**. Bảy dây dưới trăng nhìn như vạch kẻ thước: **chưa đạt** |
| Cung 15 | **Chưa đạt**: thân cung hết bằng một cục bầu dục, giữa thân có khe hở |
| Thương 15 | **Chưa đạt**: nét mực vẫn là 3–4 vạch cách đều như rèm sáo |
| Cả ba, bản 16 | **Đạt.** Claude đã sửa script và xuất vào [`30-tuyet-ky-16/`](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-16/). Đây là bản chính, Codex không phải làm gì |
| Nền bãi săn 1 | Màu và sông đạt. Đường phía nam và cách nối ô **chưa đạt**, làm lại theo mục dưới |

## Việc cần làm: nền 31 mảnh, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

Phiên chính tự làm, vì ô sau cắt từ ô trước. Lưu ở `assets/imagegen/hieu-ung/ban-thu/30-map-san-2/`. Chỉ vẽ mặt đất: chưa đặt cây, cầu, địa điểm, cổng hay quái.

**Vì sao ô 2-1 có vết nối:** ImageGen đã vẽ lại dải chồng 128 px gần như y hệt mảnh gốc, chỉ lệch 1–2 px và lệch màu. Nhưng `noi.py` bỏ dải đó và ghép ngay tại mép thẳng, do Claude đòi chín mảnh giữ nguyên từng byte. Nay bỏ luật đó cho **bản chép**. Script mới căn lại, khớp màu, rồi cắt theo đường ít lệch nhất trong dải chồng. [Ô 2-1 cũ nối lại bằng cách này](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/mau-noi.png) không còn thấy vết, dù không vẽ lại.

Script là [`nen-map.py`](../nen-map.py), chạy từ gốc repo:

| Bước | Lệnh hoặc việc | Ra tệp |
|---:|---|---|
| 1 | Đã chạy sẵn: `python3 handoff/2026-12-30/nen-map.py khoi` | [`khoi.png`](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/khoi.png), `lang.png`, `mau.png` |
| 2 | ImageGen vẽ tranh tổng từ `khoi.png` và `lang.png`, [prompt 1](#prompt-1-tranh-tổng) | `tong.png` |
| 3 | `python3 handoff/2026-12-30/nen-map.py tong` khớp màu với chín mảnh | `tong-mau.png`, `toan.jpg` |
| 4 | `python3 handoff/2026-12-30/nen-map.py cat 2 1` | `o2-1.png`, 1280×1280 |
| 5 | ImageGen vẽ nét từ `o2-1.png` và `mau.png`, [prompt 2](#prompt-2-vẽ-nét-một-ô) | `net2-1.png` |
| 6 | `python3 handoff/2026-12-30/nen-map.py noi 2 1`, rồi mở ảnh trong `mep/` | `nen/`, `mep/`, `toan.jpg`, `thu-tu.txt` |

Lặp bước 4–6 theo thứ tự này, mỗi ô luôn giáp phần đã vẽ:

`2-1 2-0 2-2 1-1 1-0 1-2 0-1 0-0 0-2` · `6-1 6-0 6-2 7-1 7-0 7-2` · `3-3 4-3 5-3 2-3 1-3 0-3 6-3 7-3` · `3-4 4-4 5-4 2-4 1-4 0-4 6-4 7-4`

- `khoi.png` mới bỏ kiểu đường lưới phố: ít nhánh hơn, đường uốn cong, rộng hẹp khác nhau. Từ chín mảnh chỉ có **một** đường đi ra, về phía nam. Cạnh trái và phải chỉ có sông nối tiếp.
- Bước 3 xong, xem `toan.jpg` trước khi vẽ nét. Đường còn góc cạnh, hoặc sông lệch ở x 450 và x 900, thì vẽ lại tranh tổng.
- Làm 2-1, 2-0 và 3-3 trước. Ba ô này đạt rồi mới làm tiếp.
- Ô nào còn vết: vẽ lại `net` của ô đó rồi chạy lại `noi`. Script tự ghép lại từ đầu. Không sửa vết bằng cách làm nhòe hay phản chiếu.
- `noi` in ra `shift median`. Lệch quá 8 px là ImageGen đã dời hình trong dải chồng, nên vẽ lại ô đó.
- Lượt bị ngắt thì làm tiếp từ `thu-tu.txt`.

### Prompt 1, tranh tổng

```text
Image 1 = the exact layout: keep every trail, river bend and open area in the same place. The painted square inside it is finished art: match its scale, color and brushwork. Image 2 = the approved painting style, palette and level of detail to match.
Paint image 1 as the GROUND of a snowy xianxia wilderness seen from the same high three-quarter angle as image 2. Clean pale snow with small drifts and scattered pebbles. Worn grey-brown dirt trails that wander like footpaths, wider and narrower in places, with clear irregular edges where snow ends and earth begins. The river is flat blue-green ice with white cracks, sunk below two continuous banks of dark slate rocks capped with snow, so it can never be mistaken for ground. It leaves the painted square at exactly the same height and width on both sides. Darker needle-strewn earth patches where the forest will stand.
Three zones: north of the river cold and blue, the middle pine green with patchy snow, the southern third warm sunlit ivory.
Crisp edges, varied brush direction. No straight or parallel trails, no street grid, no wind lines, no fog, no blur, no soft color blending between surfaces.
Ground only: no trees, bridge, buildings, animals, people or text. Fill the whole 8:5 landscape frame.
```

### Prompt 2, vẽ nét một ô

Thay `[EDGES]` bằng các cạnh đang nét trong ảnh ô, ví dụ `right and bottom`.

```text
Image 1 = one window of a larger map. The sharp strips along its [EDGES] are finished painting: reproduce them unchanged, same position, same shapes, same color. The soft part is a rough sketch: repaint it at the same sharpness, scale and color as the finished strips, keeping its trails, river and snow areas in place. Image 2 = target sharpness and brush detail.
Where the sketch meets a finished strip, bend the sketch so every rock, trail edge, river bank, ice crack and snow edge continues across it. No visible line between them.
Individual pebbles, cracked frozen earth, crisp snow edges, separate rocks. No bridge, trees or buildings, no streaks, no blur. Keep the framing exactly, up to the image border.
```

### Xong khi

- [ ] Đủ 40 tệp trong `nen/`, mỗi tệp 1024×1024. `30-map-mau-7/nen/` không đổi tệp nào.
- [ ] Mở mọi ảnh trong `mep/` ở 100%: không đường thẳng, không vệt nhòe, đá không bị cắt đôi, vết nứt băng không đứt, màu không nhảy.
- [ ] `toan.jpg` thấy rõ sông, đường và ba vòng: vòng 1 sáng ấm, vòng 2 xanh thông sẫm, vòng 3 lam lạnh. Không lặp họa tiết, không thấy lưới phố.
- [ ] Đường tới được hai đầu Cầu gỗ hẹp (2300, 1500), và nối tới Cầu đá qua chín mảnh.
- [ ] Mỗi bãi quái trong `bo-cuc.json` còn khoảng trống ít nhất 700×500.
- [ ] Đặt cạnh `30-bai-san-2/scene/3.webp` nhìn cùng một thế giới.
- [ ] Ba ảnh 1280×720, mỗi vòng một ảnh, người cao 24% màn hình.
- [ ] Ghi hai prompt đã dùng vào `prompt.txt`.

Chưa hết 31 ô thì giao phần đã xong và ghi rõ còn ô nào. Còn sức thì làm tiếp D, A2 với nhịp thở mới, L, M, E theo [nhóm 3 của bản 354](354-sua-quyen-ve-cung-quat.md#thứ-tự).

## Bản 16 của ba tuyệt kỹ, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Chỉ sửa script, không vẽ hình mới. Mỗi thư mục có `sua.jpg`, bản 15 trên và bản 16 dưới.

| Chiêu | Đổi gì | Khung khác bản 15 |
|---|---|---|
| Quạt | Dây dưới trăng mảnh, thuôn về phía mặt nước, rung nhẹ khi vừa buông | 22–36 hai màn |
| Cung | Hai nửa cung chồng nhau 14 px nên hết khe giữa thân. Mép tan mềm và sáng như than. Thân thu thành vệt lửa nhọn rồi tắt | Ngang 12–26, 32–57, dọc 12–55: khe hở và mép tan |
| Thương | Nét mực thon dần về giữa và khô từ đuôi, còn một nét cọ liền | 29–34 hai màn |

**Chấp nhận:** khung cuối của Cung ngang (2.410 ms) chỉ còn một sợi sáng mảnh trong 40 ms.

## Claude đã kiểm gì

- Bản 15: subagent soi đủ các khung đổi, phiên chính xem lại từng lỗi được báo.
- Bản 16: phiên chính phóng to các đoạn sửa ở cả hai màn, cộng đoạn dương cung màn ngang. Sáu GIF đủ 2.600 ms, khớp `khung.csv`.
- `nen-map.py`: tự kiểm bằng `thu` đạt. Chạy thử `tong`, `cat`, `noi` trên tranh tổng cũ và ô 2-1 cũ. Ô sát mép map giáp hai cạnh cũng nối đúng, thử bằng mảnh 4-0 đã duyệt bị dời và đổi màu.
- **Chưa kiểm:** GIF chạy liên tục ở tốc độ thật và chậm ¼, hướng trái khi chuyển động, chạy trong game, câu 9 thay đồ, clip `di.mp4` của làng.

## Chờ chủ dự án chọn

[Bút tím hay mực](358-sua-tuyet-ky-14.md#chờ-chủ-dự-án-chọn). Claude đề xuất **bản mực**. Chưa chọn thì chưa dựng chuyển động Bút.

## Không được ghi đè

`30-tuyet-ky-13/` tới `30-tuyet-ky-16/`, `30-map-mau-7/`, `30-map-san-1/`, `30-muc-3/` và [danh sách bản 356](356-sua-cung-quat-13.md#không-được-ghi-đè). Giữ Cầu đá, hai lối ra và tọa độ đã chốt trong [bản 356](356-sua-cung-quat-13.md#chủ-dự-án-đã-quyết). Chưa có lệnh "merge V4": không thay bộ đang dùng, không ship hình, không ghi duyệt. Các việc chờ khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
