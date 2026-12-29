# Vá bản Sương Khẩu mở rộng, vẽ thử một mảng nền nét và khử quầng · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

[#103](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/103) · [#105](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/105) · [#104](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/104) · [Bản Codex giao](310-du-canh-rong.md) · [Bảng việc còn lại](../../README.md#việc-và-trạng-thái)

Claude đã chạy `30-hud-rong` và `30-hud-3` trong Chrome ở cả hai cỡ người. `30-hud-3` **đạt**, giữ làm bản so sánh. `30-hud-rong` có bố cục, cỡ vũ khí và chiêu tốt hơn, nên làm tiếp từ bản này. **Còn ba việc**; chỉ việc 2 cần ImageGen. Xong thì Claude mời chủ dự án duyệt một lần.

## Việc 1: vá bằng script, #103

Lưu ở `assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/`. Claude đã chạy [script](../sua-du-canh-rong.py) trên một bản sao: các chỗ sửa ở bảng dưới đều hiện đúng, và đi tới đủ 11 mốc ở cỡ 18,6% đều thấy trọn người.

```sh
B=assets/imagegen/hieu-ung/ban-thu
rsync -a --exclude test --exclude test24 --exclude '*.zip' --exclude '*.mp4' $B/30-hud-rong/ $B/30-hud-rong-2/
uv run --with pillow python handoff/2026-12-30/sua-du-canh-rong.py $B/30-hud-rong-2
```

| Lỗi trong `30-hud-rong` | Script sửa thế nào |
|---|---|
| Đứng dưới tán đào, tọa độ tranh (940, 502): người biến mất, chỉ còn bóng chân | Lớp che chỉ còn cành và quả, mờ đi 40% khi người ở sau |
| Đứng ở mốc "Lò rèn": người và thợ rèn gần như mất hẳn, vì lớp che phủ cả sân | Lớp che chỉ còn mái và thân lò, thêm lớp riêng cho nhà nhỏ bên phải, dời mốc sang (563, 621) |
| Phong Hồi bị cắt mất một mảng khi đánh cạnh gốc đào | Hết, vì khoảng đất giữa các cành không còn che nữa |
| Phong Hồi, 60–80% thời lượng: vệt kiếm quay về khép thành hình chiếc lá đặc | Vệt mảnh lại còn nửa |
| Vọng Nguyệt: trăng hồng đậm chạm búi tóc, lệch màu với icon trăng trắng | Nâng trăng lên, đổi sang trắng ngọc |
| Chạy có vệt sáng kéo sau mũi vũ khí, nhìn như đang đánh | Bỏ vệt |
| Mốc Khâu Bá, Chợ, Ruộng, Bãi cáo: người dừng đè lên NPC, Khâu Bá bị che kín | Dời mốc sang bên cạnh |
| Bản đồ nhỏ lấy ảnh lớn thu lại nên rối | Dùng ảnh đã thu sẵn |

Nộp thêm: `hud`, `mobile`, bốn vị trí (dưới tán đào, lò rèn, sau nhà nhỏ ở (650, 585), giữa cầu), sáu chiêu hai hướng, tất cả ở hai cỡ; clip và ZIP mới.

**Đạt khi:**

- [ ] Script báo `OK`, trang không báo lỗi.
- [ ] Đi tới đủ 11 mốc, ở cả hai cỡ, thấy rõ mặt và vũ khí của người, không đè kín NPC.
- [ ] Không chiêu nào bị cắt cạnh thẳng khi đánh cạnh gốc đào.

## Việc 2: vẽ thử một mảng nền nét, #105

**Lỗi chính còn lại (Studio câu 12):** tranh 1.664 px trải trên 4.400 px logic nên phải phóng 2,6 lần ở cỡ 18,6% và 3,5 lần ở cỡ 24%. Nhà, bia và mặt đường nhòe hẳn cạnh nhân vật nét. So `hud.jpg` của [bản rộng](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong/hud.jpg) với [bản trước](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-3/hud.jpg) là thấy ngay.

Chỉ vẽ **một** mảng quảng trường trước. Chủ dự án chọn mảng này rồi mới vẽ tám mảng còn lại.

- **Cắt** vùng x 560–1120, y 300–618 từ `30-hud-rong/lang.png`, phóng lên cỡ công cụ nhận, dùng làm ảnh cần sửa.
- **Ảnh mẫu nét và màu:** nền `scene/3.webp` của `30-hud-3`.
- **Prompt:** `Redraw this exact crop of a snowy village game map at much higher detail. Keep every building, tree, road, stone, lantern and shadow in exactly the same position, size and camera angle; the edges must line up with the original crop. Crisp painted 2.5D xianxia game terrain in the style and palette of the second image: readable roof tiles, wood grain, cobbles, footprints, small stones and thin snow patches on the packed-earth road, no repeated wavy streaks. The upright grey stele keeps its single diagonal crack and concentric rings. No rope, no paper charms, no people, no animals, no text, no UI, no blur.`
- **Ghép:** đặt mảng mới lên đúng tọa độ cũ trong `30-hud-rong-2`, làm mềm mép 24 px gốc. Lớp che trong vùng này phải lấy hình từ mảng mới. Lưu ảnh gốc và prompt vào `30-hud-rong-2/net/`.

**Đạt khi:**

- [ ] Mảng rộng ít nhất 1.536 px thật, không phải phóng từ ảnh nhỏ.
- [ ] Bia, nhà, gốc đào, đường lệch không quá 4 px gốc; đi qua mép mảng không thấy vết nối hay đổi màu.
- [ ] Có ảnh trước và sau ở 1366×768, hai cỡ người.

Lệch bố cục thì vẽ lại tối đa hai lần, vẫn lệch thì ghi rõ và giao lại Claude.

## Việc 3: khử quầng, #104

Làm đúng [việc 2 của bản 309](309-sua-chieu-va-hac.md#việc-2-khử-quầng-104), gồm cách làm, bảng vùng cần xem và tiêu chí. Lưu ở `assets/imagegen/sheets/characters/ban-thu/chibi-30-3/`.

## Kết quả kiểm

| Phần | Studio review | Kết quả |
|---|---|---|
| Bản vá `30-hud-3` | 7, 8, 10 | **Đạt.** Trước bia ở x 14%, y 38,5% thấy trọn người ở cả hai cỡ; hết vạch nước và cung sáng sớm; vòng cát không che trán; điện thoại không bị HUD che |
| Sáu chiêu bản rộng | 3, 10, 11 | **Đạt sau khi vá**, trừ Xuyên Vân. Chiêu xuất phát từ mũi vũ khí hoặc ngực, đủ nhịp tụ, phóng, chạm, tan; không che mặt, không cháy trắng |
| Xuyên Vân | 3, 4 | **Chưa đạt.** Tên bay ra từ cung đúng chỗ, nhưng người đứng sẵn thế đẩy tay, không giương và kéo dây. Phải vẽ dáng mới, chờ B7 được duyệt |
| Cầm kiếm, đao, cung | 4, 7, 12 | **Đạt ở thế đứng và chạy.** Cán đi qua lòng tay, đao cạnh sắc xuống và mũi vểnh, cung nằm gần ngang trước đùi, vũ khí rõ ở 1366×768 |
| Bố cục Sương Khẩu rộng | 8, 11 | **Đạt.** Bia nứt đúng kiểu, đường và mốc dễ đọc, cầu và mái che đúng |
| Độ nét nền rộng | 12 | **Chưa đạt**, xem việc 2 |

Chrome không báo lỗi trang, khoảng 60 khung hình/giây khi đứng yên. **Chưa kiểm:** FPS khi tung chiêu, game thật, ban đêm, thay áo, clip `du-canh.mp4`, 11 mốc ở cỡ 24%.

## Không được ghi đè

`30-hud-rong/`, `30-hud-3/` và [danh sách bản 309](309-sua-chieu-va-hac.md#không-được-ghi-đè). Không sửa story, catalog hay bộ đang dùng. Không commit hay `ship` hình, không tự duyệt. Chưa vẽ tám mảng nền còn lại.

## Xong thì

Giao lại Claude kèm kết quả từng tiêu chí. Đạt thì Claude mời chủ dự án chọn một lần: B7 và tỉ lệ đầu, cỡ người 18,6% hay 24%, một trong hai cây thương, một trong hai bộ icon, Sương Khẩu rộng cùng mảng nền nét, 12 boss và hồn thú, cùng [ba chiêu R](../../2026-12-29/moi-duyet-ba-ao-va-ba-chieu.md).
