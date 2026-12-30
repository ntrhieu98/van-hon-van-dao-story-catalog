# Làm lại tám tuyệt kỹ cho thật đặc biệt · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án xem [tám tuyệt kỹ](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-1/tam-chieu.gif) và nhắn: "8 tuyệt skill kỹ chưa đủ wow, làm nó trông đặc biệt hơn đi". Áp dụng cho cả tám, kể cả Bách Mạch, Xuyên Vân và Vọng Nguyệt đã duyệt trước đó. Việc của [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110). [Bản kiểm trước](331-kiem-tuyet-ky-1.md).

Chủ dự án nhắn tiếp: tham khảo Thế Giới Hoàn Mỹ, Tiên Nghịch, Mục Thần Ký, Già Thiên, Phàm Nhân Tu Tiên, Thôn Phệ Tinh Không. Đọc [phần rút ra từ phim](../../../docs/vfx-tham-khao-phim.md) trước khi vẽ. Chỉ học cách dàn cảnh: **không dùng ảnh phim làm ảnh đính kèm, không vẽ lại hình riêng của phim.**

**Lượt này làm hai phần rồi dừng:** một GIF hoàn chỉnh của Kiếm, và bảy ảnh tĩnh ở khoảnh khắc đỉnh của bảy chiêu kia. Chủ dự án chọn hướng qua ảnh tĩnh trước, để khỏi làm chuyển động bảy chiêu rồi bỏ.

## Vì sao chưa đủ wow

Claude đã xem từng khung. Kỹ thuật đạt: đúng 13 kiếm, 7 đá, 8 cổng, không đốm sao. Lỗi nằm ở dàn dựng:

| Lỗi | Thấy ở đâu |
|---|---|
| **Cùng một khuôn.** Vòng elip dưới đất, vật xếp quanh vòng, chỉ đổi màu và đồ vật | Kiếm, Đao, Trượng, Quyền, Quạt, Bút |
| **Vật chính nhỏ.** Cổng thành và tấm đá chỉ cỡ một người | Quyền, Bút, Kiếm |
| **Người không ra chiêu.** Ngồi thiền nhỏ xíu, tay không, giữa vòng tròn | Kiếm, Quyền, Bút, Trượng, Quạt |
| **Không có cao trào.** Kiếm bay lẻ từng thanh rồi hết. "Quy Nhất" mà đá lại văng ra, không có gì hợp làm một. Rồng là một hình cứng trượt ngang | Kiếm 1,25 giây; Quyền 1,41 giây; Thương 0,43–0,92 giây |
| **Không có dư âm.** Đánh xong là mặt đất sạch trơn | Cả tám, từ 1,57 giây |
| **Mục tiêu hóa trắng toàn thân,** trái luật không chớp trắng | Kiếm 1,25; Đao 0,92; Quyền 1,08–1,25; Thương 0,92; Bút 1,08 giây |
| **Ổ khóa che mặt trước boss** | Bút 0,92–1,25 giây |

## Luật dàn dựng chung

1. **Mỗi chiêu một không gian riêng,** xem cột "Trục" bên dưới. Bỏ vòng tròn dưới đất ở cả tám chiêu, kể cả Bút. Tô đen tám khung đỉnh vẫn phải phân biệt được.
2. **To hẳn lên:** vật chính cao từ 60% màn hình, ít nhất 2,5 lần người, được tràn mép màn hình. Người cao 24%, đây là mặc định.
3. **Chiêu có chất liệu:** đá, máu, nước, mực, ngọc, mây có khối và sức nặng, bên trong có mạch sáng. Không dùng vòng sáng hay tia sáng thay cho vật.
4. **Trời đất đổi theo chiêu:** nền tối hẳn, chỉ còn 30–40% độ sáng, tối nhất ở mép; cả cảnh ngả về một màu chủ đạo. Người, mục tiêu và vòng đỏ của boss giữ nguyên độ sáng.
5. **Người là chủ chiêu:** mỗi chiêu một thế riêng, tay cầm đúng vũ khí, mắt nhìn hướng đánh. Vẽ thân liền theo mẫu B7, có viền sáng màu chiêu để tách khỏi nền.
6. **Năm nhịp,** tổng khoảng 2,6 giây:

