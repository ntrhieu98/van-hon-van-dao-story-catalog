# Áo vải đi phải tám khung, thử với Kiếm · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 278](278-codex-kiem-vien-tay-va-bach-mach.md): cả ba phần đạt, không còn gì phải sửa. Vì vậy việc [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) được mở: **vẽ nam mặc Áo vải đi sang phải, tám khung, có tay nắm Kiếm.** Trong game, nam mặc Áo vải hễ bước đi là đổi thành áo trắng của B5 và xòe tay thay vì nắm vũ khí.

Đây là mẫu thử đầu tiên của Áo vải nhìn ngang, nên phiên chính tự làm, không chia subagent. Chỉ làm hướng phải và Kiếm. Lưu vào `assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/`, trong đó `mau/` đã có sẵn.

## Kết quả kiểm bản 278

| Hình | Kết quả |
|---|---|
| Áo vải 29-17 | Đạt câu 9 và 12. Tám thế đều còn một viền đen, xem trên nền sáng, xám và tối. Bảy lớp vũ khí và thế Quạt không đổi so với 29-16. Đường nối khuỷu phải của Bút không lộ |
| Bạch Vân Bào 29-13, Tử Vân Bào 29-10 | Đạt câu 4 và 9. Cổ tay chui dưới mép cửa tay, vòng vàng liền hai đầu. Sáu món kia và tay không giữ nguyên từng điểm ảnh |
| Bách Mạch 6 | Đạt câu 7, 10, 11 trên bốn nền. Khung 2 đọc ra 12 mạch nối vòng có kim; khung 4 sang 5 không còn mất hình đột ngột |

Ghép lại từ bốn lớp thì cả 21 hình có vũ khí đều khớp. Ba áo và ba chiêu đã [mời chủ dự án duyệt](../moi-duyet-ba-ao-va-ba-chieu.md), chưa có câu trả lời.

## Ảnh mẫu

| Ảnh | Lấy gì |
|---|---|
| [ao-vai.png](../../../assets/imagegen/mau/nhan-vat/ao-vai.png) | Người: mặt, tóc nâu búi cao không mão, áo chàm, đai xanh nhạt, bọc tay da nâu có hai vòng bạc, giày nâu quấn dây. Đang nhìn chéo trái |
| [b5-0-3.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/mau/b5-0-3.png), [b5-4-7.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/mau/b5-4-7.png) | Dáng, nhịp và tỉ lệ đi phải **đã duyệt**. Không lấy áo, mão, tóc đen, giày |
| [khung-xuong-0-3.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/mau/khung-xuong-0-3.png), [khung-xuong-4-7.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29/mau/khung-xuong-4-7.png) | Vị trí khớp. Cam là tay chân phải, ở gần; xanh là bên trái, ở xa |
| [di-phai.csv](../../../assets/imagegen/mau/khung-xuong/di-phai.csv) | Số của khung xương, ô 444 × 444 |
| [cam-kiem.csv](../../../assets/imagegen/mau/khung-xuong/cam-kiem.csv), hàng `phai` | Thế cầm Kiếm nhìn ngang: nắm (217, 234), mũi (359, 401), tức chúc xuống ra trước khoảng 50°. Hàng này chưa được chủ dự án duyệt |

## Cách làm

Khung đếm từ 0. Khung cuối cỡ 444 × 444, giày chạm y 427, như B5.

**Bước 1 · Một hình mẫu nhìn ngang.** Áo vải chưa có góc này. Vẽ một người ở tư thế khung 2 (hai chân gần nhau, tay buông), tự kiểm mặt, tóc, áo, giày với `ao-vai.png` rồi mới sang bước 2. Hình này là ảnh 1 của mọi lượt sau, để tám khung không lệch nhau.

**Bước 2 · Tám khung tay không.** Hai sheet 2 × 2: khung 0–3 rồi 4–7.

**Bước 3 · Tách lớp.** Tay phải ở gần phải tháo được để đổi vũ khí:

| Lớp, từ sau ra trước | Cách lấy |
|---|---|
| `than-N.png` | Sheet bước 2 đưa lại ImageGen, bỏ cả cánh tay gần và vẽ kín áo, đai phía sau nó |
| `tay-N.png` | Cánh tay gần tới hết vòng bạc cổ tay, cắt từ sheet bước 2. Mỗi khung là một hình riêng, không xoay một hình quanh vai |
| `ban-tay-buong-N.png` | Bàn tay thả lỏng, cắt từ sheet bước 2 |
| `ban-tay-nam.png` | Một bàn tay phải nắm chuôi nhìn ngang, vẽ riêng, gồm lòng tay và lớp ngón. Đặt vào cổ tay từng khung |
| `kiem.png` | Một hình Kiếm cho góc nhìn ngang, xoay từ [kiem-weapon.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-17/kiem-weapon.png), lật gương nếu cần để mũi chỉ sang phải. Giữ nguyên chiều dài theo tỉ lệ người của hình đó |

