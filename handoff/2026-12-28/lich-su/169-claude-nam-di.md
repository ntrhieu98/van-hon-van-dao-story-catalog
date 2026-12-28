# Phase 2 · Nam đi hướng phải và xuống · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án đã [duyệt xong Phase 1D](../../duyet.md). Mở Phase 2 của [bảng chia phase](../phase-v4.md#các-phase): **16 khung nam đi, 8 hướng phải và 8 hướng xuống**. Điều chủ dự án sẽ duyệt: đứng sang đi không nhảy hình, không đổi màu. Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54).

## Vì sao không vá khung cũ

[Thế đứng đã duyệt (cột đầu) cạnh tám khung đi cũ](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/claude/loi-cu.png), hàng dưới là chân phóng to. Khung cũ có dáng chân dùng được, nhưng người thì khác thế đứng:

| Chỗ | Khung đi cũ `v4-nam-di-4/` | Phải thành |
|---|---|---|
| Tay trái | Vung ra trước, ra sau | Chắp sau lưng như thế đứng |
| Tay áo phải | Loe rộng, tay dang xa | Đúng tay áo đã duyệt, vung nhẹ |
| Giày | Tím. Hướng xuống, khung 0 và 4 lộ đế thành đĩa tím | Xanh xám như thế đứng, đế chỉ là một viền kem mảnh |
| Tóc | Ngả nâu | Đen ngả xanh như thế đứng |
| Quần chân xa, hướng phải khung 3–5 | Mảng xám phẳng | Có nếp vải, tối hơn chân gần một bậc |
| Đường chân | Thấp hơn thế đứng 1 px ở cỡ 120 | Trùng thế đứng |

## Cách làm: giữ thân đã duyệt, vẽ mới phần chuyển động

| Lớp | Lấy từ đâu |
|---|---|
| Đầu, thân trên, đai, tay trái sau lưng | **Giữ nguyên** từ `v4-nam-cam-7/dung/lop/`: `*-body-0.png`, `*-head-0.png`. Chỉ dịch cả khối theo nhịp nhún, không vẽ lại, không kéo giãn |
| Tóc, dải lưng, ngọc và tua | Các lớp rời của thế đứng, lay trễ sau thân 1–2 khung bằng script như Phase 1B |
| Tay phải buông | Lớp `right-tay-phai.png`, `down-tay-phai.png` trong `v4-nam-mem-4/dung/lop/`, xoay quanh vai. Lộ khe ở vai hoặc nách thì vẽ bù, không bẻ góc |
| Vạt áo dưới đai, quần, ủng, giày | **Vẽ mới bằng ImageGen**, rồi chỉ lấy phần dưới đai ghép vào |

1. Làm **hướng phải trước**, đạt rồi mới làm hướng xuống. Chỉ có hai phần nên phiên chính tự làm, không chia subagent.
2. Dựng hình que mới. Vị trí chân lấy từ hàng 2 và 3 của [guide phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/right/guide.png) và [guide xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/down/guide.png). Bỏ tay xa màu xanh, thay bằng tay chắp sau lưng. Tay phải vung ngược pha với chân phải: khoảng 20 độ ra sau, 15 độ ra trước.
3. Mỗi lượt vẽ bốn khung, lưới 2×2, để chân đủ nét ở cỡ 1080.
4. Ghép ở 1080, xuất 360 và 120. Màu giày, quần, vạt áo lệch thì khớp bằng script theo thế đứng.

**Nhịp:** 8 khung × 80 ms. Khung 0 và 4 là chạm gót, 1 và 5 dồn trọng tâm (thấp nhất), 2 và 6 hai chân qua nhau, 3 và 7 nhô cao. Đầu và thân nhún 6–9 px ở cỡ 360. Vạt áo mở theo chân trước và rủ lại, trễ một khung.

