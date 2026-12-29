# Sửa tay Kiếm, Đao, Bút của B6 và khung 4, 8 của nam B5 · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 226](226-codex-kiem-bay-mon-b6.md). **Thương, Trượng, Cung, Quạt, hai mão và giáp vai đã đạt, giữ nguyên.** Còn tay Kiếm, Đao, Bút, viền tà áo và nam đi phải chưa đạt, nên chưa đưa chủ dự án. Issue: [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91), [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54).

**Đính chính:** bản 225 ghi tay Kiếm đạt là Claude kiểm sót. Phóng 8 lần và đặt cạnh B5 mới thấy.

## Kết quả kiểm

### B6 Bạch Vân Bào, góc ¾, ảnh tĩnh

| Câu studio | Kết quả |
|---|---|
| 2. Dáng | Đạt cả tám thế |
| 4. Trang bị | Đạt: Thương, Trượng, Cung, Quạt. **Chưa đạt: Kiếm, Đao, Bút**, xem Việc 1 |
| 6. Đồng bộ | Đạt màu da và nét. Nét viền tà áo chưa đạt, xem Việc 2 |
| 7. Nổi bật | Đạt ở 90 px trên cát và đá, nhận ra đủ bảy món. Dây Cung đứt thành chấm ở cỡ này, chấp nhận được |
| 9. Thay đồ | Đạt: hai mão trên ba áo, thấy búi sau cánh sen, chân mão nằm trên tóc, tháo mão búi vẫn đủ. Giáp vai đủ lá. Tám tệp thân giống nhau từng byte |
| 12. Sắc nét | Đạt ở 90 px. Tua Thương đã tách khỏi nắm tay |
| 1, 3, 5, 8, 10, 11 | Chưa kiểm: mới có ảnh tĩnh |

### Nam B5 đi phải

| Câu studio | Kết quả |
|---|---|
| 2, 6, 7 | Đạt |
| 3. Chuyển động | Chân đổi đúng bên ở 7, 8, 1. **Khung 8 chưa đạt:** bước quá đà, xem Việc 3 |
| 8. Tiếp đất | Chân trụ lùi đều, đạt. Chưa có bóng |
| 12. Sắc nét | **Chưa đạt:** khung 1–7 còn chấm trắng dọc viền, khung 4 có răng cưa và mảng xám giữa hai chân |
| 1, 4, 5, 9, 10, 11 | Không áp dụng hoặc chưa kiểm |

Claude xem từng khung của GIF và ảnh chồng ba khung, chưa xem phát liên tục hay trong game.

## Việc 1 · Vẽ lại hai cánh tay

Ảnh chứng cứ: [B5 trên, B6 dưới, lần lượt Kiếm, Đao, Bút](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29/claude-kiem/tay-b5-b6.png).

- **Kiếm, Đao:** nắm tay quay nguyên mu về người xem, ngón trỏ ở phía lưỡi. Đó là tay trái gắn vào cánh tay phải. Nếu coi là tay phải thì thành cầm ngược. Chuôi cũng không thò ra ở đầu kia, nên nắm tay như đặt lên chắn kiếm. B5 đúng: hổ khẩu quay về phía lưỡi, mu tay ở mép ngoài, đầu ngón cong lại ở phía thân, chuôi đi qua lòng tay và ló ra sau cổ tay.
- **Bút:** cán bị cả bàn tay che. Lòng bàn tay đang hở mà không thấy cán, nên bút nằm sau tay chứ không nằm trong tay. Cán còn sợi viền sáng trên nền lót xanh.
- **Cung:** giữ tay hiện tại, đừng đổi theo tay Kiếm mới.

Cả hai lỗi có chung nguyên nhân: prompt bảo cầm vật vô hình nên hình không biết cán đi qua đâu. Lần này vẽ luôn **một thanh tròn màu hồng cánh sen** xuyên qua tay. Khi ghép, chỗ nào còn thấy màu hồng thì hiện vũ khí, chỗ khác tay che. Đao dùng lại tay Kiếm. Nếu hồng lem vào da thì đổi thanh sang xám trơn và che bằng mặt nạ.