Thứ tự khi cầm Kiếm: thân → cánh tay → lòng tay → Kiếm → ngón. Chỗ nối bàn tay nằm dưới vòng bạc.

**Bước 4 · Ghép.** Kiếm đi theo cổ tay, điểm nắm trên chuôi không trượt. Góc Kiếm so với mặt đất giữ 50°, dao động tối đa 8°, trễ một khung so với tay: tay ra trước thì mũi hơi vểnh, tay ra sau thì mũi hơi chúc. Khung có Kiếm dùng nền rộng 640 × 444, thêm đều 98 px mỗi bên, để mũi kiếm không bị cắt. Mũi kiếm không chạm đất.

Tay cầm Kiếm vung cùng biên độ với tay không. Nếu nhìn như chèo thuyền thì giữ bản đó và ghi rõ trong bàn giao, đừng tự đổi nhịp.

**Bước 5 · Bảng khớp.** Nộp `khop.csv` cùng cột với `di-phai.csv`, điền thêm `nam-x`, `nam-y`, `dau-vk-x`, `dau-vk-y`. Đo từ hình đã vẽ, không chép lại số của mẫu.

Mỗi sheet thử tối đa ba lượt. Quá ba lượt vẫn hỏng thì giữ bản tốt nhất, ghi lỗi nằm ở khung nào và giao Claude.

## Prompt

