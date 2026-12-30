# Việc vẽ sau khi chủ dự án duyệt bảy món · 30/12/2026

Đây là danh sách việc, không phải bản bàn giao. Bàn giao kế tiếp cho Codex lấy việc từ đây, kèm link tới mục tương ứng. Trạng thái xem ở [bảng việc](../README.md#việc-và-trạng-thái).

Chủ dự án nhắn: "duyệt luôn bảy món còn lại theo đề xuất". Danh sách tệp được duyệt nằm trong [duyet.md](../duyet.md). Đây **chưa phải** lệnh "merge V4": không thay bộ đang dùng, không đưa hình lên repo.

## Mẫu đã chốt

| Phần | Dùng từ nay |
|---|---|
| Người | [B7 lần 4](../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-4/chuan.png): 3,5 đầu (3,3–3,7), một góc chéo ba phần tư cho mọi hướng. Cách ghép theo [bản vẽ mới](../2026-12-29/ve-lai-nhan-vat.md#cách-giữ-nhất-quán) |
| Cỡ trên màn hình | Người cao **24%** màn hình. Bản chạy thử kế tiếp để cỡ này làm mặc định, không cần thêm `?24` |
| Vũ khí | Bảy món trong [`roi/`](../../assets/imagegen/sheets/characters/ban-thu/b7-vu-khi-story-2/so-90.png), cỡ theo cột `L` của `so-90.py`. Thương dùng **cây trơn** `han-thiet-thuong-linh.png`; cây hoa băng để dành cho cấp cao hơn |
| Icon | Món trùng lấy bộ 32, xem [việc C](#việc-c-icon-57) |
| Bản đồ | Bố cục bốn làng, bốn bãi săn, 12 vật mốc trong `30-bai-san-2` |
| Boss, hồn thú | 12 hình `chibi-30-3/roi/`, chỉ là mẫu phong cách, chưa gán cho nhân vật nào trong truyện |
| Túi đồ | Cách thay đồ trong `30-bai-san-2` |

## Thứ tự

Theo [danh sách đồ họa còn thiếu](do-hoa-con-thieu.md#thứ-tự-giao), là nơi duy nhất ghi thứ tự.

VFX đợt 2 đến 4 của [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110) chạy xen kẽ, không chờ các việc này.

## Việc A: vũ khí trong tay người mới, [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62), [#99](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/99)

### A1: Đao, làm mẫu

Lưu ở `assets/imagegen/sheets/characters/ban-thu/b7-dao-1/`. Đứng, chạy, trúng đòn và ngồi thiền **dùng lại thân B7**, vì Đao cũng nắm một tay như Kiếm: chỉ thay hình vũ khí tại điểm nắm trong `khung.csv`. Vẽ thêm bảy thân:

| Dáng | Số | Theo mẫu |
|---|---:|---|
| Đứng nghỉ, sống đao tựa vai phải | 1 | [`cam-dao.png`](../../assets/imagegen/mau/README.md#thế-cầm-vũ-khí) |
| Đòn bổ hai tay, 150/75/195 ms | 5 | [`don-dao.png`](../../assets/imagegen/mau/README.md#ra-đòn-và-vận-công), hàng phải, khung 0 đến 4. Khung 5 là hình đứng đã có |
| Vận công, hai tay chống đao trước mặt | 1 | `van-cong.png` |

Khung xương chỉ để xem nhịp và hướng tay, **không** theo tỉ lệ người của nó. Ảnh đính kèm: 1 là `b7-nhan-vat-4/chuan.png`, 2 là `b7-nhan-vat-4/chem.png`, 3 là khung xương. Dùng [prompt B](../2026-12-29/ve-lai-nhan-vat.md#prompt), thay `[POSES]` của sheet đòn:

```text
1 both fists rising beside the head, weight on the back leg. 2 both fists high above and behind the head, back arched, front heel lifted: the strongest wind-up. 3 heavy two-handed chop has just landed, long front step, hips low, both fists forward at knee height. 4 same feet, body still low, fists pulled back to belt height. 5 front knee straightening, right fist returning beside the hip, left hand letting go. Both fists always close together on one straight handle line in poses 1 to 4.
```

**Đạt khi:**

- [ ] Đặt cạnh bảng 16 dáng B7, nhận ra ngay cùng một người. Đầu cùng cỡ, thân lệch tối đa 3%.
- [ ] Đao dài như nhau ở mọi dáng. Cán đi xuyên lòng tay, ngón ôm vòng. Khi chạy và đánh, cạnh sắc quay xuống đất.
- [ ] Vác vai: sống đao tựa vai, không cắt vào cổ, mặt hay tóc.
- [ ] Tô đen vẫn phân biệt được đòn Đao với đòn Kiếm.
- [ ] GIF đứng, chạy, đánh, đổi từ đứng sang đánh rồi về đứng, tốc độ thật và ¼, ở cỡ 24%, hai hướng.

### A2: sáu hệ còn lại

Chỉ làm khi A1 đạt. **Trượng và Bút chưa có hình theo nét B7** vì không nằm trong bảy món vừa duyệt, nên vẽ hai món này trước. Ảnh 1 là hình cũ đã duyệt `v4-vu-khi-4/truong/truong.png` hoặc `v4-vu-khi-4/but/but.png` để giữ kiểu dáng. Ảnh 2 là `b7-vu-khi-story-2/so-90.png` để theo nét:

```text
Image 1 = the approved design: keep its shape, parts, materials and colors. Image 2 = line and finish reference only.
Redraw this one weapon standing straight vertical, entire weapon visible. Clean dark indigo outline #292536, clear vivid color shapes, two or three shading steps, bold silhouette that reads at 90 px. No new ornaments.
Transparent background, wide margin. No hands, person, glow, particles or text.
```

**Dáng đứng của mỗi hệ thở theo nhịp mới** trong [N2](#n2-thở-cả-người-mẫu-nam-cầm-kiếm), chủ dự án chọn ngày 30/12/2026: năm dáng, thời gian theo `b7-nhip-1/khung-tho.csv`, gồm hai thân thở ra vẽ riêng. Đao bổ sung hai thân thở ra trong cùng đợt.

| Hệ | Vẽ thêm thân | Lưu ý |
|---|---|---|
| Quạt, Bút | Đứng, đòn 5, vận công. Chạy dùng lại nếu nắm tay khớp | Quạt nắm ngay chốt, trước ngực. Bút dài 0,69 người, ngòi chúc xuống ra trước |
| Thương, Trượng | Đứng, chạy 6, đòn 5, vận công | Hai tay, cán dài hơn người nên phải có thế chạy riêng |
| Cung | Đứng, chạy 6, đòn 5, vận công | Tay **trái** cầm cung. Kéo dây tới má, mở ngón đúng lúc tên rời dây. Thay khung kéo cung thử, đang rách viền cổ áo |
| Quyền | Đứng, chạy 6, đòn 5, vận công | Không có vũ khí, hai nắm tay phải rõ |

Linh khí của từng món là lớp riêng sau và trước vũ khí, không vẽ dính vào hình. Lưu mỗi hệ một thư mục `b7-<hệ>-1/`.

## Việc B: năm hình chibi sai và 12 NPC, [#106](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/106)

Lưu ở `assets/imagegen/sheets/characters/ban-thu/chibi-30-4/roi/`, giữ tên tệp của `chibi-30-1/roi/`. Lỗi từng hình và tiêu chí nằm trong issue. 12 NPC là các tệp `npc-*.png`: vẽ lại theo tỉ lệ 3,3–3,7 đầu, giữ nghề, tuổi, áo và đồ cầm tay. Ông lão còng lưng thì đo tỉ lệ khi duỗi thẳng.

Ảnh 1 là hình cũ của người đó. Ảnh 2 là `b7-nhan-vat-4/chuan.png`:

```text
Image 1 = the character to keep: same person, age, job, costume, colors and hand-held item. Image 2 = proportion, line weight and finish reference only, do NOT copy this person's face, hair or robe.
Redraw the character of image 1 as a full-body 2D game character exactly 3.5 heads tall, three-quarter front view facing SCREEN RIGHT, both eyes visible, natural relaxed standing pose with weight on one leg. Slightly large hands, all fingers and both feet visible.
Clean dark indigo outline #292536, clear vivid color shapes, two or three soft shading steps, warm light from upper left. Not pixel art, not a 3D render.
Transparent background, wide margin. No ground, shadow, aura or text.
```

Sa Hạt và Cốt Ma là quái nên không theo tỉ lệ này, chỉ vẽ lại cho đủ chân, đủ tay. Nộp thêm một ảnh xếp cả nhóm cạnh B7 ở cỡ trong game.

## Việc C: icon, [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57)

Lưu ở `assets/imagegen/hieu-ung/ban-thu/30-icon-2/`, gộp hai bộ thành một.

1. **Script:** năm món trùng lấy bộ 32 là Thế Mệnh Phù, Tu Di Giới, Hàn Thiết Thương, Ước Thú Hoàn và Thanh Hà Tiểu Lô. Các món còn lại lấy từ cả hai bộ. Mọi icon chung một kiểu nền: hiện bộ 32 nền trong, bộ 24 nền tối, đặt cạnh nhau bị lệch.
2. **Hàn Thiết Thương vẽ từ cây đã chọn:** cả hai icon cũ đều có mũi nhiều cạnh, không giống cây thương trơn. Dùng script xoay `han-thiet-thuong-linh.png` 45° và đặt vào khung. Mũi thương phải đủ to để đọc được ở 40 px.
3. **ImageGen, ba đôi cánh:** 09 Cánh ngọc và 17 Bạch Vũ gần như giống nhau, 22 Thủy Mặc chìm vào nền tối.

| Cánh | Sửa |
|---|---|
| 09 Cánh ngọc | Lông thành **phiến ngọc lục trong**, gân vàng, ít phiến và to |
| 17 Bạch Vũ | Giữ lông trắng, thu gọn thành cánh **cụp xuống**, bỏ ngọc và tua vàng |
| 22 Thủy Mặc | Giữ nét mực loang, thêm viền sáng lam nhạt ngoài mảng đen, bỏ mảnh mây rời |

**Đạt khi:** ở 40 px, trên nền sáng và tối, che tên vẫn phân biệt được mọi món. Túi đồ và vũ khí cầm tay cùng một hình thương.

## Việc D: vẽ nét phần ngoài của bốn làng, [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56)

Làm **Sương Khẩu trước**, Claude kiểm đạt rồi mới làm Chiêu Kinh, Thiên Phong Sơn và Huyết Nham Hiệp. Chủ dự án chốt ngày 30/12/2026: "đồng ý đóng 22 việc cũ, vẽ làng Sương Khẩu trước". Lưu ở `assets/imagegen/hieu-ung/ban-thu/30-lang-net-1/suong-khau/`.

Riêng Sương Khẩu: nguồn là `30-bai-san-2/scene/3.webp`, 4992 × 2835, bằng ba lần khung 1664 × 945. Ảnh to nhưng **chỉ quảng trường là nét thật** (x 560–1120, y 300–618 theo khung), phần ngoài là ảnh nhỏ phóng lên. Vẽ xong mỗi ô thì đưa về 1680 × 954 rồi ghép theo [`ghep.cjs`](../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/net/ghep.cjs). Lớp che `scene/dao.webp` cắt lại từ tranh mới. Màu tuyết và nét phải nối được với mảng map thử G1.

Cách làm, prompt và tiêu chí theo [bản 321](lich-su/321-net-ba-vung.md#việc-cần-làm-vẽ-nét-một-mảng-cho-mỗi-vùng), khác hai điểm:

- Cắt lưới 4 × 4 theo khung 1664 × 945, mỗi ô 560 × 318, ô kề nhau chồng ít nhất 100 px gốc. Mảng trung tâm đã nét thì giữ, ô nào nằm trọn trong đó thì bỏ qua.
- Vẽ lần lượt từ trung tâm ra ngoài. Ảnh cắt của ô sau lấy từ nền **đã ghép** các ô trước, để mép khớp nhau.

Mặt đất lặp thì không chép dấu có sẵn: đá, cỏ, nước ở ô nào vẽ theo tranh của ô đó. Xong một làng thì ghép lại lớp che và cho người đi hết các mốc như bản 321.

## Việc E: nhân vật story, [bảng theo mã](../2026-12-29/nhan-vat-theo-ma.md)

Chờ việc B đạt. Vẽ **hình đứng của bốn nhân vật chính** trước: Tần Mặc, Lạc Thanh Y, Hạ Hầu Liệt, Tiêu Chiêu Nguyệt. Lưu ở `b7-story-1/`. Lấy cỡ đầu, nét và cách ghép của B7; mặt, tóc, áo, màu, tuổi và vóc dáng theo hồ sơ từng người. Bốn người đứng cạnh nhau tô đen vẫn phân biệt được. Chủ dự án xem bốn người này rồi mới vẽ những người còn lại.

## Việc F: áo có phom riêng và cánh biết vỗ

Chờ việc A2 đạt. Hai áo trong túi đồ mới chỉ khác màu. Áo mới phải vẽ lại thân ở **mọi dáng**, nên chỉ làm một áo mẫu trước. Cánh có ba dáng: khép, ngang, vỗ xuống. Phom áo do chủ dự án chọn từ ảnh phác, chưa tự vẽ đủ bộ.

## Việc G: map mẫu bãi săn Sương Khẩu, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

Chủ dự án chốt ngày 30/12/2026: "đồng ý, làm Sương Khẩu làm map mẫu trước". Bãi săn 8192×5120, làng giữ 5104×2900. Lý do và con số ở [tư vấn map](../../docs/map-rong.md). Vị trí mọi thứ lấy từ [`bo-cuc.json`](../../assets/imagegen/hieu-ung/ban-thu/30-map-rong/bo-cuc.json), xem bằng [sơ đồ](../../assets/imagegen/hieu-ung/ban-thu/30-map-rong/so-do-suong-khau.png). Hình và game dùng chung tệp này, nên không tự dời điểm; cần dời thì ghi vào bản bàn giao.

Bãi Tuyết Nguyên cũ là một mặt tuyết trơn lặp đều nên nhìn trống. Map mới phải có rừng, sông, đường mòn và chỗ cao thấp.

### G1: mảng thử 3072×3072, làm trước

Khung x 3072–6144, y 0–3072. Mảng này có đủ thứ khó: Cầu đá, sông băng, ranh giới vòng 2 và vòng 3, Vách ngắm Hàn Khẩu, Trạm gác Thương Tông, Bẫy gấu cũ, ba điểm nhỏ và sáu bãi quái. Lưu ở `assets/imagegen/hieu-ung/ban-thu/30-map-mau-1/`.

| Phần | Cần vẽ |
|---|---|
| Mặt đất | Một tranh nền liền: tuyết trắng, đường đất nâu có mép rõ, sông băng nằm giữa hai bờ đá sẫm, nền rừng thông. Cách vẽ ở bước 1 |
| Cây và đá | Ba cây thông đen (cao 1,5; 2,2; 3 lần người), hai cụm thông, hai tảng đá, một vách đá dài ghép nối được |
| Đồ nhỏ | Tám món: gốc cây, khúc gỗ, bụi khô, cọc mốc đường, xương thú, tảng băng, dấu chân, đống tuyết |
| Địa điểm | Cầu đá, Vách ngắm, Trạm gác, Bẫy gấu, Hang nhỏ, Giếng đóng băng, Dấu chân lớn |

Cách ghép:

1. **Vẽ mặt đất như một bức tranh, không trộn vân nền bằng script** (lần 1 trộn năm vân nên nhòe, sông lẫn vào đất):
   1. Script vẽ `khoi.png` 1024×1024 từ `bo-cuc.json`, bốn màu phẳng: tuyết, đường mòn, sông, dải đá hai bờ. Đường mòn rộng 200–260 px ở cỡ thật.
   2. ImageGen vẽ `tong.png` từ `khoi.png`, theo prompt tranh tổng dưới đây.
   3. Cắt `tong.png` thành 3×3 ô chồng nhau, vẽ nét từng ô từ giữa ra ngoài, ô sau cắt từ nền **đã ghép** các ô trước. Ghép theo [`ghep.cjs`](../../assets/imagegen/hieu-ung/ban-thu/30-hud-rong-2/net/ghep.cjs).
   4. Xuất **chín mảnh 1024×1024**, mép khớp nhau.
2. Vẽ sông và đường mòn trước, rồi mới đặt cây. Đường mòn nối cổng, cầu, các địa điểm. Rừng dày dần khi xa đường.
3. Cây, đá, địa điểm là hình rời, có điểm chân để xếp lớp trước sau. Không vẽ dính vào nền.
4. Mỗi bãi quái chừa khoảng trống ít nhất 700×500. Cầu và lối hẹp rộng ít nhất sáu người.
5. Ba vòng khác nhau về màu: vòng 1 sáng ấm, vòng 2 xanh thông sẫm, vòng 3 lam lạnh.
6. Đặt thử quái bằng hai hình có sẵn `30-bai-san-2/beast/quai-tuyet-lang.png` và `quai-bang-giap-te.png`, năm đến bảy con mỗi bãi, mỗi bãi một con to 1,3 lần. Chưa vẽ quái mới.

Prompt tranh tổng, ảnh 1 là `khoi.png`, ảnh 2 là `30-bai-san-2/scene/3.webp` thu còn 1664 px:

```text
Image 1 = the exact layout: keep every trail, river bend and open area in the same place. Image 2 = the approved painting style, palette and level of detail to match.
Paint image 1 as the GROUND of a snowy xianxia wilderness seen from the same high three-quarter angle as image 2. Clean pale snow with small drifts and scattered pebbles. Worn grey-brown dirt trails with clear irregular edges where snow ends and earth begins. The river is flat blue-green ice with white cracks, sunk below two continuous banks of dark slate rocks capped with snow, so it can never be mistaken for ground. Darker needle-strewn earth patches where the forest will stand. North of the river colder and bluer, south of it neutral.
Crisp edges, varied brush direction. No long parallel streaks, no wind lines, no fog, no blur, no soft color blending between surfaces.
Ground only: no trees, bridge, buildings, animals, people or text. Fill the whole square.
```

Prompt vẽ nét từng ô, ảnh 1 là ô cắt phóng lên, ảnh 2 là vùng quảng trường cắt ở cỡ thật từ `scene/3.webp`:

```text
Image 1 = the area to repaint: keep its composition, every edge and all colors exactly, up to the image border. Image 2 = target sharpness and brush detail.
Repaint image 1 at full detail: individual pebbles, cracked frozen earth, crisp snow edges, separate rocks. No new objects, no streaks, no blur.
```

Prompt hình rời, ảnh 1 là `fields/moc/tuyet-boss.png`, chỉ để theo nét và ánh sáng:

> Image 1 is only the style reference: brushwork, snow, outline, light from the upper left. One single isolated game map prop, [PROP], seen from the same three-quarter overhead angle, standing on a small irregular snow base that fades out. Bold readable silhouette, painted detail, no glow. Fully transparent background, nothing cropped. No people, animals, text or ground plane.

`[PROP]` cho địa điểm: `a wide ancient stone bridge crossing from the lower left to the upper right, worn carved railings, icicles, open walkway broad enough for six people side by side` · `a high rock lookout ledge with a weathered timber railing and one tattered signal banner` · `a small spear-sect border outpost: timber watchtower, palisade corner, spear rack, plain blue banner without symbols` · `an old rusted bear trap site with claw-scarred logs and torn rope` · `a low cave mouth in snowy rock with icicles` · `a frozen stone well with a broken bucket` · `a line of giant wolf-like footprints pressed into deep snow, flat ground decal`

**Đạt khi:**

- [ ] Thu ảnh cả mảng còn 600 px vẫn thấy rõ sông, cầu, rừng và đường. Nhìn một màn hình bất kỳ là biết đang ở vòng nào.
- [ ] Không thấy họa tiết lặp hay mép giữa chín mảnh. Đặt nền trơn chưa có cây cạnh `scene/3.webp` thì nhìn như cùng một thế giới.
- [ ] Mỗi màn hình có ít nhất ba thứ khác nhau đáng nhìn, mà vẫn đủ chỗ đánh.
- [ ] Người 24% màn hình và quái nổi rõ trên cả sáu nền. Đi sau cây thì cây mờ đi, đúng lớp trước sau.
- [ ] [Studio review](../../AGENTS.md#studio-game-review-đồ-họa) câu 6, 7, 8, 11 đạt ở 1280×720, 390×844, 844×390.
- [ ] Giao GIF 800×450: đi từ Trạm gác, qua Cầu đá, lên Vách ngắm. Kèm một ảnh toàn mảng và ba ảnh cỡ thật, mỗi vòng hoặc bờ sông một ảnh.

### G2: phần còn lại

**Chủ dự án duyệt G1 ngày 30/12/2026:** "duyệt map". Mẫu là [`30-map-mau-7/`](../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-7/toan.jpg). Vị trí lấy từ `bo-cuc.json` trong thư mục đó, vì Giếng và Hang nhỏ đã dời. Lưu ở `30-map-san-1/`, không ghi đè bản mẫu.

Làm theo ba lượt, mỗi lượt giao Claude kiểm rồi mới sang lượt sau: nền 31 mảnh, rồi 29 địa điểm và hai cổng, rồi [quái G3](#g3-quái-của-map-mẫu). Nền dùng lại cách vẽ và script của bản mẫu, mép phải khớp với chín mảnh đã duyệt.

31 mảnh còn lại, nền vòng 1, 29 địa điểm còn lại, hai cổng. Băng Tuyền Bí Cảnh chỉ lộ ra trong Hồn Triều, nên cửa hang ngày thường **bị băng bịt kín**.

### G3: quái của map mẫu

Năm loài đều có trong game hoặc truyện, không thêm loài mới: Linh Thỏ (bầy), Linh Hồ (rình), Tuyết Lang (cận chiến), Sương Ưng non (bắn xa), Băng Giáp Tê non (giáp dày). Hai con băng dùng hình có sẵn, còn ba con phải vẽ.

## Việc N: nhịp đòn và nhịp thở, [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62)

Chủ dự án đồng ý ngày 30/12/2026, sau khi đọc [báo cáo Agent Sprite Forge](../../research/agent-sprite-forge.md). Chỉ lấy kỹ thuật, **không cài skill đó**. Lưu cả hai phần ở `assets/imagegen/sheets/characters/ban-thu/b7-nhip-1/`. Phiên chính làm, không chia subagent.

### N1: nhịp đòn Đao và Kiếm, chỉ script

Đòn đang nhẹ vì khung chém dài gần bằng các khung khác. Giữ nguyên mọi hình, chỉ đổi cột `ms`:

| Đòn | Nguồn | Hiện tại (ms) | Thử (ms) |
|---|---|---|---|
| `bo` | `b7-dao-2/` | 80, 70, 75, 100, 95 | 80, 70, **40**, **140**, 90 |
| `chem` | `b7-nhan-vat-4/` | 90, 60, 50, 110, 110 | 90, 60, **40**, **120**, 110 |

Khung chém vẫn bắt đầu ở 150 ms và cả đòn vẫn 420 ms, vì game hồi đòn 450 ms. Mọi số là bội của 10 để GIF chạy đúng nhịp.

- [ ] `khung-dao.csv`, `khung-kiem.csv` chỉ khác bản nguồn ở cột `ms` của đòn đó.
- [ ] Mỗi đòn một GIF đặt nhịp cũ bên trái, nhịp mới bên phải, tốc độ thật và ¼, người cao 180 px, nền map. Cả hai bên lặp đứng → đánh → đứng cùng lúc.
- [ ] Đọc lại thời lượng từng khung trong GIF đã xuất: khớp bảng trên, không bị gộp khung.

**Đã chốt ngày 30/12/2026:** chủ dự án chọn nhịp mới cho cả Đao và Kiếm. Từ nay ghép đòn `bo` của Đao theo `b7-nhip-1/khung-dao.csv`, đòn `chem` của Kiếm theo `b7-nhip-1/khung-kiem.csv`. Giữ nguyên bảng cũ trong `b7-dao-2/` và `b7-nhan-vat-4/` để đối chiếu. Lựa chọn này chưa áp cho nữ và sáu hệ còn lại, cũng chưa phải lệnh "merge V4".

### N2: thở cả người, mẫu nam cầm Kiếm

`dung-0` đến `dung-2` là một hình được script kéo giãn phần thân trên, nên hông và gối đứng im, lên và xuống đi cùng một đường. Giữ ba hình đó làm nhịp hít vào, **vẽ thêm hai thân thở ra**, rồi chạy vòng 0-1-2-3-4:

| Dáng | ms | Đầu so với `dung-0`, ở cỡ 520 | Thân |
|---|---:|---|---|
| 0, 1, 2 | 300, 350, 350 | 0, cao hơn 8, cao hơn 15 | Có sẵn |
| 3 | 350 | cao hơn khoảng 4 | **Vẽ mới:** vai hạ, ngực xẹp, gối bắt đầu chùng |
| 4 | 450 | thấp hơn khoảng 8 | **Vẽ mới:** thấp nhất, hông hạ 6–8 px, hai gối chùng, hai tay hạ theo |

Đầu, đuôi tóc, Kiếm và ngón tay dùng lại mảnh có sẵn, đặt theo điểm nắm mới. Đuôi tóc trễ sau đầu một dáng. Ảnh 1 là `b7-nhan-vat-4/dung.png`, ảnh 2 là `b7-nhan-vat-4/chuan.png`:

```text
Image 1 = the finished body: copy its costume, pattern shapes, colors, line weight, light and proportions exactly. Image 2 = the same character complete, for identity only.
Draw 2 bodies of image 1 in one row, equal scale, wide empty gap, one common ground line, three-quarter view facing SCREEN RIGHT. They are the breathing-out half of a calm standing idle, so both differ from image 1 only slightly.
Body 1: shoulders dropped, chest flatter, knees just starting to soften. Body 2: lowest point of the breath, hips lowered a little, both knees softly bent, both arms and sleeves settled slightly lower.
In both bodies the two boots stay in exactly the same place, angle and size as image 1, the near hand stays the same closed fist, and the hem and sash keep the same folds and the same embroidery, only lowered with the hips.
Each body is ONE continuous drawing: neck, torso, both arms, both legs, boots and robe. NO head, NO hair, NO weapon. Transparent background. No ground, shadow, motion lines or text.
```

Một thân hỏng thì sửa riêng thân đó và đính kèm cả dáng liền trước, liền sau. Tối đa hai lượt.

- [ ] Hai bàn chân lệch tối đa 2 px qua cả năm dáng. Đầu cùng một hình, không đổi cỡ.
- [ ] Ở 90 px, tốc độ thật, thấy ngay gối và hông cùng thở. Không giống đang ngồi xổm hay nhún nhảy.
- [ ] Hoa văn mây, màu áo và nếp gấu không nhấp nháy giữa dáng 2 và 3, dáng 4 và 0.
- [ ] GIF thở cũ bên trái, thở mới bên phải, 90 và 180 px, tốc độ thật và ¼, hai hướng.
- [ ] `khung-tho.csv` đủ năm dòng `dung` theo cột của `b7-nhan-vat-4/khung.csv`.

Hai lượt vẫn nhấp nháy thì dừng, giữ nhịp thở cũ và ghi rõ chỗ hỏng.

**Đã chốt ngày 30/12/2026:** chủ dự án chọn nhịp thở mới. Từ nay nam đứng theo `b7-nhip-1/khung-tho.csv`, và áp cho các hệ ở [A2](#a2-sáu-hệ-còn-lại). Nữ chưa làm. Vẫn không ghi đè `b7-nhan-vat-4/`, `b7-dao-2/`, và chưa phải lệnh "merge V4".

## Việc O: Bách Mạch Quy Nguyên là chiêu hồi máu đồng đội, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Chủ dự án nhắn ngày 30/12/2026: "Kiểm tra lại bộ skills bách mạch quy nguyên là buff máu đồng đội không thi triển trên quái". [Ảnh đỉnh hiện tại](../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-6/dinh-truong.jpg) sai ở mục tiêu: boss đứng giữa sen, trong vòng đỏ, không có đồng đội nào. Claude đã bỏ sót lỗi này khi chấm đạt các bản trước. Hình sen, rễ, kim và người cầm trượng **giữ nguyên**.

Chỉ dùng script, lưu ở `assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-7/`:

- Bỏ boss và vòng đỏ ở cả ảnh ngang lẫn dọc. Thay bằng hai đồng đội, là hai nhân vật đã có hình và cầm vũ khí khác nhau, cùng cỡ với người tung chiêu.
- Mỗi đồng đội và người tung chiêu có một nhánh rễ ngọc chạy tới chân, vài kim châm bay về phía họ, một vòng ngọc mảnh dưới chân. Không dùng màu đỏ.
- Số hồi máu màu xanh ngọc, có dấu cộng, bay lên từ từng người. Không có số sát thương.
- Khi làm chuyển động: sen nở, ánh ngọc chạy theo rễ tới từng người, rồi họ đứng thẳng dậy. Không có nhịp trúng đòn, không rung màn hình, không ai giật lùi. Nếu có quái trong cảnh thì chiêu không chạm vào nó.

- [ ] Che tên chiêu, nhìn ảnh ngang và dọc đều hiểu là đang cứu đồng đội.
- [ ] Mặt cả ba người không bị cánh sen, rễ hay kim che.
- [ ] Bảy tuyệt kỹ còn lại giống bản 6 từng byte.

## Việc P: chuyển động bảy tuyệt kỹ và màn dọc gọn, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Chủ dự án chốt ngày 30/12/2026: "duyệt hướng tám tuyệt kỹ, màn dọc chỉ giữ vật chính". Đây là duyệt **hướng vẽ**, chưa duyệt chuyển động, chưa phải lệnh "merge V4".

Lưu ở `assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-8/`. Chép lớp hình từ `30-tuyet-ky-6/`, riêng Trượng lấy từ `30-tuyet-ky-7/` của [việc O](#việc-o-bách-mạch-quy-nguyên-là-chiêu-hồi-máu-đồng-đội-110). Các lớp cần dùng đã có, chủ yếu làm bằng script. Chỉ dùng ImageGen khi thiếu hẳn một lớp, và ghi rõ là lớp nào.

### P1: màn dọc 390×844, làm trước

| Chiêu | Giữ | Bỏ |
|---|---|---|
| Kiếm | Một kiếm lớn rơi từ trên xuống, mũi chạm đất ngay trước boss, không đè lên mặt boss. Vết nứt lam dưới đất | 12 kiếm nhỏ |
| Quyền | Cánh tay phải và nắm đấm, đấm chéo từ mép trên trái xuống ngực boss. Cánh tay liền từ mép màn hình tới nắm đấm | Đầu, thân, vai trái, cẳng tay trái |
| Cung | Bản lần 4 trong `30-tuyet-ky-4/co/`: tên nằm sau boss, đầu tên ló ra mép phải | Tên lớn che boss của lần 5 |

Năm chiêu còn lại giữ nguyên bố cục dọc. Màn ngang giữ đủ 13 kiếm và 7 mảnh đá.

- [ ] Vật chính vẫn cao từ 60% màn hình. Quyền đo từ mép trên tới nắm đấm. Mặt người, mặt boss và vòng đỏ không bị che.
- [ ] Hình giữ tỉ lệ gốc, lệch tối đa 5%.
- [ ] Nộp `ba-doc.jpg`: ba chiêu, bản cũ và bản mới cạnh nhau.

### P2: chuyển động

Theo [luật dàn dựng và năm nhịp](lich-su/332-tuyet-ky-wow.md#luật-dàn-dựng-chung), tổng khoảng 2,6 giây. Mẫu nhịp là [GIF Kiếm](../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-5/kiem-nhe.gif). Kiếm bản ngang giữ nguyên.

| Đợt | Chiêu | Dựng, 0,45–1,25 giây | Đánh, từ 1,40 giây | Dư âm |
|---:|---|---|---|---|
| 1 | Đao | Trăng máu dâng lên từ sau chân trời, người bật nhảy lên trước trăng | Một nhát dọc, hai nửa trăng trượt lệch nhau | Dải máu chảy ngược về lưỡi đao, vì chiêu này hút máu |
| 1 | Quyền | Bảy mảnh đá trồi lên, ghép lần lượt thành thần tướng | Người và thần tướng đấm cùng nhịp | Thần tướng vỡ lại bảy mảnh rồi sụp, đất lõm |
| 1 | Thương | Rồng cuộn rồi duỗi, dùng đủ `rong-1` đến `rong-5` | Rồng há miệng, mũi thương xuyên ngực boss | Rãnh dài, vảy tím rơi |
| 2 | Cung | Cung lớn kéo căng cùng nhịp tay người | Tên xuyên màn hình, **0,2 giây sau** đường tên mới nổ và boss mới giật | Rãnh gió, mây khép lại |
| 2 | Quạt | Hồ lan ra, trăng hiện, dây đàn căng từng sợi | Quạt khép, các dây đứt cùng lúc, sóng âm chạy theo mặt nước tới boss | Cánh hoa bay lên, hồ rút |
| 2, sau khi chủ dự án chọn ở [việc Q](#việc-q-thử-nét-thuỷ-mặc-trên-bút-và-thương-110) | Bút | Nét mực dựng núi và tám cổng, xích căng dần | Tám cổng đóng sập cùng lúc, đổi `cong-mo` sang `cong-dong`. Cảnh thành đen trắng 0,2 giây | Mực loang rồi khô, xích rơi |
| 3 | Trượng | Chờ việc O đạt, theo mục chuyển động của việc O | Không đánh ai, không đứng hình, không rung | Cỏ và hoa mọc |

Mỗi chiêu độc lập: mỗi đợt chia tối đa ba agent, mỗi agent chỉ ghi vào thư mục của chiêu đó. **Xong đợt 1 thì giao Claude kiểm** rồi mới làm đợt 2.

Nhớ sửa hai chỗ đã ghi từ trước: mép chém của Đao còn gợn, và vệt mờ dưới chân boss.

- [ ] Vật chính hiện ra bằng cách dâng, ghép, kéo hoặc lan. Không hiện bằng mờ dần, không trượt một hình cứng.
- [ ] Nhịp nín 0,15 giây nhìn ra được ở tốc độ thật. Đứng hình 90 ms lúc chạm.
- [ ] Khung đỉnh trùng bố cục ảnh ngang đã duyệt hướng, độ phủ thấp hơn tối đa 3 điểm.
- [ ] Người không trượt chân, tay luôn nắm đúng vũ khí. Mặt boss, vòng đỏ và thanh chiêu không bị che ở mọi khung.
- [ ] Boss chỉ sáng viền và giật lùi, không hóa trắng. Không chớp quá ba lần một giây.
- [ ] Mỗi chiêu một GIF 640×360 tốc độ thật rồi chậm ¼, một GIF dọc 270×584 tốc độ thật. Mỗi GIF dưới 15 MB, đọc lại thời lượng từng khung thấy đúng nhịp.
- [ ] Nộp một ảnh năm nhịp cho mỗi chiêu, hai hướng.

Không ghi đè `30-tuyet-ky-1/` đến `30-tuyet-ky-7/`.

## Việc Q: thử nét thuỷ mặc trên Bút và Thương, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Chủ dự án chốt ngày 30/12/2026: "ok theo đề xuất". Đề xuất là dùng mực làm **chất liệu** cho nét chém, khói và lúc tan chiêu. Hướng tám tuyệt kỹ đã duyệt vẫn giữ. Việc này chỉ thử **hai ảnh tĩnh**, chưa làm chuyển động, chưa áp cho hệ khác.

Vì sao: Kiếm, Đao, Quyền, Cung, Thương đang dùng chung một chùm tia thẳng, chỉ khác màu. Núi của Bút trông như pha lê, cổng như gỗ chạm, dù prompt cũ đã ghi "ink wash". Lần này phải tả bằng số nét cọ, và bỏ các từ gợi chi tiết như facets, hinges, tiles.

Lưu ở `assets/imagegen/hieu-ung/ban-thu/30-muc-1/`, `but/` và `thuong/`. Chép lớp hình từ `30-tuyet-ky-9/`. Bố cục mốc là `dinh-but.jpg` và `dinh-thuong.jpg` trong đó.

| Chiêu | Giữ nguyên | Đổi |
|---|---|---|
| Bút, mực hoàn toàn | Người, boss, vòng đỏ, ổ khóa, xích, `vet-muc.png`, vị trí và cỡ tám cổng | Vẽ lại núi và cổng bằng nét cọ. Chân núi, chân cổng loang vào nền, không có mép cắt |
| Thương, mực là phụ | Người, rồng, rãnh đất, boss, vòng đỏ | Bỏ hết tia thẳng. Thay bằng một nét cọ khô dài chạy theo thân rồng, nằm **sau** rồng, và năm đến bảy vệt mực văng tới trước từ mũi thương, dài ngắn khác nhau |

### Luật màu và nét

- Tỉ lệ khởi điểm, tính trên phần hiệu ứng: Bút khoảng 80% mực, còn lại là tím và lõi sáng. Riêng các lớp mực của Thương khoảng 60% mực, 30% tím, 10% lõi sáng. Đây là số để thử, đẹp hơn ở tỉ lệ khác thì ghi lại tỉ lệ đó.
- Mực `#16161C`. Mỗi nét có mép sáng tím nhạt nằm **trong** hình, để không chìm vào nền tối.
- Đầu nét đặc và ướt, đuôi xơ thành sợi khô. Khói tối có mép loang, không phải mép mờ đều.
- Không dấu triện đỏ, vì đỏ là màu báo đòn của boss. Không chữ đọc được, không vòng tròn, không đốm sao.

### Prompt

Núi, ảnh 1 là `but/vet-muc.png`:

```text
Image 1 = the ink to match: same black-indigo body, same dry-brush lilac edge.
Paint ONE group of three steep mountain peaks in traditional Chinese ink wash, as if painted in a few seconds: each peak is only 4 to 6 broad brush strokes. Wet black-indigo ink pooled along one side of each ridge, streaky dry brush (fei bai) on the other side, large areas left empty. The foot of the mountains bleeds and fades into nothing with soft irregular ink blooms.
A thin pale lilac light along the inside of the top edges only. Flat painted ink, not rock, not crystal, no 3D shading, no texture detail.
Isolated, fully transparent background, wide margin. No sky, ground, trees, buildings, people, seal, circle or text.
```

Cổng đóng, ảnh 1 là `but/vet-muc.png`, ảnh 2 là `but/cong-dong.png`:

```text
Image 1 = the ink to match. Image 2 = shape and camera angle only: keep the tall gate silhouette, curved roof and closed double door, ignore its material and carving.
Paint this gate with about 15 bold calligraphy brush strokes: two thick vertical strokes for the pillars, three or four sweeping strokes with flicked-up ends for the roof, a dark wet wash for the two doors with one bright vertical gap between them, two simple ring handles. Dry-brush streaks at the ends of the strokes, ink dripping and bleeding away at the base.
Heavy and imposing, readable as a gate when very small. Thin pale lilac light inside the upper edges. No wood grain, carving, metal plates, individual roof tiles or 3D shading.
Isolated, fully transparent background, wide margin. No mountain, ground, chain, lock, person, seal, circle or text.
```

Cổng mở: sửa từ ảnh cổng đóng vừa vẽ, cùng nét, hai cánh hé, trong khe là ánh tím. Chỉ làm khi cổng đóng đã đạt, để dành cho chuyển động.

Hai lớp mực của Thương, ảnh 1 là `but/vet-muc.png`, mỗi lớp một lượt:

```text
Image 1 = the ink to match, slightly more vivid violet.
Layer A: ONE very long calligraphy brush stroke sweeping from the upper left down to the right in a single S curve, thick and wet at the right end, breaking into long dry-brush streaks toward the left. Fast, one breath, one direction.
Layer B: a burst of 5 to 7 separate ink splashes thrown forward to the RIGHT from one point at the left edge, very uneven lengths and thickness, slightly curved, each with a wet round head and a torn dry tail, plus about ten small elongated droplets flying the same way.
Black-indigo ink body, violet in the thinner parts, a thin bright core only near the origin.
Isolated, fully transparent background, wide margin. No straight light rays, radial lines, dragon, spear, person, ground, smoke, circle or text.
```

### Tiêu chí

- [ ] Mỗi chiêu nộp ảnh 1280×720 và 390×844, hai hướng, trên nền tuyết và nham. Thêm `so.jpg`: bản 9 và bản mực cạnh nhau, cùng cỡ.
- [ ] Bút: che tên vẫn nhận ra tám cổng, núi và cổng nhìn là nét cọ chứ không phải đá, gỗ. Cổng vẫn cao 1,6 lần người.
- [ ] Thương: không còn tia thẳng nào. Rồng vẫn là vật nổi nhất, mực không cắt ngang mặt rồng.
- [ ] Mặt người, mặt boss, vòng đỏ và thanh chiêu không bị che. Đổi sang đen trắng vẫn tách được mực khỏi nền tối.
- [ ] Thu còn 640×360 vẫn thấy đầu nét đặc, đuôi nét xơ.
- [ ] Người, rồng, boss, ổ khóa, xích giống bản 9 từng byte. Ghi prompt đã dùng vào `prompt.txt`.

**Đã chốt ngày 30/12/2026:** Thương dùng nét mực. Bút chờ sửa màu cổng rồi mới hỏi.

**Đổi ngày 31/12/2026:** [bỏ VFX thủy mặc ở mọi chiêu](../2026-12-31/chu-du-an-quyet.md#bỏ-thủy-mặc). Việc Q và nét mực đã chốt ở trên không còn hiệu lực, Bút dùng bản 9 tím.

Mỗi lớp vẽ lại tối đa hai lượt. Claude kiểm xong thì đưa chủ dự án chọn bản cũ hay bản mực cho **từng chiêu**. Chưa có câu trả lời thì chưa làm chuyển động của Bút và chưa đưa mực vào hệ khác.

## Đã dừng

Chủ dự án nhắn ngày 30/12/2026: "đồng ý đóng 22 việc cũ". Các việc kiểm hình B5, chiêu trước VFX III và phase 4 đến 12 không làm tiếp, giữ nguyên mọi tệp. Danh sách ở [đồ họa còn thiếu](do-hoa-con-thieu.md#đã-đóng-22-dòng-việc-cũ).

Chủ dự án nhắn ngày 30/12/2026: "đồng ý dừng ba việc tỉ lệ cũ". Không vẽ tiếp ba việc này, giữ nguyên hình để tham khảo:

- Ba áo B6, mỗi áo tám thế cầm, [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91), [#98](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/98).
- Đổi Bút, cỡ vũ khí của B5 và V4, tóc và giày của hai áo B6, [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91).
- Phase 3: nam B5 đi trái, xuống, lên, [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Người mới dùng một góc cho mọi hướng nên không cần bộ này.

## Quy định chung

- Theo [cách vẽ nhân vật và trang bị](../../AGENTS.md#cách-vẽ-nhân-vật-và-trang-bị) và [Studio review](../../AGENTS.md#studio-game-review-đồ-họa).
- Mỗi lỗi vẽ lại tối đa hai lượt, chưa đạt thì giao lại kèm lỗi.
- Kết quả cho chủ dự án xem phải là GIF hoặc ảnh, không phải HTML.
- Không ghi đè các bản đã duyệt trong [duyet.md](../duyet.md), `30-tuyet-ky-1/` và [danh sách bản 327](lich-su/327-moc-ba-bai.md#không-được-ghi-đè).