Ảnh vào: người giữa trong [robes.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-trang-bi-29/robes.png), [Kiếm B5](../../../assets/imagegen/sheets/characters/ban-thu/b5-thanh-phong-29/kiem/chech.webp), [Đao B5](../../../assets/imagegen/sheets/characters/ban-thu/b5-thanh-phong-29/dao/chech.webp), [Bút B5](../../../assets/imagegen/sheets/characters/ban-thu/b5-but-trung-29/chech.png).

```text
Transparent PNG sprite parts sheet. Draw TWO separate isolated RIGHT arms of the character in the first reference,
from below the shoulder to the fingertips, at equal scale with wide empty gaps. Same white silk bell sleeve, gold vine,
emerald scrollwork hem, jade lining, same peach skin and dark contour width as the first reference.
Each hand grips a plain straight round rod in flat solid magenta #FF00FF, no shading, passing THROUGH the closed palm
and visible on BOTH sides of the fist.
LEFT arm: hangs relaxed. Copy the hand of the second and third references exactly: the web between thumb and index
faces the viewer's lower LEFT, the back of the hand is on the outer left edge, curled fingertips show on the right side
next to the body. The rod leaves the web toward the lower left, about 35 degrees from vertical, and its short other end
emerges behind the wrist toward the upper right.
RIGHT arm: elbow bent, forearm raised toward the viewer's LEFT, wrist straight. Closed fist as in the fourth reference,
thumb resting over the index finger, fingertips covering the rod, no open palm. The rod runs from upper left to lower
right, about 35 degrees from vertical, and emerges below the little finger.
Five anatomically correct fingers. No weapon, no body, no shoulder armor, no glow, no shadow, no text.
```

## Việc 2 · Viền tà áo

[Ảnh phóng to](../../../assets/imagegen/sheets/characters/ban-thu/b6-bay-mon-29/claude-kiem/vien-ta.png). Nét vẽ tay trong `trial.cjs` (từ 166,405 tới 111,561) đi lệch ra ngoài mép vải, thành hai đường song song rồi cụt thành một nấc. Cho nét bám đúng mép vải còn lại, thuôn dần rồi nhập vào viền gốc. Áp cho thân chung nên sửa một lần được cả tám thế.

Khi xuất, bỏ các điểm có alpha dưới 16. Hiện mỗi hình có 20–72 nghìn điểm gần như trong suốt, làm khung cắt rộng hơn hình thật.

## Việc 3 · Nam B5 đi phải

Giữ dáng của khung 1, 2, 3, 5, 6, 7. Ảnh chứng cứ: [khung 3–4–5 trên, 7–8–1 dưới, cột cuối chồng ba khung](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-2/claude-kiem/nhip-4-va-8.png) · [viền khung 1, 4, 8](../../../assets/imagegen/sheets/characters/ban-thu/b5-nam-di-29-2/claude-kiem/vien-1-4-8.png).

Mép phải xa nhất, ô 444 px:

| | 4 | 5 | 8 hiện tại | 1 | 8 cần |
|---|---:|---:|---:|---:|---:|
| Tay trước | 297 | 324 | **348** | 323 | 295–310 |
| Gối | 304 | 296 | **318** | 295 | 300–308 |
| Mũi giày đang nhấc | 273 | 352 | **344** | 351 | 270–300 |

1. **Khung 8:** tay vươn quá khung 1 rồi phải giật lùi 25 px, tức 5 px ở cỡ 90 px. Chân cũng đá gần hết bước, nên một bên bước cao như diễu binh, bên kia bước thường. Đầu còn nhô trước khoảng 9 px. Vẽ lại theo **khung 4 với hai bên đổi vai**, giữ đầu và thân của khung 7.
2. **Khung 4:** vẽ lại nguyên người. Kéo từng dòng điểm ảnh trong script làm ống quần, giày răng cưa và để lại mảng xám. Giữ đúng dáng, vị trí chân trụ (mũi x khoảng 209) và số đo cột 4.
3. **Viền trắng khung 1, 2, 3, 5, 6, 7:** đây là lần sửa thứ hai mà lọc theo độ sáng vẫn sót. Đổi cách: lấy vùng đặc nối liền từ trong ra, co vào 2 px, rồi vẽ lại nét viền tối đều quanh hình. Khung 8 hiện tại vẽ mới nên viền sạch, lấy làm chuẩn.

