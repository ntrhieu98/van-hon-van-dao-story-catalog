# Texture Áo vải, cỡ mới hai áo và sửa ba chiêu R · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án nói ngày 29/12/2026: "Bỏ lấp lánh đi, tạo hiệu ứng VFX lên vũ khí. Nhân vật to ra một chút và đổ bóng, tạo texture rõ ràng", rồi "Cái nào giao được cho codex thì giao đi".

**Code game lo, Codex không vẽ:** VFX trên vũ khí, bóng đổ, cỡ nhân vật trên màn hình. Vì vậy hình nhân vật và vũ khí **không có** ánh sao, bụi, vệt sáng, quầng sáng hay bóng dưới chân. Mọi yêu cầu lấp lánh cho vũ khí ở [bản 269](269-claude-but-dung-huong-va-lap-lanh.md#3-lấp-lánh) và [271](271-claude-sua-lap-lanh-b6.md) hết hiệu lực. Không làm thư mục `lap-lanh/` nữa.

| Phần | Việc | Lưu vào `assets/imagegen/` | Issue |
|---|---|---|---|
| A | Áo vải: texture rõ, sửa viền tay cầm Bút | `sheets/characters/ban-thu/b6-ao-vai-29-15/` | [#98](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/98) |
| B | Bạch Vân Bào, Tử Vân Bào: bảy vũ khí cỡ mới, Bút đúng hướng | `sheets/characters/ban-thu/b6-bay-mon-29-11/` và `b6-tu-van-bao-29-8/` | [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91) |
| C | Sửa ba chiêu R mẫu | `hieu-ung/ban-thu/bach-mach-quy-nguyen-4/`, `xuyen-van-than-tien-4/`, `vong-nguyet-5/` | [#89](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/89) |

Ba phần chạy song song được, mỗi phần một agent. Riêng Bút của phần B đợi bàn tay cầm Bút của phần A xong. Xong phần nào ghi kết quả phần đó, rồi giao Claude một bản chung.

## A. Áo vải

Nguồn là [29-14](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-14/), khung 900 × 1240. Chép đủ bộ sang 29-15, trừ `lap-lanh/` và các GIF lấp lánh.

### Texture

Phóng to thì vải đẹp. Ở 90 px, áo, quần và giày gộp thành một mảng tối và chìm trên đá. Đo bằng `uv run handoff/2026-12-29/do-texture.py ẢNH`, số là chênh lệch giữa nếp sáng và nếp tối ở 90 px:

| Vùng | Áo vải 29-14 | Bạch Vân Bào | Tử Vân Bào | Mốc cho 29-15 |
|---|---:|---:|---:|---:|
| Ngực áo | 54 | 149 | 90 | ≥ 70 |
| Quần | **37** | 146 | 95 | ≥ 60 |
| Giày | 64 | 83 | 74 | ≥ 75 |
| Tóc | 47 | 140 | 54 | ≥ 60 |

Mốc là mức đề xuất. Số tóc của Bạch Vân Bào lẫn cả vải trắng phía sau nên đừng lấy làm chuẩn. Mắt thấy rõ và đẹp mà thiếu số thì báo lại, đừng ép hình.

- **Ít mà to:** gom thành vài nếp lớn, ba mức sáng tối rõ ràng. Hoa văn chìm li ti trên áo mất hết ở 90 px, để rất nhẹ.
- **Tách mảng:** áo chàm sáng hơn quần một bậc. Thắt lưng, viền cổ và dây quấn giày sáng nhất để cắt dáng người thành từng khúc.
- **Bốn chất liệu:** vải thô mờ, da có vệt sáng hẹp, vòng bạc sáng gọn, tóc nâu đen có vài lọn bắt sáng lớn.
- **Tách nền tối:** thêm cạnh sáng xanh nhạt mảnh ở bên trái, phía có nguồn sáng, nằm bên trong nét viền. Không làm quầng sáng quanh người.

ImageGen thường làm lệch dáng, nên chỉ lấy màu và sáng tối từ hình mới: căn hình mới trùng 29-14, rồi cắt bằng đúng alpha cũ của từng lớp. Mặt và hai bàn tay giữ nguyên điểm ảnh cũ. Không tăng tương phản cả hình bằng script để qua số đo. Để phần tóc và giày thành lớp riêng, vì hai áo kia sẽ dùng chung sau khi được duyệt.

Ảnh 1 là [tay-khong-b6.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-12/tay-khong-b6.png), ảnh 2 là [Tử Vân Bào](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-7/tay-khong-b6.png).

```text
Repaint the surface materials of the character in image 1. Keep everything else exactly: same pose, same silhouette, same
face, same hands, same proportions, same outfit design, same camera angle, same position and size in the frame.
Image 2 = the same game: match how clearly its cloth folds and materials read, not its clothes or colours.
This figure is shown only 90 pixels tall in the game, on pale sand and on dark blue stone. Every material must read at that size.
Cloth: humble coarse indigo cotton of a beginner martial artist, matte, never silk. Replace the many faint creases with a few
large clear folds, painted in three distinct tones: deep navy shadow, indigo body, lighter blue-grey lit planes.
The jacket is one step lighter than the trousers. The trousers have four or five big readable folds, bunched above the boots.
The sash, its hanging ends and the collar trim are the lightest cloth and cut the figure into clear sections.
Boots and bracers: warm dark brown leather with narrow highlights, the wrapped straps clearly lighter than the leather.
Metal cuffs: small crisp silver highlights. Hair: dark brown, grouped into large locks, each with one broad soft highlight.
Light comes from the upper LEFT. A thin cool light edge on the left side of the body, inside the dark outline.
Clean dark outline, polished hand-painted 2D game art. No fine noise, no dirt, no photographic fabric, no glossy plastic.
No cast shadow, no ground, no glow, no aura, no sparkles, no weapon, no text. Fully transparent background.
```

### Tay cầm Bút

Viền ngoài bàn tay cầm Bút ở [but-7x.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-14/but-7x.png) còn mềm, ngả nâu tím và có răng cưa ở phía mu tay và ngón út. Bàn tay buông ngay bên cạnh thì nét đen, liền và gọn. Đã vá hai lượt chưa hết, nên **lần này vẽ mới** bằng [prompt bàn tay ở bản 269](269-claude-but-dung-huong-va-lap-lanh.md#1-bút), giữ nguyên vị trí, góc và điểm nắm của 29-14. Xong mà vẫn lỗi viền thì dừng và ghi rõ, không vá lượt thứ tư.

### Đạt khi

- [ ] Ảnh 90 px, và phóng 3 lần từ chính ảnh 90 px đó, trên cát, đá tối và nền đêm: 29-14 bên trái, 29-15 bên phải. Thấy ngay áo khác quần, có thắt lưng, nếp quần và dây quấn giày.
- [ ] Alpha từng lớp trùng 29-14, trừ bàn tay cầm Bút. Mặt và hai tay còn lại trùng từng điểm ảnh.
- [ ] Bàn tay cầm Bút phóng 7 lần cạnh bàn tay buông: cùng độ đậm và độ sắc của viền, đủ năm ngón.
- [ ] Bảy bộ ghép đúng từ các lớp, kèm kết quả `do-texture.py` và prompt đã dùng.

## B. Hai áo còn lại

Áo vải 29-14 đã đạt về hướng, cỡ và thế cầm. Áp đúng như vậy cho [Bạch Vân Bào](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29-10/) và [Tử Vân Bào](../../../assets/imagegen/sheets/characters/ban-thu/b6-tu-van-bao-29-7/). Dùng lại lớp vũ khí của 29-14, không vẽ mới vũ khí.

- Khung 900 × 1240, thêm 120 hàng trong suốt phía trên, người giữ nguyên cỡ và chỗ đứng.
- Cỡ 1,15 lần, luật riêng từng món và tọa độ tay cầm Bút của hai áo: theo mục 1 và 2 của [bản 269](269-claude-but-dung-huong-va-lap-lanh.md#1-bút).
- Vũ khí dịch theo tay của từng áo, không đổi cỡ và góc.
- Làm sáu món trước. Bút làm sau, khi bàn tay ở phần A đã vẽ xong.
- Không sửa texture hai áo này. Ghép bằng script chạy lại được bằng một lệnh, để sau này thay lớp tóc và giày.

Đạt khi:

- [ ] Có ảnh bảy món × hai áo, cũ ở trên, mới ở dưới; ảnh cận tay 7 lần trên nền sáng và tối; ảnh 90 px trên cát và đá.
- [ ] Không món nào bị cắt ở mép khung, chạm đất hay che mặt. Ngón ôm hết cán. Bút nằm trước vạt áo và tóc, sau cẳng tay, ngòi chỉ về phía mặt nhìn.
- [ ] Không sót bàn tay cũ, không thủng vạt áo và ống tay. Vùng người ngoài tay và vũ khí trùng từng điểm ảnh với bộ cũ.

## C. Ba chiêu R mẫu

Claude đã xem đủ tám khung của bốn bản thử trên nền cỏ. **Bán Nguyệt để nguyên**, chờ xem chuyển động. Ba chiêu R sửa các chỗ dưới đây. Dùng lại prompt trong `prompt.txt` của từng bản, thêm phần tiếng Anh ở cột cuối vào cuối `[EFFECT]`, và đưa `gen.png` của bản hiện tại làm ảnh 1. Khung đếm từ 0.

| Chiêu | Lỗi thấy ở bản hiện tại | Thêm vào prompt |
|---|---|---|
| [Bách Mạch](../../../assets/imagegen/hieu-ung/ban-thu/bach-mach-quy-nguyen-3/) | Rễ giống túm lửa, chưa giống kinh mạch. Khung 2–3 đầu rễ là cục tròn, chưa phải kim. Khung 5 có 11 hoa. Nền đêm 64, dưới mốc 65 | `Each root is one clean curved meridian line with short side branches, not a tuft of flame or feathers. Each needle is a long thin straight acupuncture needle with a pointed tip and a small wound handle, never a ball. Place the twelve flowers like the hours of a clock. The body colour is one step lighter so it reads at night.` |
| [Xuyên Vân](../../../assets/imagegen/hieu-ung/ban-thu/xuyen-van-than-tien-3/) | Khung 2–5 vòng mây bịt kín lỗ giữa, che người. Đuôi tên là lá chồng nhau, không ra ba lông | `The hole of the cloud ring stays open and empty in every cell, at least 24% of the cell wide and 42% high; the clouds bulge outward and to the right, never into the hole. The tail of the arrow has exactly three broad separate feathers.` |
| [Vọng Nguyệt](../../../assets/imagegen/hieu-ung/ban-thu/vong-nguyet-4/) | Khung 4 ba vòng cánh dính thành một bông sen. Khung 5 trăng chạm tóc. Khung 7 còn nguyên đĩa nước | `The three petal crowns are clearly apart, with open water visible between them. The moon stays in the top 22% of the cell. In the last cell the water is gone: only two short arcs of its rim remain.` |

- **Bỏ dấu cộng trắng lấp lánh** ở cả ba chiêu, không thêm lại bằng script. Bốn mươi chiêu đang dùng giữ nguyên.
- Phong cách theo [bản đã chốt](../chot-phong-cach-vfx.md): tụ rõ, bung nhanh, lõi sáng mép sắc, tan thành mảnh.
- Tách `sau-*` và `truoc-*` để lộ mặt và tay. Tệp nộp, cách tách nền và số đo theo [bản ba chiêu mẫu](../ba-chieu-mau.md#cách-làm), trừ bước thêm đốm lấp lánh.
- Mỗi chiêu tối đa hai lượt vẽ. Vẫn lỗi thì ghi rõ và dừng, không vẽ tiếp.

Đạt khi hết lỗi trong bảng, đủ [tiêu chí cũ](../ba-chieu-mau.md#tiêu-chí-hoàn-thành), và người cao 90 px đứng giữa thấy rõ mặt và thân ở cả tám khung.

## Claude đã kiểm và chưa kiểm

- **Đã kiểm:** `bay-mon.png`, `but-7x.png`, `tay-7x.png`, `mau-but.png` của 29-14; ba áo ở 90 px trên nền sáng và tối; tám khung của bốn chiêu trên nền cỏ.
- **Chưa kiểm:** các prompt trên chưa chạy thử. Chưa xem chuyển động, thay đồ khi đi, và chưa xem trong game. Trong bản xem thử của game, bảy món 29-14 nằm đúng tay khi đứng; khi đánh thì tay chưa vung theo vũ khí vì chưa có dáng đánh.

## Còn chờ

- **Áo vải khi đi, chưa vẽ:** bản xem thử trong game cho thấy nam đứng mặc Áo vải, bước đi lại thành áo trắng đội mão của B5, và tay đi xòe ra chứ không nắm vũ khí. Phần A được Claude kiểm đạt thì vẽ mẫu **đi phải tám khung** theo nhịp [B5 đi phải đã duyệt](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-5/), có lớp bàn tay nắm riêng. Các hướng khác, dáng đánh, thi pháp, trúng đòn, gục và nhìn từ sau tính sau mẫu này.
- Texture cho tóc và giày của hai áo kia, rồi đổi Bút và cỡ vũ khí của B5, V4: đợi chủ dự án duyệt B6.
- Ba hướng đi mới của nam B5 **vẫn chưa được trả lời**, đừng coi là đã duyệt.
- Map, icon, quái, nữ, rồng cưỡi: theo [bảng chia phase](../../2026-12-28/phase-v4.md), phải duyệt xong phase trước mới mở, nên chưa giao. Các việc khác xem [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b6-ao-vai-29-14`, `b6-bay-mon-29-10`, `b6-tu-van-bao-29-7`, bốn bản thử chiêu nêu ở phần C, `assets/imagegen/chieu/` và [danh sách bản 271](271-claude-sua-lap-lanh-b6.md#không-được-ghi-đè). Không tự duyệt. Không commit hay `ship` hình V4 khi chưa có lệnh "merge V4".
