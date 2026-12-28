# Phase 1A bản 2 · Kiểm bộ đứng và ngồi thiền · 28/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) theo [tiêu chí và yêu cầu gốc](130-claude-phase-1a-ban-2.md). Xem [ảnh ghép lớn, 90 px và bóng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-2/so-sanh.png), [GIF bốn khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-2/afk.gif) và [thư mục bản thử](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-2/). Đây là bản cục bộ chưa duyệt.

## Đã kiểm

- Lượt 1 giấu tay gần ở hướng phải. Dùng cả bốn ô của sheet2.png, đã hết hai lượt. export.py tách nền, cân tóc, nghiêng vai và đai ngược nhau, dịch tay áo gần ra ngoài tối đa 14 px theo đường viền ở hướng phải. Hai dáng đứng có khe nền, chân tách nhau. Cả bộ có bản 360 chung đường đất.
- Theo thứ tự gốc, đứng xuống, hạ, thiền, đứng phải, khoảng từ đỉnh quan tới cằm ước tính 191, 189, 192, 192, 186 px (sai số đọc khoảng 1–2 px, hướng phải sát ngưỡng 3%). Trung vị độ sáng vùng áo sáng lần lượt 228,0 / 231,0 / 227,5 / 227,9 / 232,2. Trung vị R−G vùng tóc đục tối đều −1. Xem do.txt và [kết quả đo màu 4/4](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-2/net.txt). Không thấy viền hồng ở các vùng phóng 5 lần trong check0.png đến check3.png.
- Tâm tay phải ước tính từ góc trên trái, theo pixel bản 384 × 800 và bản 360. Đứng xuống (93,470) và (146,202). Đứng phải (114,467) và (153,201).

## Cần kiểm tiếp

Hướng phải gần nghiêng hẳn, chưa rõ đủ góc xoay về người xem 15–25°. Kiểm nét tà sát ngón cái, ngón khuất ở hai tay buông, độ mở chân, độ nghiêng vai và đai, ngọc và tua, cảm giác hạ người. Chưa ghép vũ khí hoặc chạy game. Khung hạ cần đổi code game, giữ việc này tới Phase 4.

Đạt thì giao chủ dự án duyệt cả bộ trước [Phase 1B](139-claude-phase-1b-ban-3.md). Chưa đạt thì ghi rõ lỗi và vị trí theo quy trình vòng tự động. Giữ các việc khác trong [bảng trạng thái](../../README.md) và [kế hoạch](../phase-v4.md). Không ghi đè bản thử cũ, v4-nam-4, bộ V3, atlas, gói phát hành hay repo game. Không ship hình trước lệnh merge V4.

## Prompt đã dùng

Hai lượt dùng [mẫu](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-2/mau.png) và [hình que](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-2/que.png). Lượt 1 dùng toàn bộ phần trước dòng CRITICAL. Lượt 2 dùng trọn khối dưới đây.

```text
Hand-painted 2D xianxia game art, thin delicate outlines in smoky indigo #292536 that lighten on the lit side, soft painted transitions, warm ivory light #FFF3D6 from upper left. Not pixel art, not 3D, not chibi.
One shared palette treatment with image 1: shadows are the local color shifted cool toward indigo, never solid black or dark brown. Muted body colors; strong saturation only on small accents. No thick outlines, no hard-edged cel shadows.
Keep identical: face, hair, colors, costume, accessories, weapon, proportions, size, camera.
Every figure fully inside its own cell with at least 12% empty margin, nothing cropped.
Uniform solid #FF00FF background. No text, letters, watermark, grid lines, ground, drop shadow, smoke, glow, particles or loose fragments. No background color on the subject.

Young male cultivator, full body, 5.5 to 6 heads tall. Four figures in a 4x1 grid. Accessories by the character’s own left/right: one lotus crown with one dangling pin drop, one green jade bead and gold tassel on his own left hip (viewer right in front view). Exactly one of each in every frame. Empty relaxed hands, fingers visible. Wide landscape 2.4:1. Preserve large head proportions of reference. Keep clear pink space between right fingers and skirt in BOTH standing poses.
Four figures in one row, the SAME young male cultivator in one continuous calm moment, identical head size, shoulder width, outfit and ground line. Image 1 = face, hair, outfit and colors only, NOT the pose. Follow image 2 for pose.
Simple, serene xianxia bearing: upright back, open chest, relaxed lowered shoulders, quiet confidence. No action, no fighting stance, no hand on hip, no swagger.
CELL 1, facing screen right, turned 20 degrees toward the viewer: standing, LEFT forearm folded behind the lower back, RIGHT arm hanging naturally slightly away from the robe with background visible between hand and robe. Feet one third to one half shoulder width apart, both soles flat.
CELL 2, facing the viewer: exactly the same standing pose.
CELL 3, facing the viewer: halfway down into sitting, knees bending, left hand coming from behind the back, robe hem starting to spread.
CELL 4, facing the viewer: seated cross-legged in meditation, back as upright as when standing, hands resting on the knees, eyes closed, robe spread evenly on the ground.
Robe falls straight, hair and hem drift only slightly to one side. Weight gently on one leg, shoulder line and belt line tilted 2 to 3 degrees in opposite directions. Not timid: feet not touching, shoulders not narrow.
Hair is neutral charcoal black, no purple, no red, no pink rim light.


CRITICAL ANATOMY OVERRIDE FOR CELL ONE: show the entire near arm on the LEFT side of the picture from shoulder to elbow to embroidered cuff to bare hand. His near hand MUST BE VISIBLE dangling outside his silhouette with an unbroken gap of magenta between fingers and robe. Only the FAR arm is hidden. Keep feet visibly separated even at toes. Face turned more to the right, almost profile. Both standing figures must show ONE bare hand EACH. Tilt the belt slightly.
```