| Nhịp | Giây | Có gì |
|---|---|---|
| Lấy thế | 0–0,45 | Nền tối dần còn 30–40%, khung hình tiến gần người 1,0 → 1,12 |
| Dựng | 0,45–1,25 | Vật khổng lồ hiện ra theo trục riêng, không hiện bằng mờ dần |
| Nín | 1,25–1,40 | Mọi thứ đứng im, tuyết và tóc cũng dừng. Nhịp này làm cú sau mạnh hơn |
| Đánh | 1,40–1,90 | Đứng hình 90 ms lúc chạm, rung tối đa 10 px trong 0,25 giây, khung hình lùi ra 0,94 |
| Dư âm | 1,90–2,60 | Nền sáng lại, dấu trên mặt đất ở thêm khoảng 1,5 giây |

   Riêng Trượng là chiêu hồi máu: không đứng hình, không rung.
7. **Ba lớp sáng:** màu đậm làm nền, màu chính, lõi sáng mảnh. Vùng gần trắng tối đa 6% màn hình. Mục tiêu trúng đòn chỉ sáng **viền** và giật lùi 3–6 px, không hóa trắng.
8. **Không che:** mặt người, mặt boss, vòng đỏ của boss, thanh chiêu. Không chớp quá ba lần một giây.
9. Không đốm sao trắng, không sương trắng phủ, không chữ đọc được.

## Tám chiêu

| Chiêu | Trục | Thế của người | Khoảnh khắc đỉnh | Dư âm |
|---|---|---|---|---|
| **Kiếm · Thập Tam Kiếm Ảnh** | Từ trời đâm xuống | Một tay chỉ kiếm lên trời, rồi vung xuống | 12 kiếm cắm thành lồng quanh mục tiêu. Nín. Mây trên cao tách ra một khe sáng, **thanh thứ 13 cao 75% màn hình** rơi qua khe đó xuống giữa | 12 kiếm còn cắm, vỡ lần lượt theo vòng; một khe sáng lam trên đất. Người quay lưng thu kiếm |
| **Đao · Huyết Nguyệt Đương Không** | Xẻ đôi màn hình | Nhảy lên, hai tay giơ đao, tô tối trước mặt trăng | Trăng máu cao 70% màn hình, vết nứt trên trăng chảy máu đặc. Một nhát dọc **chém đôi cả trăng lẫn nền trời**, hai nửa trượt lệch nhau | Vết nứt dài trên đất rỉ ánh đỏ; dải máu chảy ngược về lưỡi đao, vì chiêu này hút máu |
| **Trượng · Bách Mạch Quy Nguyên** | Mọc từ đất lên | Chống trượng, tay kia nâng lên | Đất nứt, mạch ngọc lọt lên theo khe rồi lan như rễ cây tới từng đồng đội, trăm kim châm bay về, **một đóa sen ngọc cao 65% màn hình** nở sau lưng rồi tỏa một vòng | Cỏ và hoa mọc quanh chân, kể cả trên tuyết |
| **Quyền · Thất Thủ Quy Nhất** | Gom vào rồi dập | Hạ tấn, thu nắm đấm về hông rồi đấm | Đúng 7 tấm đá trồi lên, ghép thành **thần tướng đá nửa thân cao 75% màn hình** sau lưng người: đầu, ngực, hai vai, hai cẳng tay, nắm đấm phải. Người đấm, thần tướng đấm cùng nhịp | Hố lõm, vành đá nhô; thần tướng vỡ lại thành 7 mảnh rồi sụp |
| **Cung · Xuyên Vân Thần Tiễn** | Một đường ngang suốt màn hình | Kéo căng dây tới má, chân trước vững | **Cây cung ánh sáng cao 85% màn hình** dựng sau lưng, kéo cùng nhịp tay. Nín. Tên xuyên từ mép này sang mép kia, mây tuyết bị rẽ đôi; **0,2 giây sau** cả đường tên mới nổ, mục tiêu lúc đó mới giật lùi | Rãnh gió trên tuyết, khe mây hở dần khép lại |
| **Quạt · Vọng Nguyệt** | Trên và dưới soi nhau | Xoay nửa người, quạt mở trước ngực | Mặt đất thành **mặt hồ đêm**, trăng lưỡi liềm bạc trên cao và bóng trăng dưới nước. Dây đàn ánh sáng căng giữa hai vầng trăng, quạt khép thì đứt cùng lúc | Cánh hoa bay ngược từ mặt hồ lên trời, sóng lan ra, hồ rút dần |
| **Thương · Phá Quân Nhất Kích** | Xuyên từ xa tới | Thân rạp, hai tay đâm thương, áo bạt về sau | **Rồng dài hơn cả màn hình** lao từ mép sau, uốn hai nhịp, há miệng ôm mũi thương. Rồng cần ít nhất 5 dáng, không trượt một hình | Rãnh cày dài trên đất, vảy rồng tím rơi |
| **Bút · Bát Môn Kim Tỏa** | Bức tranh mực khép từ tám phía | Vung bút dài thành một nét lớn trên không | Nét mực đổ xuống thành núi non thủy mặc quanh mục tiêu, 8 cổng **mỗi cổng cao 1,6 lần người** mọc trên núi mực, xích căng. Nín. Tám cổng đóng sập cùng lúc, cảnh thành tranh thủy mặc đen trắng 0,2 giây rồi có màu lại | Vệt mực loang rồi khô, vài mắt xích rơi. Ổ khóa treo **trên đầu** boss |

