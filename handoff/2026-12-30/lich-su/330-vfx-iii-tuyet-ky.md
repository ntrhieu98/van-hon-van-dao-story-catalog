# Vẽ năm tuyệt kỹ kiểu VFX III, mỗi vũ khí một thanh chiêu · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

[#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110). Chủ dự án đã [duyệt sáu chiêu VFX III](../../duyet.md) và nhắn: "Còn bộ VFX skills cái nào chưa có thì triển khai, chờ duyệt thì duyệt đi". Kiểu VFX III từ nay là mẫu chuẩn. Phượng ở Bán Nguyệt và rồng ở Phong Hồi được giữ.

Còn 34 chiêu, chia bốn đợt trong #110. **Lượt này chỉ làm đợt 1.** Đợt 2 đến 4 chờ Claude kiểm đợt 1 đạt rồi mới giao, để lỗi không lặp ra 34 chiêu.

## Việc 1: vẽ năm tuyệt kỹ

Năm chiêu độc lập nên chia cho `ve_hinh`, mỗi agent một chiêu, tối đa ba agent cùng lúc. Làm xong Thập Tam Kiếm Ảnh, tự xem đạt rồi mới chia bốn chiêu còn lại.

Mỗi chiêu làm như sáu chiêu đã duyệt trong `30-vfx-tang-3`: một `art.png` nền trong vẽ bằng ImageGen, cộng ba lớp Canvas trong `depth.js`. Nhịp và ý tưởng lấy theo tám khung cũ đã duyệt, chỉ bỏ đốm sao trắng.

| Chiêu | Vũ khí | Tám khung cũ | Phải giữ | Màu | Lớp nền → tiền cảnh |
|---|---|---|---|---|---|
| Thập Tam Kiếm Ảnh | Kiếm | `assets/imagegen/chieu/thap-tam-kiem-anh-*.webp` | Đúng **13** bóng kiếm. Xếp vòng quanh người, rồi lần lượt lao vào **một** mục tiêu | Lam đậm, lõi trắng xanh | Kiếm trận dưới đất → mảnh kiếm vỡ, vệt gió |
| Huyết Nguyệt Đương Không | Đao | `huyet-nguyet-duong-khong-*.webp` | Trăng máu mọc sau người, một nhát bổ dọc xẻ đôi trăng, chạm **đúng mặt đất** | Đỏ thẫm, cam, vàng ở mép | Quầng đỏ và bóng trăng → đất nứt, tia máu |
| Thất Thủ Quy Nhất | Quyền | `that-thu-quy-nhat-*.webp` | Đúng **7** tấm đá, ghép dần thành vòng, khép kín rồi nổ ra | Hổ phách, nâu đá | Vòng ấn dưới đất → tấm đá phía trước người, đá vụn |
| Phá Quân Nhất Kích | Thương | `pha-quan-nhat-kich-*.webp` | Rồng quấn mũi thương lao ngang, đầu rồng ở sau mũi thương | Tím, tím than, viền lam nhạt | Vệt xung phong sát đất → vảy rồng, sóng xung kích |
| Bát Môn Kim Tỏa | Bút | `bat-mon-kim-toa-*.webp` | Đúng **8** cổng dựng quanh mục tiêu, xích nối vào ổ khóa ở giữa | Mực tím đen, xích vàng kim | Trận bát quái bằng nét mực → hai cổng gần nhất, mắt xích |

Ảnh đính kèm khi vẽ, theo thứ tự:

1. Tám khung cũ của chính chiêu đó, là mẫu dáng.
2. [Sáu chiêu đã duyệt lúc đỉnh](../../../assets/imagegen/hieu-ung/ban-thu/moi-duyet-30/sau-chieu.jpg), là mẫu nét, độ to và độ dày.
3. `art.png` gần nhất về hình trong `30-vfx-tang-3`: `gio` cho Kiếm và Thương, `lua` cho Đao, `cat` cho Quyền, `trang` cho Bút.

### Prompt

Phần chung, đặt sau phần riêng của từng chiêu:

> Image 1 is the shape and timing reference, keep its idea and its exact object count. Image 2 is the approved VFX III style reference for brushwork, scale and density. Image 3 is the material reference. Single isolated original xianxia game ability VFX sprite, painted 2.5D look, crisp tapered brush edges, dark same-hue underpainting so the silhouette reads on snow, grass and night, saturated mid tones, narrow bright leading edges. Wide composition, generous transparent margin, no cropping, fully transparent RGBA background. No humans, no ground, no backdrop, no text, no grid, no white star sparkles, no broad bloom, no haze.

- **Thập Tam Kiếm Ảnh:** `Exactly thirteen separate spectral jian swords in a tilted elliptical ring seen from 55 degrees above, all points facing inward, each blade slim with a visible guard and a short trailing ribbon of deep sapphire energy. The centre of the ring stays completely empty for the character. Near swords slightly larger than far ones, no two blades touching.`
- **Huyết Nguyệt Đương Không:** `A huge dark crimson moon split in two halves by one tall vertical saber cut, the cut is a thin molten gold line that widens near the bottom, torn crescent edges of dark red silk-like flame peel outward from both halves. The space below the moon stays empty for the character. Heavy downward force, not symmetrical, no face on the moon.`
- **Thất Thủ Quy Nhất:** `Exactly seven thick amber stone shield slabs with glowing cracks, arranged as an open ring seen from 55 degrees above, each slab a different broken outline, front slabs low enough to leave the head and chest of the character visible. Heavy carved rock, not glass, not crystals.`
- **Phá Quân Nhất Kích:** `A long violet spirit dragon coiled around a spear thrust, flying to the RIGHT, the steel spear point clearly ahead of the dragon's jaws, mane and whiskers streaming to the left, body tapering into torn indigo wind. Long horizontal shape, strong forward speed, readable dragon head at 200 px.`
- **Bát Môn Kim Tỏa:** `Exactly eight small ancient Chinese gate towers made of dark violet ink brush strokes, standing in a wide ellipse seen from 55 degrees above, heavy golden chains running from every gate to one round golden lock in the centre. Gates upright and evenly spaced, chains with readable links, space between the gates stays transparent.`

Hình ra sai số lượng (13, 7, 8) thì vẽ một vật rồi xếp bằng script, không chấp nhận gần đúng.

## Việc 2: mỗi vũ khí một thanh chiêu

Chủ dự án hỏi vì sao chiêu của Kiếm và Đao nằm lẫn nhau. Bản thử mới sửa như sau:

- Nút vũ khí và phím Q đổi lần lượt đủ 8: Kiếm, Đao, Trượng, Quyền, Cung, Quạt, Thương, Bút. Thanh chiêu chỉ hiện 5 chiêu của vũ khí đang chọn, theo [bảng chiêu](../../../assets/imagegen/mau/README.md#chọn-mẫu-chiêu-theo-hình). Phím 1 đến 5 theo thứ tự trong bảng, phím 5 là tuyệt kỹ.
- Chiêu chưa có bản VFX III thì nút mờ, ghi "Chưa có", bấm không ra gì. Tổng cộng 11 chiêu bấm được: sáu chiêu cũ và năm tuyệt kỹ mới.
- Tung chiêu không tự đổi sang vũ khí khác. Trượng, Quyền, Quạt, Thương và Bút chưa có hình cầm trên tay người mới, nên để tay không, **không cho cầm tạm Kiếm**. Hình cầm vũ khí vẫn chờ duyệt mẫu nhân vật.
- Boss và quái giữ nguyên, để kiểm vòng đỏ.

## Nơi lưu

Tạo `assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/`, chép từ `30-bai-san-2` rồi sửa. Mỗi chiêu một thư mục con gồm `art.png` và `prompt.txt`, ghi đúng prompt đã dùng.

Chủ dự án xem GIF, không mở HTML. Quay bằng `quay.mjs` và ghép bằng `ghep.py` trong [`moi-duyet-30-gif`](../../../assets/imagegen/hieu-ung/ban-thu/moi-duyet-30-gif/): chép hai tệp sang thư mục mới, sửa danh sách cảnh. Cần có:

- Mỗi tuyệt kỹ một GIF 800×450: tốc độ thật, rồi chậm ¼.
- Một GIF ghép cả tám tuyệt kỹ cạnh nhau, có tên chiêu và tên vũ khí.

## Tiêu chí hoàn thành

- [ ] Đếm đúng 13 kiếm, 7 tấm đá, 8 cổng ở khung đỉnh.
- [ ] [Studio review](../../../AGENTS.md#studio-game-review-đồ-họa) câu 7, 8, 10, 11 đạt trên nền tuyết, cỏ và đất đỏ, hai hướng, ở 1280×720, 390×844 và 844×390.
- [ ] Đo bằng cách của `30-vfx-tang-3/README.md`: mỗi tuyệt kỹ phủ ít nhất 970 cột ở đỉnh, bằng mức thấp nhất của sáu chiêu đã duyệt.
- [ ] Mặt và thân nhân vật thấy rõ ở mọi khung. Vòng đỏ của boss thấy rõ khi tung chiêu.
- [ ] Không có đốm sao trắng. Rồng của Thương không giống rồng của Phong Hồi về màu và dáng.
- [ ] Đổi đủ 8 vũ khí, mỗi thanh đúng 5 chiêu, trang không báo lỗi.
- [ ] Sáu chiêu đã duyệt giữ nguyên hình và nhịp.

Xong thì giao Claude kiểm, ghi rõ phần chưa kiểm.

## Không được ghi đè

`30-vfx-tang-3/`, `30-bai-san-2/`, `moi-duyet-30/`, `moi-duyet-30-2/`, `moi-duyet-30-gif/`, `assets/imagegen/chieu/`, và [danh sách bản 327](327-moc-ba-bai.md#không-được-ghi-đè). Chưa có lệnh "merge V4": không thay bộ đang dùng, không đưa hình lên repo.

## Việc khác

- Chủ dự án đã duyệt nốt nhân vật, cỡ người 24%, vũ khí, map, boss, icon và túi đồ. Việc mở ra nằm ở [danh sách sau duyệt](../viec-sau-duyet.md), **không làm trong lượt này**.
- Ba chiêu R cũ của [#89](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/89) thôi dùng, vì VFX III đã có đúng ba chiêu này. Giữ tệp để tham khảo.
- Các việc còn lại giữ theo [bảng trạng thái](../../README.md#việc-và-trạng-thái).
