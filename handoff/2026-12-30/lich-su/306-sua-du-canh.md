# Sửa B7, bảy vũ khí, rồi bản thử Du cảnh · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

[#101](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/101) · [#102](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/102) · [#103](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/103) · [#104](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/104) · [#105](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/105) · [#106](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/106) · [Bản Codex giao](305-du-canh.md) · [Bảng việc còn lại](../../README.md#việc-và-trạng-thái)

Claude đã kiểm bản thử Du cảnh, 42 hình chibi, bốn vùng, 56 icon và chân dung Tần Mặc. Kết quả: **chưa đạt**, chưa mời chủ dự án duyệt. Làm năm việc dưới đây theo thứ tự rồi giao lại Claude một lần. Việc 1 và 2 giao từ 29/12 nhưng chưa có thư mục kết quả; việc 5 dùng lại khung B7 lần 4 nên phải làm việc 1 trước. Việc nào vướng thì ghi lý do và vẫn giao các việc còn lại.

| # | Việc | Cách làm | Lưu ở |
|---|---|---|---|
| 1 | [B7 lần 4](../../2026-12-29/lich-su/300-claude-sua-b7-lan-4.md), #101 | Script | `assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-4/` |
| 2 | [Bảy vũ khí](../../2026-12-29/lich-su/302-sua-vu-khi-story.md#việc-2-sửa-bảy-vũ-khí), #102 | Script và hai prompt có sẵn ở đó | `assets/imagegen/sheets/characters/ban-thu/b7-vu-khi-story-2/` |
| 3 | Khử quầng 12 boss và hồn thú, #104 | Script | `assets/imagegen/sheets/characters/ban-thu/chibi-30-2/` |
| 4 | Nền Sương Khẩu, #105 | ImageGen, một mẫu | `assets/imagegen/hieu-ung/ban-thu/30-suong-khau-2/` |
| 5 | Bản thử Du cảnh lần 2, #103 | Script, CSS | `assets/imagegen/hieu-ung/ban-thu/30-hud-2/` |

Tiêu chí của việc 1 và 2 nằm trong hai bản đã dẫn. Tiêu chí của việc 3, 4, 5 nằm trong issue.

## Việc 3: khử quầng

Chạy từ gốc repo:

```sh
C=assets/imagegen/sheets/characters/ban-thu/chibi-30-1/roi
python3 handoff/2026-12-30/khu-quang.py assets/imagegen/sheets/characters/ban-thu/chibi-30-2/roi $C/boss-*.png $C/hon-thu-*.png
```

[Script](../khu-quang.py) bỏ phần mờ màu xám, giữ phần mờ có màu như lửa và sét. Claude đã chạy thử cả 12 hình trên nền tối và sáng: chín hình sạch. Tiên chủ, hạc và hồ ly có lông, lụa trắng dễ bị ăn mất nên dùng ngưỡng nhẹ hơn và **còn chút quầng** ở kẽ tóc, kẽ đuôi, quanh chân: xử lý riêng ba hình này bằng mặt nạ cho các kẽ đó. Đừng áp ngưỡng mạnh, dải lụa của Tiên chủ sẽ thủng lỗ chỗ.

## Việc 4: nền Sương Khẩu

Ảnh 1: `30-map/3.webp`, giữ bố cục. Ảnh 2: `30-chan-dung/splash.png`, chỉ lấy kiểu bia. Chọn kiểu vòng tròn đồng tâm của tranh mở đầu vì tranh đó đạt; nền map và đạo cụ theo nó.

```text
Image 1 = the current map: keep every path, stream, house, bridge, fence and the open fighting ground at the same position and size. Image 2 = design reference for the stone stele ONLY; do not draw the person.
Top-down three-quarter game ground of Suong Khau, a poor northern Chinese mountain village of hunters and woodcutters in early spring. One single continuous painting filling the whole square canvas, not a grid.
Left bank: an old grey standing stele, worn concentric oval rings carved shallow on its face as in image 2, one clear deep dark crack running diagonally from the top right edge down to the base, a chip missing at the top, snow on its shoulders, a small plain stone offering bowl at its foot. The stele is dormant: NO glow, NO gold light.
Absolutely NO rope around the stele, NO white zigzag paper, NO dragon carving, NO shrine gate.
Snow, packed dirt and stone blend irregularly; no tiled stamps, no repeated patches. Cold grey stone #3A434A, dark indigo #25272E, silver mist #A7B6BD; only windows and lanterns are warm. Crisp painted detail at full size, calm and lower contrast on the paths.
No characters, no UI, no text, no baked character shadows.
```

- Xuất cỡ lớn nhất ImageGen cho, cạnh ngắn ít nhất 1536 px, không phóng từ ảnh nhỏ. Công cụ không cho tới cỡ đó thì ghi cỡ thật và giao như vậy.
- Làm lại `stele.png` rời theo cùng kiểu bia, nền trong suốt, có điểm neo.
- Tối đa hai lượt cho cùng một lỗi. Chưa làm lại ba vùng kia.

## Việc 5: Du cảnh lần 2

Chép `30-hud/` sang thư mục mới rồi sửa `index.html`:

| Lỗi | Cách sửa |
|---|---|
| Người cao 101 px, 13% màn hình | `#hero` đổi `clamp(170px,26vh,340px)` thành `48vh`. Claude chạy thử ở 1366×768: người cao khoảng 24%. Tính lại luật màn hình dọc theo cùng cách |
| Chân trượt | `.00034` ở dòng tính `step` thành `.000407`. Đã đo với cỡ 48vh: đi 24,99 px mỗi 80 ms, bước chân cần 25,01. Đổi cỡ người thì đổi số này theo cùng tỉ lệ; màn hình dọc cần số riêng |
| NPC, đèn, hiệu ứng nhỏ so với người | Phóng theo người. Khâu Bá còng lưng phải thấp hơn nhân vật chính |
| Chiêu rời vũ khí | Đang dùng chung một độ lệch `shift`. Thay bằng điểm riêng cho từng chiêu, tính từ điểm nắm `grip_x`, `grip_y` và góc `sword` trong `khung.csv` của B7: Bán Nguyệt và Xuyên Vân ở mũi vũ khí, Phong Hồi ở tay, Sa Bạo Trảm lấy hông làm tâm. Bách Mạch và Vọng Nguyệt giữ nguyên, đã đúng |
| Bán Nguyệt hiện trước nhịp chém | Khung hiệu ứng đầu bắt đầu cùng khung `chem-2` |
| Phong Hồi quét ngang mặt | Hạ xuống ngang tay ở khung 0–3 |
| Vạch sáng ngang ở Xuyên Vân | Nằm ở chỗ nối hai lớp `sau` và `truoc`, ngang tầm chân. Chưa rõ do ảnh cắt hay do trình duyệt co giãn; thử chồng hai lớp vài px trước |
| Tên game sai | "Vạn Hồn **Vấn** Đạo" ở `<title>` và `<h1>` |
| Khung kính xanh | Gỗ tối và ngọc, viền vàng mảnh, nền đặc, góc nút 6 px, góc bảng 10 px. Không chuyển sắc, không trong suốt |

Dùng khung B7 lần 4 và nền Sương Khẩu mới. Xuyên Vân là chiêu cung mà đang bắn bằng kiếm: ghi rõ trong README là chỉ thử vị trí, không vẽ thêm dáng. Ghi lại ảnh máy tính 1366×768, điện thoại 390×844, và sáu chiêu ở khung 0, 2, 4, 6 cả hai hướng.

## Đừng làm lúc này

- **Vẽ lại hình chibi sai, #106:** Vệ Tuyết, Mạnh Kình, Ách, Sa Hạt, Cốt Ma và tỉ lệ 12 NPC. Chờ chủ dự án duyệt B7 và tỉ lệ đầu, để khỏi vẽ hai lần.
- **Ba vùng còn lại, tám mặt đất, icon.** Icon có hai bộ vẽ cùng món khác nhau, chủ dự án phải chọn trước.

## Kết quả kiểm

| Phần | Kết quả |
|---|---|
| Du cảnh, câu 3, 4, 7, 10 | **Chưa đạt:** các lỗi ở việc 5. Đạt: đổi lớp qua đèn và NPC, hướng trái, số hồi chiêu đọc được, 95 ảnh tải đủ, không báo lỗi |
| Boss, hồn thú, câu 7, 8 | **Chưa đạt:** quầng xám trên nền tối. Hình và dáng đạt |
| Sương Khẩu, Vệ Tuyết, Mạnh Kình, Ách | **Chưa đạt**, xem #106. Bạch Uyên đạt. Khâu Bá đúng chi tiết. Hà Bà khó thấy một bàn chân, lỗi nhẹ |
| NPC làng, câu 6, 12 | **Chưa đạt:** khoảng 2,5 đầu theo ước lượng bằng mắt, B7 theo quy cách 3,5 |
| Quái | Sa Hạt thiếu chân, Cốt Ma thiếu tay. Cán thương của lính tuần (nhóm NPC) đè lên giày, lỗi nhẹ. Còn lại đạt ở dáng tĩnh |
| Bốn vùng, câu 11, 12 | Đúng địa danh. **Chưa đạt:** nhòe vì phóng từ 617 px; bia Sương Khẩu sai. Dấu kiếm giữa sân Thiên Phong chỉ thấy khoảng hai vòng gió, SEC-01 ghi ba |
| Mặt đất, đạo cụ | Mép nối kín. Cỏ, nước, dung nham, sàn tre lặp thấy rõ. Hai cây thông có viền sáng mảnh trên nền tối |
| 56 icon ở 40 px | Đạt phần lớn. Cánh 09 và 17 gần như giống nhau; cánh 22 chìm vào nền tối |
| Chân dung Tần Mặc, tranh mở đầu | Đạt: đúng hồ sơ CHR-001, sáu nét mặt phân biệt được. Chỉ sai tên game |

**Chưa kiểm:** trong game thật, chuyển động của 42 hình chibi, người ngồi trên thú, cánh và trang bị trên người. Bố cục điện thoại và kho mới xem qua ảnh Codex chụp.

## Không được ghi đè

`30-hud/`, `30-map/`, `30-icon/`, `30-chan-dung/`, `chibi-30-1/`, `b7-kho-do-1/`, `b7-nhan-vat-1` đến `b7-nhan-vat-3`, `b7-vu-khi-story-1`, bộ đang dùng, story và catalog. Không commit hay `ship` hình, không tự duyệt.

## Giao lại

Giao Claude, kèm kết quả từng tiêu chí, prompt đã dùng và ảnh trước sau. Kiểm đạt thì Claude gom cho chủ dự án duyệt một lần: B7 và tỉ lệ đầu, cỡ người trên màn hình, bản thương nào, bộ icon nào. Các việc khác giữ nguyên trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
