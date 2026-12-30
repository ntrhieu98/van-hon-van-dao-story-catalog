# Vẽ nét khu trung tâm của ba vùng mới · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

[#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56) · [Bản Codex giao](320-kiem-bon-vung.md) · [Bảng việc](../../README.md#việc-và-trạng-thái)

Bố cục, màu và NPC của bốn vùng **đạt**. Còn **một lỗi phải vẽ**: nền Chiêu Kinh, Thiên Phong Sơn và Huyết Nham Hiệp mờ hẳn cạnh nhân vật. Đường đi và lớp che cũng có lỗi, Claude đã sửa xong bằng script.

## Việc cần làm: vẽ nét một mảng cho mỗi vùng

**Lỗi (Studio câu 7, 12):** tranh ba vùng chỉ rộng khoảng 1.664 px, phải phóng 2,5 lần ở màn 1280×720 và 3,7 lần ở 1920×1080. Sương Khẩu dùng tranh 4.992 px nên nét. [So bốn vùng ở 1080p](../../../assets/imagegen/hieu-ung/ban-thu/30-du-canh-bon-vung-2/kiem/do-net-1080.jpg).

Làm đúng cách đã dùng cho quảng trường Sương Khẩu: [yêu cầu 311, việc 2](311-sua-du-canh-rong.md#việc-2-vẽ-thử-một-mảng-nền-nét-105) và [script ghép](../../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/net/ghep.cjs). Chỉ vẽ **một mảng mỗi vùng**; phần còn lại chờ chủ dự án duyệt bố cục.

Làm trong [30-du-canh-bon-vung-2](../../../assets/imagegen/hieu-ung/ban-thu/30-du-canh-bon-vung-2/index.html). Tọa độ theo khung 1664×945: đưa tranh về cỡ này rồi mới cắt, vì tranh Thiên Phong Sơn là 1672×941 và Huyết Nham Hiệp là 1665×945.

| Vùng | Vùng cắt (x, y) | Phải giữ nguyên | Thêm vào prompt |
|---|---|---|---|
| `kinh` | 560–1120, 300–618 | Hoa sen lát đá, sạp chợ, đầu cầu vòm, cây liễu | `spring capital market plaza, carved lotus medallion in pale paving, striped awnings, red timber, blue tile roofs, peach blossom` |
| `son` | 560–1120, 300–618 | Thanh kiếm và dải lượn khắc trên đài, đình tây, chân bậc đá, suối | `mountain sword platform, engraved sword and flowing ribbon inlaid in stone paving, bamboo, orange maple, stone lanterns, clear stream` |
| `nham` | 700–1260, 280–598 | Bia Lưu Đày, cọc và dây đỏ, vết nứt nham thạch | `volcanic canyon plaza, dark red flagstones with thin glowing lava cracks, carved stone stele on stepped base, black posts with red ropes` |

**Ảnh cần đính kèm:** mảng cắt đã phóng to (ảnh cần sửa), rồi [nền Sương Khẩu](../../../assets/imagegen/hieu-ung/ban-thu/30-du-canh-bon-vung-2/scene/3.webp) làm mẫu độ nét. Lấy màu theo mảng cắt, không lấy màu tuyết.

**Prompt chung**, thay `{...}` bằng cột cuối:

`Redraw the first image, an exact crop of a game map, at much higher detail. Keep every building, tree, path, stone, lantern, water edge and shadow in exactly the same position, size and camera angle; the edges must line up with the original crop. Keep the palette and light of the first image. Use the second image only as the reference for sharpness and brush finish, not for its snow or colors. Crisp painted 2.5D xianxia game terrain: {...}. Readable roof tiles, wood grain and individual paving stones, no repeated wavy streaks. No people, no animals, no text, no UI, no blur.`

**Ghép:** đặt mảng mới vào đúng tọa độ, làm mềm mép 24 px gốc, xuất `map.webp` 4992×2835 cho từng vùng. Lớp che dùng chung tệp này nên tự nét theo. Lưu tranh cũ, mảng cắt, ảnh gốc và prompt vào `kinh/net/`, `son/net/`, `nham/net/`.

**Đạt khi:**

- [ ] Mỗi mảng rộng ít nhất 1.536 px thật, không phải phóng từ ảnh nhỏ.
- [ ] Nhà, bia, hình khắc và mép đường lệch không quá 4 px gốc. Đi qua bốn mép không thấy vết nối hay đổi màu.
- [ ] Có ảnh trước và sau ở điểm xuất phát của từng vùng, cỡ 1920×1080 và 390×844.
- [ ] Đi tới đủ 45 mốc, nói chuyện đủ 33 NPC, trang không báo lỗi.
- [ ] Có clip và ZIP mới từ thư mục bản 2.

Mảng nào lệch bố cục thì vẽ lại tối đa hai lần; vẫn lệch thì ghi rõ và giao lại Claude.

## Claude đã sửa trong bản 2

Claude cho người đi tới khoảng 700 điểm trên mọi con đường và xem ảnh từng điểm. Các chỗ sai đã sửa và xem lại: [ảnh 1](../../../assets/imagegen/hieu-ung/ban-thu/30-du-canh-bon-vung-2/kiem/diem-da-sua-1.jpg) · [ảnh 2](../../../assets/imagegen/hieu-ung/ban-thu/30-du-canh-bon-vung-2/kiem/diem-da-sua-2.jpg).

| Vùng | Lỗi trong bản 1, tọa độ tranh | Đã sửa |
|---|---|---|
| Huyết Nham Hiệp | Mốc Sân suối (407, 209) đứng giữa nước; đường đè mái nhà ở (403, 297), (1430, 409) và vách đá ở (192, 222) | Dời mốc sang sân đá (575, 241), nắn đường ra mặt đất |
| Chiêu Kinh | Đứng trên tán đào ở (245, 745), (368, 611), (1612, 305); trên mái ở (1539, 180), (1596, 372) | Thêm bốn lớp che, nắn đường |
| Sương Khẩu | Đứng trên tán thông ở (579, 258), (194, 94), (1593, 161), (1451, 862), trên đèn đá ở (966, 560); Hà Bà đứng giữa giàn phơi | Nắn đường, thêm ba lớp che, dời mốc Đường rừng, Bờ đông và Hà Bà |
| Thiên Phong Sơn | Đứng trên đèn đá ở (178, 818) | Nắn đường |
| Cả bốn | Người bị cột đèn che nhưng kiếm vẫn hiện, ở (776, 778) và (888, 782) | Người và kiếm luôn cùng một lớp |
| Cả bốn | Tung chiêu sau cây hoặc mái thì người mờ | [Lớp che mờ hơn khi tung chiêu](../../../assets/imagegen/hieu-ung/ban-thu/30-du-canh-bon-vung-2/kiem/chieu-sau-cay.jpg) |

## Kết quả kiểm

| Studio review | Kết quả |
|---|---|
| 7, 12 | **Chưa đạt** độ nét ở ba vùng mới, là việc ở trên. NPC đầu to hơn người chơi vẫn chờ [#106](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/106), không sửa lúc này |
| 8 | **Đạt** sau khi sửa. Vài bụi cây, hàng rào nhỏ vẫn chưa che người, chấp nhận ở bản thử |
| 10, 11 | **Đạt.** Xem sáu chiêu cạnh vật che ở ba vùng mới, một hướng, giữa chiêu |
| Đường và NPC | 45 mốc và 33 lời thoại chạy đúng ở 1280×720, 390×844 và 844×390, không lỗi trang |
| Tốc độ | Khoảng 60 khung hình/giây khi tung chiêu liên tục, Chrome chạy ẩn trên máy tính |

**Ghi lại, chưa sửa:** ở 844×390, tên NPC đứng sát mép phải bị ô chọn vùng che một phần.

**Chưa kiểm:** điện thoại thật, trong game thật, ban đêm, đổi trang bị, nhiều người cùng chơi, clip MP4.

## Không được ghi đè

`30-du-canh-bon-vung/`, `30-vfx-tang-3/`, [các bộ nêu ở bản 319](319-moi-duyet-tong.md#sau-khi-bạn-trả-lời), story và bộ đang dùng. Trong bản 2, chỉ thay ba tệp `map.webp`, giữ nguyên các tệp Claude vừa sửa. Không `ship` hình.

## Xong thì

Giao lại Claude kiểm. Đạt thì Claude gộp bốn vùng vào [tám món đang chờ chủ dự án](319-moi-duyet-tong.md#tám-món-cần-chọn). Chủ dự án có thể trả lời tám món đó bất cứ lúc nào, không cần chờ việc này. Các việc chờ khác giữ nguyên trong [bảng](../../README.md#việc-và-trạng-thái).