**Prompt vẽ phần chân.** Ảnh 1 là thế đứng 1080 cùng hướng, ảnh 2 là hình que của bốn khung đó, ảnh 3 là [thế đứng hai hướng đã duyệt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/claude/the-dung-da-duyet.png). Ghi khối chung của [prompt chuẩn](../../../docs/prompt-imagegen.md#khối-chung) lên trước:

```text
Image 1 = the approved standing man: copy him exactly. Image 2 = four numbered stick figures: follow hip, knee, ankle and foot positions exactly; orange is his own right side, blue his own left side. Image 3 = the approved man in both views, for costume and colors.
Four full-body figures in a 2x2 grid, all facing [SCREEN RIGHT in pure side view | STRAIGHT TOWARD THE VIEWER], calm unhurried xianxia walk.
From the belt up he is identical to image 1 in every cell: upright back, left hand resting behind the lower back, right arm hanging relaxed. Only the robe skirt, trousers, boots and shoes change.
The ivory robe skirt with teal cloud trim opens over the leading leg and trails softly behind. Ivory trousers gathered above dark charcoal wrapped boots. Low blue-grey shoes, the same slate color as image 1, never purple, with a thin cream sole edge.
The far leg is one tone darker with real painted folds, never a flat grey patch. Low step: knees never lift like running. In front view the lifted toe tilts only slightly; the underside of the shoe is not visible.
Uniform solid #FF00FF background. No ground, shadow, effects, weapon or text.
```

Lưu `ban-thu/v4-nam-di-5/right/` và `/down/`, gồm `120/`, `360/`, `lop/`, script, hình que và prompt đã dùng. Không ghi vào `v4-nam-di-5/claude/`. Ghi vị trí nắm tay từng khung vào `vi-tri.csv`, cùng cột với `v4-vu-khi-4/cam/vi-tri.csv`.

## Tiêu chí hoàn thành

- [ ] Đủ 16 khung. Đầu, mặt, thân trên, tay trái trùng từng điểm ảnh với thế đứng sau khi trừ nhịp nhún; tóc và tay áo thì được lay.
- [ ] Hai nửa bước là hai chân khác nhau: khung 4–7 không lặp khung 0–3. Hướng xuống nhìn ở cỡ 90 px vẫn thấy rõ đang đổi chân.
- [ ] Đường chân ở y 314 trên khung 360, như thế đứng. Khi bám đất, chân trụ hướng phải lùi đều 18 px mỗi khung, lệch tối đa 6 px (bằng 2 px ở cỡ 120). Hướng xuống, đầu lắc ngang tối đa 3 px.
- [ ] Màu giày, tóc, áo lệch thế đứng tối đa 6 mức mỗi kênh, đo trung vị trên khung 120. Không còn giày tím, đĩa tím hay mảng xám phẳng.
- [ ] Phóng 5 lần vùng đai, vai, gấu áo: không khe hở, không đường ghép, đúng một ngọc và một tua ở mọi khung.
- [ ] Đứng → đi → đứng không nhảy vị trí, cỡ hay màu. Thử vào bước ở khung 0 và khung 2, ghi khung nào êm hơn.
- [ ] Ghép thử Kiếm, Thương và Quạt từ `v4-vu-khi-4/cam/` lên 16 khung: vũ khí đi theo tay, không che mặt, Thương nhấc khỏi đất chứ không chọc xuống. Chưa đạt thì ghi lại, chưa cần sửa trong phase này.
- [ ] [Đo nét màu](../do-net-mau.py) `ok` cả 16 khung, không viền hồng.

**Kèm khi giao Claude:** ảnh thế đứng cạnh 8 khung đi mỗi hướng; chân phóng 5 lần; GIF đứng → đi → đứng ở cỡ người 90 px trên cỏ và đá, tốc độ thật và chậm ¼; ảnh ghép ba vũ khí; số đo và prompt.

## Đã kiểm và chưa kiểm

- Claude đã xem 16 khung cũ, hình que và thế đứng. Đo ở cỡ 120: đường chân cũ y 105, thế đứng y 104. Kênh đỏ của tóc cũ cao hơn 2–7 mức; giày cũ có kênh xanh lá thấp hơn đỏ và xanh dương nên ngả tím. Chân 18 px mỗi khung suy từ [số đo gót cũ](../../2026-12-27/muc/01-nhan-vat.md#gót-chân-phải-và-ba-hướng-còn-lại), chưa đo lại trong game.
- Cách ghép này chưa thử. Nếu thân giữ nguyên làm dáng đi trông cứng, dừng sau hướng phải và ghi rõ khung nào, đừng làm tiếp hướng xuống.

## Tiếp theo

Claude kiểm theo mục studio trong [AGENTS.md](../../../AGENTS.md#studio-game-review-đồ-họa), đạt thì mời chủ dự án duyệt, rồi mới mở Phase 3. Việc khác giữ theo [bảng trạng thái](../../README.md). [duyet.md](../../duyet.md) và tài liệu của lượt này chưa commit, Claude `ship` ở lần giao chủ dự án tới.

## Không được ghi đè

`v4-vu-khi-3/`, `v4-vu-khi-4/`, `v4-nam-di-1/` đến `v4-nam-di-4/`, `v4-nam-mem-4/`, `v4-nam-cam-7/` và [các tệp trong bản 163](../lich-su/163-claude-sua-cung-truong.md#không-được-ghi-đè). Chưa thay bộ đang dùng hay `ship` hình khi chưa có lệnh "merge V4".
