# Vẽ chín vật mốc cho ba bãi săn còn lại · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

[#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56) · [Bản Codex giao](326-kiem-net-va-moc.md) · [Bảng việc](../../README.md#việc-và-trạng-thái)

Ba làng đã nét và ba vật mốc Tuyết Nguyên đều **đạt**. Dùng ba vật đó làm mẫu, vẽ tiếp cho Đồng Đào Hoa, Đồi Kim Thảo và Bãi Tro Đỏ. Làm tiếp trong [30-bai-san-2](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/index.html).

## Việc cần làm

Vị trí và cỡ giống Tuyết Nguyên, cả ba bãi như nhau. Các chỗ này không trúng cổng hay chỗ quái đứng.

| Đuôi tệp | Đặt chân vật tại (x, y) | Cao trong tranh |
|---|---|---:|
| `-tay` | 300, 425 | 230 |
| `-nam` | 735, 715 | 150 |
| `-boss` | 1330, 385 | 280 |

| Tệp trong `fields/moc/` | Thay `{...}` bằng |
|---|---|
| `kinh-tay.png` | `a gnarled blossoming peach tree leaning over two mossy grey boulders` |
| `kinh-nam.png` | `an overturned merchant handcart with one broken wheel, spilled silk rolls and fruit baskets` |
| `kinh-boss.png` | `a broken mossy stone guardian statue between toppled carved blocks, faint jade glow in the cracks` |
| `son-tay.png` | `a wind-bent golden larch growing from layered sage-grey rocks` |
| `son-nam.png` | `a worn wooden rack of training swords beside a split straw practice dummy` |
| `son-boss.png` | `a huge lightning-split ancient tree trunk wrapped in broken iron chains, faint violet-blue glow in the scorched cracks` |
| `nham-tay.png` | `a cluster of jagged black basalt columns with thin amber veins and one charred dead shrub` |
| `nham-nam.png` | `a ruined wooden ore cart on a short broken rail, spilled dark ore, two snapped timbers` |
| `nham-boss.png` | `a cracked black stone altar with two horned pillars and hanging broken chains, dim ember glow in the cracks` |

**Ba ảnh cần đính kèm, đúng thứ tự:**

1. Mẫu nét và góc nhìn: vật cùng đuôi của Tuyết Nguyên, [tây](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/fields/moc/tuyet-tay.png), [nam](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/fields/moc/tuyet-nam.png) hoặc [boss](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/fields/moc/tuyet-boss.png).
2. Mẫu chất liệu của vùng: mảng làng đã vẽ nét, [kinh](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/kinh/net/raw.png), [son](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/son/net/raw.png) hoặc [nham](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/nham/net/raw.png).
3. Mẫu màu đất: nền bãi, [kinh](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/fields/goc/kinh.png), [son](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/fields/goc/son.png) hoặc [nham](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/fields/goc/nham.png).

**Prompt chung:** `One game map prop on a flat pure magenta background: {...}. Match the first image for brush finish, outline weight, light from the upper left and the high 2.5D camera angle, but do not copy its object or its snow. Match the second image for local materials. Match the third image for the color of the small patch of ground at its base. Crisp painted xianxia game asset, clear silhouette, full object in frame. No snow, no ground plane, no cast shadow, no people, no text, no blur. Portrait composition, object fills 90% of image height.`

Hoa đào hồng dễ bị ăn mất khi tách nền magenta. Với `kinh-tay` và `son-boss`, thay `magenta` bằng `green` rồi tách nền xanh.

**Gắn vào game:** trong `village.js`, bỏ điều kiện `zone===2` ở **hai** chỗ (tạo vật và làm mờ), lấy tên tệp theo `['kinh','son','tuyet','nham'][zone]`. Bóng, lớp trước sau và chuyển mờ 0,2 giây đã chạy cho mọi vật có lớp `landmark`, không cần viết thêm.

Chia được cho ba `ve_hinh`, mỗi agent một bãi. Chỉ phiên chính sửa `village.js`.

## Tiêu chí hoàn thành

- [ ] Chín PNG nền trong, cao ít nhất 768 px, không còn viền magenta hay xanh lá quanh cành, dây và cánh hoa.
- [ ] Nhận ra ngay từng vật ở cỡ trong game. Vật tách khỏi nền, nhất là đá đen và bệ đen trên Bãi Tro Đỏ, cây vàng trên Đồi Kim Thảo.
- [ ] Đi vòng quanh từng vật: trước và sau đúng lớp, vẫn thấy người và quái. Vòng cảnh báo boss nằm trên vật.
- [ ] Hạ đủ 12 mục tiêu và qua mọi cổng ở cả bốn bãi, trang không báo lỗi. Tuyết Nguyên không đổi.
- [ ] Có ảnh 1280×720, 390×844, 844×390, clip và ZIP mới; prompt đã dùng ghi thêm vào `fields/moc/prompt.txt`.

Vật nào sai thì vẽ lại tối đa hai lần; vẫn sai thì ghi rõ và giao lại Claude.

## Claude đã sửa

Vật mốc đang mờ đi và hiện lại đột ngột khi người đi ra sau, trong khi cây và mái trong làng chuyển dần. Đã thêm một dòng vào `scene.css` để chuyển trong 0,2 giây, cập nhật README và ZIP. Clip cũ quay trước khi sửa.

## Kết quả kiểm

Claude chạy lại độc lập trong Chrome ẩn, không lỗi trang.

| Studio review | Kết quả |
|---|---|
| 7, 12: ba làng | **Đạt.** Khu trung tâm nét ngang nhân vật. So 50 ô ở mỗi làng với tranh cũ, không ô nào lệch từ 1 px gốc trở lên. Màu trung bình lệch tối đa 2,5 trên 255 |
| 8, 11: bốn mép mỗi làng | **Đạt.** Đứng ở cả 12 mép, 1920×1080, không thấy đường nối hay đổi màu; nét chuyển dần sang nền cũ. [Bốn mép ở cỡ thật](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/kiem/mep-lang.jpg) |
| 7, 8: ba vật mốc | **Đạt.** Đi trọn một vòng quanh từng vật, lớp đổi đúng khi qua chân vật, bóng bám đất. [Đi vòng](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/kiem/moc-di-vong.jpg) · [390×844 và 844×390](../../../assets/imagegen/hieu-ung/ban-thu/30-bai-san-2/kiem/moc-man-nho.jpg) |
| 10: cảnh báo boss | **Đạt** theo ảnh `canh-bao-*.jpg` của Codex và thứ tự lớp trong code; Claude không chụp lại |
| Chức năng | 53/53 mốc, 41/41 hội thoại, 10/10 chiều cổng trong làng ở 1280×720. Hạ 12/12 mục tiêu ở cả bốn bãi, chạy nhanh 8 lần |

**Ghi lại, chưa sửa:**

- Ngoài mảng nét, ba làng vẫn mờ. Phần này chờ [mẫu Sương Khẩu được duyệt](319-moi-duyet-tong.md#tám-món-cần-chọn), đừng vẽ lúc này.
- Vết nứt xanh trên hai trụ boss gần như không thấy ở cỡ trong game. Chấp nhận được, vì dáng trụ đã đủ nhận ra.
- Ba ghi chú về phom áo, cánh và phím E ở [bản 325](325-net-va-moc-bai.md#kết-quả-kiểm) vẫn còn.

**Chưa kiểm:** điện thoại thật, game thật, ban đêm, nhiều người cùng chơi, xem clip và tốc độ ¼, tốc độ khung hình với nền mới, chuyển mờ 0,2 giây bằng mắt khi chạy thật, cổng ngoài bãi sau khi thêm vật mốc.

## Không được ghi đè

[Danh sách bản 325](325-net-va-moc-bai.md#không-được-ghi-đè). Thêm: ba `map.webp`, ba thư mục `net/`, ba `tuyet-*.png` và `scene.css` trong `30-bai-san-2`. Không `ship` hình.

## Xong thì

Giao lại Claude kiểm. Đạt thì Claude gộp bản này vào [tám món đang chờ chủ dự án](319-moi-duyet-tong.md#tám-món-cần-chọn). Chủ dự án có thể trả lời tám món đó bất cứ lúc nào, không cần chờ việc này. Các việc chờ khác giữ nguyên trong [bảng](../../README.md#việc-và-trạng-thái).
