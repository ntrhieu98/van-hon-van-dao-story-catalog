# Phase 1A bản 3 · Vẽ lại hai hình: đứng phải và hạ người · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 2](131-codex-kiem-phase-1a-ban-2.md) của [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62). Hai hình đạt, hai hình phải vẽ lại. Hướng làm vẫn theo [yêu cầu gốc](130-claude-phase-1a-ban-2.md): một thế đứng tiên hiệp đơn giản, chung bộ với afk và ngồi thiền.

## Kết quả kiểm bản 2

| Hình | Kết quả | Lý do |
|---|---|---|
| `dung/down` | **Đạt, giữ nguyên** | Tay trái sau lưng, tay phải có khe nền, hai đế áp đất và cách nhau 27 px |
| `thien/down` | Đạt, chỉ dịu lông mày | Lông mày còn chéo xuống giữa như đang giận, trong khi mắt khép |
| `dung/right` | **Vẽ lại** | Hai lỗi, xem dưới |
| `ha-nguoi/down` | **Vẽ lại** | Trông như ngồi trên ghế, xem dưới |

[Ảnh phóng bốn lỗi](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-2/loi-kiem.png).

1. **`dung/right`, mép răng cưa.** `export.py` dịch từng hàng điểm ảnh để tạo khe, nên mép tay áo, cổ tay và tà áo (x 60–220, y 340–500) gãy bậc, mất nét viền. Có thêm một mảnh rời 2 px.
2. **`dung/right`, bàn chân.** Chân gần chĩa thẳng về người xem, chân xa chĩa sang phải, gần vuông góc.
3. **`ha-nguoi/down`.** Hai tay đã đặt trên đùi, hai bên đối xứng, nên đọc ra là ngồi ghế. Yêu cầu là đang hạ xuống, tay trái vừa rời lưng. Hình que bản 2 cũng đặt hai tay ở gối, phải dựng lại.

**Đã đo lại, đạt:** khoảng cách hai mắt 70 / 70 / 71 px (nam gốc / đứng xuống / hạ người), [script nét màu](../do-net-mau.py) 4/4, đủ ngón, phụ kiện đúng bên. Đầu hướng phải nghiêng hẳn thì **chấp nhận**, vì khớp nam gốc hướng phải; chỉ thân xoay 15–25 độ.

## Việc cần làm

Lưu vào thư mục mới `ban-thu/v4-nam-the-dung-3/`, cùng cấu trúc bản 2. Chép `dung/down` và bản 360 sang, không sửa. Mỗi hình vẽ lại tối đa hai lượt, **mỗi lượt một hình**.

### A. `dung/right`

- Ảnh 1: ô 1 của [sheet2.png](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-2/sheet2.png), cắt riêng, chưa qua `export.py`. Ảnh 2: [dung/down](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-2/dung/down.png). Ảnh 3: hình que mới, tay phải cách thân rõ, hai bàn chân cùng chĩa sang phải.
- Khe giữa tay và tà áo phải **do ImageGen vẽ ra**. Không dịch, xóa hay kéo điểm ảnh trong thân người. Script chỉ tách nền, cân màu, đổi cỡ và nghiêng nhẹ cả lớp có nội suy.

```text
Image 1 = the figure to redraw. Image 2 = the same man, approved front view (locked face, hair, outfit, colors, line weight). Image 3 = pose guide.
Redraw image 1 as ONE full-body figure facing screen right, torso turned 20 degrees toward the viewer, head in profile exactly as in image 1.
Change ONLY two things.
1) NEAR ARM: the whole near arm, sleeve and bare hand hang 10 degrees away from the body. From the elbow down to the fingertips there is one continuous open strip of plain background, about half a hand wide, between the arm and the robe. The sleeve edge and the robe edge are both complete, smooth, painted outlines.
2) FEET: both shoes point toward screen right, near shoe turned at most 25 degrees toward the viewer, far shoe parallel to it and half a shoe length ahead. Both soles flat, a visible gap between the two boots.
The far arm stays folded behind the lower back, hidden by the body. Upright back, open chest, relaxed shoulders, calm face.
Keep everything else identical: head size, hair, lotus crown, pin drop, belt, jade bead, gold tassel, robe pattern, colors, height.
Uniform solid #FF00FF background, at least 12% empty margin. No text, ground, shadow, glow, particles or loose fragments. Neutral charcoal black hair, no pink rim light.
```

### B. `ha-nguoi/down`