Trăng của Đao đỏ, tròn, bị chém. Trăng của Quạt bạc, lưỡi liềm, nguyên vẹn. Rồng của Thương khác rồng của Phong Hồi như bản trước.

## Việc 1: Kiếm, chuyển động hoàn chỉnh

Phiên chính tự làm. Người B7 đã có kiếm nên không phải chờ gì. Vẽ thêm ba thân: chỉ kiếm lên trời, vung kiếm xuống, quay lưng thu kiếm. Theo [cách vẽ nhân vật](../../../AGENTS.md#cách-vẽ-nhân-vật-và-trang-bị), lưu kèm `khung.csv`.

## Việc 2: bảy ảnh đỉnh

Chia cho `ve_hinh`, mỗi agent một chiêu, tối đa ba agent. Mỗi ảnh 1280×720, ghép từ người, vật chính, lớp trước và nền thật của `30-bai-san-2`, có mục tiêu và thanh chiêu, để thấy đúng như trong game. Lưu các lớp rời để làm chuyển động ở lượt sau.

Thế người vẽ ở đây dùng lại cho việc A2, nên cầm đúng vũ khí. Trượng và Bút chưa có hình nét B7: vẽ hai món này trước theo [prompt ở A2](../viec-sau-duyet.md#a2-sáu-hệ-còn-lại).

## Ảnh đính kèm và prompt

Ảnh 1: `art.png` cũ của chiêu, chỉ lấy ý tưởng và màu. Ảnh 2: [sáu chiêu đã duyệt](../../../assets/imagegen/hieu-ung/ban-thu/moi-duyet-30/sau-chieu.jpg), lấy nét. Vẽ thế người thì ảnh 1 là [`chuan.png`](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-4/chuan.png), và dùng prompt B7.

Phần chung cho vật chính, đặt sau phần riêng:

> Image 1 gives only the idea and hue, do not copy its layout or its small scale. Image 2 is the approved brushwork. One colossal original xianxia ultimate-ability sprite, painted 2.5D look, monumental scale, strong diagonal or vertical force, one unmistakable silhouette when filled black. The object is made of a real heavy material with volume and light glowing from inside its cracks, never a flat glow. Crisp tapered brush edges, dark same-hue underpainting, saturated mid tones, one narrow bright core. Transparent RGBA background, nothing cropped unless stated. No humans, no ground disc, no magic circle, no text, no white star sparkles, no broad bloom, no haze.

| Chiêu | Vật cần vẽ, viết vào đầu prompt |
|---|---|
| Kiếm | `One gigantic ancient jian falling straight down, point at the bottom, seen from slightly below, carved guard, deep sapphire body with a thin pale core, torn wind ribbons streaming upward from the guard.` Thêm một kiếm nhỏ cùng kiểu, xếp đúng 12 thanh bằng script |
| Đao | `A colossal blood moon, dark crimson with visible scars, already cut in two along one clean vertical line, the right half slipped lower than the left, molten gold only along the cut faces, torn red flame peeling off the outer rims.` |
| Trượng | `A colossal jade lotus rising from below, front petals open and low, tall back petals like a throne, glowing vein lines running through every petal, long root-like meridians flowing from its base.` Kim châm là sprite riêng |
| Quyền | `A colossal half-body stone guardian, waist up, original calm mask-like face, throwing a straight right punch to the RIGHT, assembled from exactly seven massive amber rock pieces: head, chest, two shoulders, two forearms, one right fist. Clearly visible gaps between the seven pieces with molten light inside, correct four fingers and thumb.` Vẽ thêm bảy mảnh rời để ghép dần. Thần tướng đứng **sau** người, trong hơn người một chút |
| Cung | `A colossal upright longbow made of amber and gold light, fully drawn toward the LEFT with its string bent, engraved limbs like phoenix wings, no arrow, hollow centre so a character fits in front.` Tên là sprite riêng, dài |
| Quạt | `A tall slender silver crescent moon with hanging silk ribbons and a few pink petals, calm and cold, faint teal rim.` Mặt hồ và bóng trăng làm bằng script; dây đàn là lớp riêng |
| Thương | `Animation sheet, exactly five poses of the SAME long violet spirit dragon charging to the RIGHT: coiled back, stretching, first wave of the body, second wave, jaws wide open biting forward. Same head, same length, same scale in every pose, full body with tail.` |
| Bút | `One tall ancient Chinese gate tower made of dark violet ink strokes, heavy double doors slightly open, seen at a three-quarter angle, gold hinges, dripping ink at the base.` Thêm hình cổng đã đóng cùng khung, ba ngọn núi mực rời; ổ khóa và mắt xích là sprite riêng |

## Nơi lưu và cần giao

Lưu ở `assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-2/`, chép từ `30-tuyet-ky-1`. Mỗi chiêu một thư mục, có `prompt.txt` ghi prompt thật đã dùng.

- `kiem.gif` 800×450: tốc độ thật rồi chậm ¼, nền tuyết và đất đỏ.
- `dinh-<chiêu>.jpg` 1280×720 cho cả tám.
- `tam-dinh.jpg`: tám ảnh đỉnh cạnh nhau, có tên. Đây là ảnh chủ dự án chọn.
- `to-den.jpg`: tám khung đỉnh tô đen, không tên.

## Tiêu chí hoàn thành

- [ ] Nhìn `to-den.jpg`, tám chiêu khác hẳn nhau, không chiêu nào là vòng tròn có vật xếp quanh.
- [ ] Vật chính cao từ 60% màn hình. Riêng Bút đo từng cổng, cao từ 1,6 lần người. Riêng Thương đo chiều dài, rộng hơn màn hình.
- [ ] Người có thế ra chiêu riêng, cầm đúng vũ khí, mặt thấy rõ, đúng gương mặt và áo B7.
- [ ] Đúng 13 kiếm (12 và 1), 7 tấm đá, 8 cổng.
- [ ] Kiếm có đủ năm nhịp. Xem tốc độ thật vẫn nhận ra nhịp nín và cú rơi. Dấu trên đất còn sau 2,6 giây.
- [ ] Đặt cạnh bản cũ: nền tối hẳn, cảnh ngả một màu, vật chính có khối. Người vẫn nhìn ra ngay.
- [ ] Mục tiêu không hóa trắng. Vòng đỏ của boss vẫn thấy.
- [ ] [Studio review](../../../AGENTS.md#studio-game-review-đồ-họa) câu 2, 4, 7, 8, 10, 11 đạt ở 1280×720, 390×844 và 844×390, hai hướng.

Xong thì giao Claude kiểm, ghi rõ phần chưa kiểm. Chưa làm chuyển động bảy chiêu kia, chưa làm đợt 2–4.

## Việc sẵn sàng khác

Làm sau hai việc trên, theo thứ tự này. Hết lượt thì giao phần đã xong, việc còn lại giữ `Sẵn sàng`:

1. [A1: Đao trong tay người mới](../viec-sau-duyet.md#a1-đao-làm-mẫu)
2. [B: năm hình chibi sai và 12 NPC](../viec-sau-duyet.md#việc-b-năm-hình-chibi-sai-và-12-npc-106)
3. [C: icon](../viec-sau-duyet.md#việc-c-icon-57)

Việc D, làng Chiêu Kinh, **tạm dừng** chờ chủ dự án chốt [cỡ map mới](../../../docs/map-rong.md).

## Không được ghi đè

`30-tuyet-ky-1/` và [danh sách bản 330](330-vfx-iii-tuyet-ky.md#không-được-ghi-đè). Chưa có lệnh "merge V4": không thay bộ đang dùng, không đưa hình lên repo.