Prompt khung 8, ảnh vào là khung 7 và khung 4 của bản này:

```text
One full-body sprite of the EXACT same character, true profile facing RIGHT, same scale, outline and colors as the
two references. Keep the head, hair, torso and upright posture of reference one. Use the SMALL relaxed step of
reference two, but swap the legs and arms: the FAR leg is the support leg, straight, planted flat slightly BEHIND the
hips. The NEAR leg is lifted only a little: knee slightly bent and just in front of the robe, shin angled DOWN and
BACK, boot close to the ground, toe pointing down, drawn in front of the far leg. Not a high knee, not a kick.
NEAR arm swings gently back behind the hip, FAR arm gently forward at belt height, elbow bent, hand close to the
tassel. One continuous robe with no seam. Transparent background, clean dark outline, no glow, no shadow, no text.
```

Prompt khung 4, ảnh vào là khung 4 của bản này:

```text
Redraw this exact sprite cleanly. Same character, same pose, same leg and arm positions, same scale and colors, true
profile facing RIGHT. Smooth continuous trousers, boots and outline, empty space between the two legs. Transparent
background, clean dark outline, no white fringe, no glow, no shadow, no text.
```

## Tiêu chí hoàn thành

- [ ] Kiếm và Đao: hổ khẩu quay về lưỡi, thấy đầu ngón ở phía thân, chuôi thấy ở cả hai bên nắm tay. Đặt cạnh B5 thấy cùng một thế.
- [ ] Bút: cán vào giữa ngón cái và ngón trỏ, ra dưới ngón út, không có chỗ hở lòng tay mà mất cán. Không còn sợi viền sáng.
- [ ] Viền tà áo một nét liền, không nấc, trên nền sáng và tối. Thương, Trượng, Cung, Quạt không đổi ngoài viền này.
- [ ] Khung 8 nằm trong số đo ở bảng trên. Chân trụ vẫn lùi đều, chênh không quá 4 px ở cỡ 90 px.
- [ ] Tám khung không chấm trắng, không răng cưa khi phóng 3 lần trên nền tối.
- [ ] Có ảnh cận tay, ảnh cạnh B5, ảnh 90 px, GIF tốc độ thật và chậm ¼, kèm prompt đã dùng.

Lưu vào thư mục mới `ban-thu/b6-bay-mon-29-2/` và `ban-thu/b5-nam-di-29-3/`. Không kịp hết thì giao theo thứ tự Việc 1, 2, 3 và ghi phần còn dở.

**Đếm số lần sửa:** tay Kiếm và Đao, viền tà áo, khung 8 và viền trắng đều đã hỏng hai lần. Lần này vẫn chưa đạt thì Claude giao chủ dự án quyết, không giao vẽ tiếp.

## Còn chờ và chưa kiểm

- Bảy món trên hai áo còn lại: chờ Kiếm, Đao, Bút đạt.
- Hướng đi khác: chờ chủ dự án duyệt B5.
- B6 chưa kiểm thở, đi, đánh, góc khác, bóng, thú cưỡi, giao diện và trong game.
- Các mục chờ kiểm chung, phase bị chặn, việc chờ duyệt giữ ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), kể cả [ba đề xuất game chưa đăng](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng).

## Không được ghi đè

`b6-trang-bi-29`, `b6-tay-29`, `b6-bay-mon-29`, `b5-nam-di-29`, `b5-nam-di-29-2`, mọi bản thử B5, các bộ V4, catalog và bộ đang dùng. Không commit hay `ship` hình.