- Ảnh 1: `dung/down`. Ảnh 2: [thien/down](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-2/thien/down.png). Ảnh 3: hình que mới theo mô tả dưới. Không đính kèm hình hạ người bản 2, để khỏi lặp dáng ngồi ghế.

```text
Image 1 = the man standing, start of the motion. Image 2 = the same man seated cross-legged, end of the motion. Image 3 = pose guide.
Paint the ONE in-between frame, facing the viewer: he is smoothly lowering himself to sit cross-legged on the ground, caught halfway.
LEGS: his right foot has slid behind and across the left ankle, so the shins cross; both knees bend outward at different heights, his left knee higher. Hips low between the heels, clearly still in the air.
ARMS: asymmetric. His left arm (viewer right) is just coming out from behind his back, elbow bent, hand open beside the hip, touching nothing. His right arm (viewer left) hangs forward, hand hovering just above the right knee, not resting on it.
Back upright, leaning forward about 5 degrees, eyes lowered and half closed, calm relaxed brow.
ROBE: hem lifting and starting to spread to both sides, belt ribbons swinging slightly to one side.
He must NOT look seated on a chair or stool, NOT a wide squat, NOT hands on both knees.
Same head size, shoulder width, face, hair, lotus crown, pin drop, belt, jade bead, gold tassel, colors and line weight as image 1.
Uniform solid #FF00FF background, at least 12% empty margin. No text, ground, shadow, glow, particles or loose fragments. Neutral charcoal black hair, no pink rim light.
```

### C. `thien/down`

Chỉ làm phẳng lông mày: hạ đầu ngoài hoặc nâng đầu trong để gần nằm ngang, vẫn đúng cỡ và nét. Dùng script hoặc prompt **Sửa** trong [prompt chuẩn](../../../docs/prompt-imagegen.md#sửa-chỉ-vẽ-lại-chỗ-lỗi), rồi chỉ ghép vùng lông mày vào hình cũ. Phần còn lại không đổi.

## Tiêu chí hoàn thành

- [ ] `dung/right`: khe nền liền từ khuỷu tới đầu ngón, hẹp nhất 8 px ở khung 384 × 800. Phóng 5 lần, mép tay áo và tà áo mịn, có đủ nét viền, không gãy bậc, không mảnh rời.
- [ ] `dung/right`: hai mũi giày cùng hướng, lệch nhau tối đa 25 độ, đế áp đất, hai chân không chạm.
- [ ] `ha-nguoi/down`: che nhãn đi vẫn nhìn ra đang hạ xuống. Hai tay khác nhau, không tay nào đặt trên đùi hay gối. Đỉnh quan nằm giữa hình đứng (y 23) và hình thiền (y 241), khoảng y 110–160.
- [ ] `thien/down`: lông mày thả lỏng, ngoài vùng lông mày không điểm ảnh nào đổi.
- [ ] Cỡ đầu cả bộ lệch tối đa 3%, độ sáng áo lệch tối đa 3%, tóc đỏ trừ lục từ −3 đến +2. Qua [script nét màu](../do-net-mau.py). Ghi số đo.
- [ ] Đủ ngón, quan, ngọc và tua đúng bên, mỗi thứ một cái.
- [ ] Ảnh `so-sanh.png` và `afk.gif` như bản 2, thêm một hàng phóng 3 lần vùng tay và bàn chân của `dung/right`.
- [ ] Ghi lại vị trí tâm bàn tay phải của `dung/right`.

## Xong thì giao lại

Giao **Claude** kiểm, kèm prompt đã dùng. Đạt thì Claude đưa chủ dự án duyệt cả bộ rồi mới mở [Phase 1B](139-claude-phase-1b-ban-3.md). Khe tay hướng phải đã hỏng ở bản 1 và bản 2: bản 3 vẫn hỏng thì Claude giao chủ dự án, không vẽ thêm. Các việc khác giữ nguyên theo [bảng trạng thái](../../README.md) và [luật chia phase](../phase-v4.md).

**Chưa kiểm:** chưa ghép vũ khí, chưa chạy trong game. Ở cỡ 90 px, `dung/down` chỉ khác nam gốc ở khuỷu tay trái và khe chân; đủ hay chưa thì để chủ dự án quyết khi duyệt. Khung hạ người cần sửa code game, để tới Phase 4.

## Không được ghi đè

`v4-nam-the-dung-1/`, `v4-nam-the-dung-2/`, `v4-nam-4/`, `v4-nam-mem-1/` đến `v4-nam-mem-3/`, mọi bản thử cũ, bộ V3, atlas, gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Hình V4 [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).
