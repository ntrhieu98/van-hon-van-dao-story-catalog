# Phase 3 · Nam đi hướng trái và lên · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án đã [duyệt Phase 2, bản 13](../../duyet.md). Mở Phase 3 của [bảng chia phase](../phase-v4.md#các-phase): **8 khung hướng trái và 8 khung hướng lên**. Điều chủ dự án sẽ duyệt: bốn hướng là cùng một người. Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54).

Lưu vào `assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/`, gồm `left/` và `up/`, mỗi hướng có `120/`, `360/`, `lop/`. Phiên chính tự làm, không chia subagent, vì đang thử cách vẽ mới.

## Việc 1 · Hướng trái: lật gương, không vẽ

Hướng trái là hướng phải lật gương, như Phase 1C và mẫu bốn hướng đã duyệt. Khung trái `i` = ảnh lật ngang của `v4-nam-di-13/right` khung `(i + 4) % 8`, lật quanh giữa khung 1080. Lệch nửa vòng để bốn hướng cùng nhịp: ở khung 0, chân phải của nhân vật luôn ở phía trước. Lật cả các lớp trong `lop/`, không lấy lại từ `v4-nam-di-4/left/`.

## Việc 2 · Hướng lên: vẽ mới

Không vá `v4-nam-di-4/up/`: tóc tím, lộ đai nâu đỏ, đế giày lật thành đĩa ở khung 1 và 5.

### Mẫu

| Tệp | Dùng để |
|---|---|
| [up.png](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-4/up.png) | Người nhìn từ sau, đã duyệt: tóc, trâm, đai, dải lưng, gấu áo. **Bỏ** viền ngoài dày màu tím |
| [Thế đứng hai hướng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/claude/the-dung-da-duyet.png) | Nét mảnh, màu và cách đổ bóng phải theo |
| [que-len.png](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/claude/len/que-len.png), [GIF](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/claude/len/que-len-1.gif), [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/claude/len/que-len-4.gif) | Tay chân đủ 8 khung. Cam là bên phải của nhân vật, ở bên phải màn hình. Xanh là bên trái |
| [que-chan.png](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/claude/len/que-chan.png), [que-tay.png](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/claude/len/que-tay.png) | Ảnh dẫn cho sheet B và C. Ô 1 là khung 0 |
| [len.csv](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/claude/len/len.csv) | Khớp trên khung 1080, tay đã cộng nhịp nhún. Tạo bằng [dung.py](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/claude/len/dung.py) |

Nhìn từ sau thì tay, chân đưa ra trước là ở xa, nên nằm **cao hơn** trên màn hình. Chân ra sau ở gần, nằm thấp hơn.

### Cách làm