Ghép [khối chung](../../../docs/prompt-imagegen.md#khối-chung) lên trước mỗi prompt. `[BACKGROUND]` là `Transparent background`.

**Bước 1.** Ảnh 1 `ao-vai.png`, ảnh 2 `mau/b5-0-3.png`:

```text
Image 1 = the man to draw: copy his face, hair, clothes and boots exactly. Image 2 = the approved walk of another man: take only the camera, body proportions and the pose of its THIRD figure (bottom left).
One full-body figure in TRUE PROFILE facing SCREEN RIGHT, one eye visible, same head-to-body ratio as image 2. Upright back, both arms hanging relaxed with soft elbows, legs close together in mid-step.
From image 1: dark brown hair in a plain high topknot with no crown and no hairpin; long loose brown hair falling behind the back toward SCREEN LEFT with soft pointed tips. Indigo cross-collar tunic with pale grey-blue collar trim, hem at mid-thigh; rolled sleeve ending above a dark brown leather bracer with tan crossed straps and one silver ring at each end. Pale blue cloth belt; its knot is on his far hip, so only the two hanging ends show a little in front of the thigh. Loose dark navy trousers gathered below the knee, brown boots with tan crossed laces, a silver ring at the top and a silver toe edge.
Cool light-blue rim light only on SCREEN LEFT edges. One clean continuous dark outline around the figure. Five correct fingers on each visible hand. No weapon.
```

**Bước 2.** Ảnh 1 là hình bước 1, ảnh 2 `mau/khung-xuong-0-3.png`, ảnh 3 `mau/b5-0-3.png`. Lượt hai thay bằng `4-7` và đổi `0, 1, 2, 3` thành `4, 5, 6, 7`:

```text
Image 1 = the man: copy him exactly in every cell. Image 2 = four numbered skeletons, cells 0, 1, 2, 3 in a 2x2 grid. Image 3 = the approved walk with the same four poses on another man: use it for weight, foot angle and arm shape only, never for clothes, hair or crown.
Four full-body figures in the same 2x2 grid and the same cell order, all in true profile facing SCREEN RIGHT, calm unhurried walk. Same head size, same height, same ground line.
Put every shoulder, elbow, wrist, hip, knee, ankle and toe on the matching joint of image 2. Orange = his own right arm and leg, nearest to the viewer. Blue = his own left arm and leg, farther away, one tone darker with real painted folds.
Arms swing opposite to the legs, from the shoulder, with a bent elbow and a loose wrist: clearly in front of the body in some cells and clearly behind it in others. Both arms stay visible whenever the skeleton shows them apart.
Cloth is soft: the tunic hem and belt ends lag behind the hips and swing toward SCREEN LEFT, knee folds change with each step, hair tips trail one cell behind the body. Never a stiff tube.
Feet: heel lands first, the supporting sole is flat, the pushing foot leaves the ground toe last. Clear empty space between separated legs.
Empty relaxed hands with five correct fingers. No numbers, no weapon.
```

**Bước 3, lớp thân.** Ảnh 1 là sheet bước 2 vừa xong:

```text
Edit image 1. Remove only the NEAR arm of each figure: upper sleeve, elbow, bracer, silver rings and hand. Paint the tunic side, belt and trousers that were hidden behind it, with matching folds, light and outline, and a clean closed armhole seam at the shoulder.
Everything else stays pixel-identical: position, size, face, hair, far arm, legs, boots. No stump, no hole, no ghost of the removed arm.
```

**Bước 3, bàn tay nắm.** Ảnh 1 [kiem-tay-6x-sang.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-17/kiem-tay-6x-sang.png), ảnh 2 là hình bước 1:

```text
One right hand only, cut at the wrist, seen in profile for a man facing SCREEN RIGHT, arm hanging down. Skin color, line and shading of image 1.
The hand is closed around an invisible straight round grip about as thick as his thumb. The grip axis runs from upper left to lower right, 50 degrees below horizontal. The back of the hand faces the viewer, the thumb side points toward the lower right where the blade will be, four fingers wrap fully around the grip and the thumb closes over them. A clear channel passes through the palm.
Relaxed carrying grip, not a clenched fist beside a handle. No sleeve, no bracer, no weapon.
```

## Tiêu chí hoàn thành

- [ ] Đủ tám khung tay không và tám khung cầm Kiếm. Ghép lại từ các lớp ra đúng từng điểm ảnh, dựng lại được bằng một lệnh. Bật tắt lớp tay không làm thủng thân.
- [ ] Nhận ra đúng là người trong `ao-vai.png`: không mão, không tóc đen, không giày B5. Đủ bốn vòng bạc khi thấy cả hai tay.
- [ ] Mỗi khớp lệch `di-phai.csv` tối đa 8 px. Đầu cùng cỡ giữa tám khung, lệch tối đa 3%. Giày trụ ở y 427, lệch tối đa 1 px.
- [ ] Hai tay vung ra trước lẫn ra sau thân, ngược nhịp với chân, khuỷu gập. Tay trái không ghim một chỗ. Khung 0 và 4 không trông như cùng một chân bước.
- [ ] Chuôi đi xuyên lòng tay, ngón ôm vòng, mũi chỉ sang phải và chúc xuống. Điểm nắm trên chuôi lệch tối đa 2 px giữa tám khung, chiều dài Kiếm không đổi.
- [ ] Tà áo, đai và tóc trễ sau thân. Khung 7 nối về khung 0 không giật.
- [ ] Màu áo, da, giày của từng khung lệch hình bước 1 tối đa 8 mức mỗi kênh. Viền không răng cưa, không viền trắng, không vệt mờ, xem trên nền sáng, xám và tối.

**Nộp:** `right-0..7.png`, `right-kiem-0..7.png`, các lớp, `khop.csv`, `build.py`, `prompt.txt`; ảnh chồng khung xương bằng `tools/build-mau.py overlay`; ảnh tám khung phóng 3 lần; ảnh B5 và Áo vải xếp hai hàng cùng cỡ; GIF người cao 90 px trên nền `map-29/dapthien.webp`, 100 ms mỗi khung và chậm ¼, có bản tay không và bản cầm Kiếm.

Claude kiểm theo [Studio game](../../../AGENTS.md#studio-game-review-đồ-họa), nhất là câu 3, 4 và 9.

## Claude đã kiểm và chưa kiểm

- **Đã kiểm:** ảnh cận tay của ba áo; so từng điểm ảnh với bản trước; ghép lại bốn lớp; ba áo ở 90 px trên cát, đá, đêm; tám khung Bách Mạch trên cỏ, khung 2, 4, 5 trên bốn nền; thời lượng GIF. Ảnh khung xương và B5 trong `mau/` xếp cùng thứ tự ô.
- **Chưa kiểm:** cả bốn prompt chưa chạy thử. Góc 50° của Kiếm lấy từ khung xương tính bằng máy, chưa có hình thật để so. Chưa xem hình nào trong game.

## Còn chờ

- **Rig 2D:** đợi mẫu này đạt, Claude viết yêu cầu theo [cách vẽ nhân vật](../../../AGENTS.md#cách-vẽ-nhân-vật-và-trang-bị).
- Các hướng đi khác, sáu vũ khí còn lại khi đi, hai áo bào khi đi, đánh, thi pháp, trúng đòn, gục, nhìn từ sau: đợi mẫu này đạt và có kết quả thử rig.
- Tóc và giày của hai áo bào, Bút và cỡ vũ khí của B5, V4: đợi chủ dự án duyệt [ba áo B6](../moi-duyet-ba-ao-va-ba-chieu.md).
- Ba hướng đi mới của nam B5 **vẫn chưa được trả lời**, đừng coi là đã duyệt. Bán Nguyệt giữ nguyên, chờ xem chuyển động.
- VFX trên vũ khí, bóng đổ và cỡ nhân vật do code game lo, Codex không vẽ.
- Các việc khác: [bản 277](277-claude-sua-vien-tay-va-bach-mach.md#còn-chờ) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b6-ao-vai-29-17`, `b6-bay-mon-29-13`, `b6-tu-van-bao-29-10`, `b5-nam-di-29-5`, `moi-duyet-29-14`, `b6-ao-vai-di-29/mau`, `bach-mach-quy-nguyen-6`, `assets/imagegen/mau/`, `assets/imagegen/chieu/` và [danh sách bản 277](277-claude-sua-vien-tay-va-bach-mach.md#không-được-ghi-đè). Không tự duyệt. Không commit hay `ship` hình.