1. Vẽ ba sheet bằng prompt dưới: **A** thân, đầu tóc, dải lưng rời nhau; **B** vạt áo và chân, bốn khung; **C** tay phải, tám khung.
2. **Khung 4–7 không vẽ chân:** lật gương lớp chân của khung 0–3 quanh trục người. Gấu áo sau là một tấm liền nên lật được. Dải lưng là lớp riêng, không lật.
3. **Tay trái không vẽ:** lật gương tay phải, lệch nửa vòng: tay trái khung `i` = tay phải khung `(i + 4) % 8`.
4. **Thứ tự lớp, từ dưới lên:** tay đang ở phía trước người; chân và vạt áo; thân và đai; tay đang ở phía sau; dải lưng; đầu và tóc. Tay phải ở phía sau tại khung 0–2 và 7, tay trái tại khung 3–6.
5. Mỗi lớp vẽ liền cả phần bị che, không khoét lớp dưới theo lớp trên. Ẩn tóc đi thì lưng và vai áo vẫn đủ.
6. Đầu và thân chỉ dịch theo nhịp nhún `[0, 12, 0, -9]`, không vẽ lại từng khung. Tóc lay như hướng xuống bản 13. Dải lưng trễ thêm một khung so với tóc, theo [bài học đồ họa](../phase-v4.md#bài-học-đồ-họa-áp-dụng-từ-phase-3).
7. Ghép khung 0 và 2 trước, đặt cạnh thế đứng và hướng xuống bản 13. Hai khung này đạt rồi mới ghép đủ 8.
8. Lưu người đứng nhìn từ sau, ghép từ chính các lớp này với chân và tay của khung 2, thành `up/idle.png` để chạy script đo. Đây không phải hình đứng để duyệt: thế đứng hướng lên thuộc Phase 12.

### Prompt

Ghi [khối chung](../../../docs/prompt-imagegen.md#khối-chung) lên trước cả ba. Nền `#FF00FF`.

**Sheet A.** Ảnh 1: `up.png` phóng 3 lần. Ảnh 2: thế đứng hai hướng. Không có ảnh 3.

```text
Image 1 = the approved man seen from BEHIND: copy hair, silver lotus crown, hairpin, belt, ribbon and proportions. Image 2 = the same man in the approved line weight and colors: follow its thin outline, never the thick purple contour of image 1.
Three separate parts of this one man, side by side in three equal cells, all at the same scale, all seen straight from behind, upright and symmetrical.
Cell 1: the torso only, from the neck to just below the belt. No head, no hair, no arms, no skirt. Ivory robe with thin slate collar edge, both shoulders and the whole back fully painted with soft folds, slate blue belt with two thin gold cords. Nothing hides the back: it is complete.
Cell 2: the head with all of its hair as one piece: silver lotus crown, straight hairpin with one hanging pendant on the LEFT end, tied upper hair, long black hair falling to just below the belt in soft tapered locks. No body.
Cell 3: the hanging belt ribbon only: slate blue with thin gold edges, narrow, pointed end.
Hair is neutral blue-black with slate highlights, never purple or brown. Fabric shadows are warm beige-grey, never pink or lilac.
Landscape 3:2 sheet, uniform solid #FF00FF background.
```

**Sheet B.** Ảnh 1: `up.png` phóng 3 lần. Ảnh 2: thế đứng hai hướng. Ảnh 3: `que-chan.png`.

```text
Image 1 = the approved man seen from BEHIND: copy the back robe panel, trousers, boots and shoes. Image 2 = approved line weight and colors; never the thick purple contour of image 1. Image 3 = four numbered pairs of stick legs: follow hip, knee, ankle and toe positions exactly. Orange is his right leg, on the right side of the picture; blue is his left leg.
Paint ONLY the part of him below the belt, seen straight from behind, four times in a 2x2 grid, same cell order as image 3. No torso, no arms, no hair, no belt, no ribbon.
A calm unhurried walk AWAY from the viewer. The robe is one closed back panel in every cell, the same length, with the full teal cloud embroidery band along the hem; it sways softly toward the trailing leg. Ivory trousers gathered just above short dark charcoal wrapped boots, the same boot height on both legs in all cells. Low slate blue-grey shoes seen from behind: heel and a thin cream sole edge.
Cell 1: right foot far in front, flat, higher in the picture and slightly smaller; left foot near, heel just leaving the ground. Cell 2: left heel lifted, toe low. Cell 3: feet passing, left foot slightly lifted. Cell 4: left foot moving forward, right foot flat on the ground.
When a heel lifts, only a narrow slate strip of the sole shows. Never a round sole disc, never purple.
The far leg is one tone darker with real folds, never a flat grey patch. A clear thin outline separates the two boots.
Fabric shadows are warm beige-grey, never pink or lilac. Portrait 2:3 sheet, uniform solid #FF00FF background.
```

**Sheet C.** Ảnh 1: [tay phải đã duyệt hướng xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/dung/lop/down-tay-phai.png), cắt sát và phóng 3 lần. Ảnh 2: `up.png` phóng 3 lần. Ảnh 3: `que-tay.png`.

```text
Image 1 = the approved right arm seen from the front: copy its line weight, colors, sleeve width, embroidery and hand size. Image 2 = the approved man seen from BEHIND, for the back of the sleeve. Image 3 = eight numbered stick arms in a 4x2 grid: keep every shoulder, elbow, wrist and knuckle position, bend and cell order.
Paint his RIGHT arm in every cell, seen straight from BEHIND. The arm hangs on the right side of his body, so the body would be to the LEFT of the arm. Only the arms: no body, no hair, no robe.
A calm walk. Cells 1-3 and 8: arm swung gently toward the viewer, elbow nearly straight, the hand fully visible below the cuff. Cells 4-7: forearm swung away from the viewer, foreshortened, the hand slightly smaller and partly hidden by the cuff.
Hand from behind: the back of the hand turns outward to the right, the thumb is on the far side and hidden or barely visible, the little finger is nearest to the viewer. Relaxed adult male hand, fingers together and slightly curled. Never a fist, never spread, never the palm.
Wide flared cuff with one teal cloud embroidery band, hanging by its own weight. One continuous thin dark outline around sleeve, cuff and fingers, as dark as in image 1.
Top of the sleeve: the cloth continues upward past the shoulder, with no outline, no seam and no rounded cap.
Fabric is warm cream ivory with beige-grey shadows, never pink or lilac. Landscape 3:2 sheet, uniform solid #FF00FF background.
```

## Việc 3 · Bản thử nhịp cho ba hướng kia

Chỉ làm khi việc 1 và 2 đã đạt. Ở bản 13, tóc, dải lưng và tua cùng lệch nhiều nhất tại khung 2 và 6 nên trông như một khối. Dựng thêm `nhip/right/` và `nhip/down/`: tóc giữ nguyên, **dải lưng và tua lay trễ thêm một khung**, cùng biên độ. `nhip/left/` lật từ `nhip/right/`. Không vẽ lại. Chủ dự án sẽ xem cạnh bản 13 rồi chọn. Không dựng lại được từ các script cũ thì dừng và ghi vướng ở đâu, đừng vá tay từng khung.

## Tiêu chí hoàn thành

- [ ] **Trái:** cả 8 khung và mọi lớp là ảnh lật đúng từng điểm ảnh của `v4-nam-di-13/right`, lệch nửa vòng. Có script kiểm.
- [ ] **Lên:** khuỷu, cổ tay, khớp ngón, cổ chân lệch `len.csv` tối đa 12 px, ghi bảng từng khung. Bàn tay dịch tối đa 80 px mỗi khung, cả khung 7 về 0.
- [ ] Đỉnh trâm khung 0 ở y 144, điểm thấp nhất của mỗi khung ở y 943 ± 2. Đầu rộng 150 ± 5 px, đo cách đỉnh 120 px như thế đứng hướng xuống.
- [ ] Nhìn từ sau thấy đủ hai tay ở cả 8 khung. Không bàn tay nào có ngón cái ở phía ngoài hay lộ lòng bàn tay.
- [ ] Ẩn lớp tóc: lưng và hai vai liền, không lỗ. Dưới tóc không lộ mảng nâu đỏ.
- [ ] Trung vị màu tóc, áo, da, giày lệch thế đứng hướng xuống tối đa 6 mức mỗi kênh, đo ở khung 120.
- [ ] Trong thư mục bản 14, `python3 ../v4-nam-di-7/claude/do-manh.py . left up` báo `ok` 16/16 khung đi (chép `right/idle.png` lật gương thành `left/idle.png`). [Đo nét màu](../do-net-mau.py) `ok` 16/16.
- [ ] Không lặp ba lỗi cũ của bản 8: nét rỗng ở đuôi tóc, đường đen trắng đứt đoạn ở vai, đốm xanh trong khe tóc.
- [ ] `so-sanh.png`: khung 0–7 của bốn hướng, mỗi hướng một hàng, cùng cỡ. `so-sanh-1.gif`, `so-sanh-4.gif`: bốn hướng đi cạnh nhau, cỡ lớn và cỡ 90 px trên cỏ.
- [ ] `doi-huong-1.gif`, `doi-huong-4.gif`: đi phải, xuống, trái, lên, mỗi hướng một vòng, đổi hướng không ngắt nhịp chân, không nhảy cỡ hay màu.
- [ ] GIF dùng một bảng màu chung cho mọi khung và không dither, như [xem.py](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13/claude/xem.py). GIF của bản 13 dựng theo cách cũ làm tua vàng thành cam và ngọc thành xám.

## Không làm trong lượt này

- Không sửa hướng phải và xuống của bản 13, kể cả các vết trong [danh sách dọn](../phase-v4.md#ghi-lại-để-sau).
- Không vẽ thế đứng hướng lên, thi pháp hay vũ khí.

## Đã kiểm và chưa kiểm

Claude đã xem hình que ở dạng ảnh tách khung. Script tự kiểm: khung 4–7 đối xứng khung 0–3 và tay không nhảy quá 80 px. Cỡ đầu của `up.png`, khi phóng cho người cao 800 px, đã khớp thế đứng: cùng 150 px. **Chưa kiểm:** chưa xem hình que phát liên tục, chưa thử ba prompt, chưa thử lật gương lớp chân.

## Tiếp theo

Codex giao Claude kiểm, kèm prompt đã dùng. Đạt thì Claude đưa chủ dự án duyệt Phase 3, rồi mới mở Phase 4. Việc khác giữ theo [bảng trạng thái](../../README.md#việc-và-trạng-thái). [duyet.md](../../duyet.md) và tài liệu lượt này chưa commit, Claude `ship` ở lần giao chủ dự án tới.

## Không được ghi đè

`v4-nam-4/`, `v4-nam-di-4/`, `v4-nam-di-8/` tới `v4-nam-di-13/` (kể cả các thư mục `claude/`), `v4-nam-di-xuong-1/`, `v4-nam-di-xuong-2/` và [các bộ đã khóa](175-claude-nam-di-ban-8.md#không-được-ghi-đè). Chưa thay bộ đang dùng, commit hay `ship` hình khi chưa có lệnh "merge V4".
