# Phase 1A bản 2 · Một thế đứng tiên hiệp đơn giản, khớp với ngồi thiền · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án đổi hướng: "Dáng đứng kiểu đơn giản với tiên hiệp đi, phải [nhất quán] cho afk, ngồi thiền (tham khảo studio game)". Vì vậy **bỏ B và C, không sửa tiếp**. Lấy ý A, làm gọn lại, và chốt chung một bộ với dáng ngồi. [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62), theo [luật chia phase](../phase-v4.md).

## Việc cần làm: bốn hình, một bộ

| Tệp | Hình | Dáng |
|---|---|---|
| `dung/right` | Đứng, hướng phải | Lưng thẳng, ngực mở, vai hạ. Tay trái chắp sau lưng, tay phải buông tự nhiên. Xoay chếch về người xem 15–25 độ |
| `dung/down` | Đứng, hướng xuống | Cùng thế trên, nhìn từ trước |
| `ha-nguoi/down` | Đang ngồi xuống | Gối gập, thân hạ khoảng nửa đường, tay trái rời lưng, vạt áo bắt đầu xòe. Để thấy hai dáng nối được với nhau |
| `thien/down` | Ngồi thiền | Xếp bằng, lưng thẳng như lúc đứng, hai tay đặt trên gối, mắt khép, vạt áo trải đều hai bên |

**Thế đứng đơn giản nghĩa là:**
- Hai bàn chân cách nhau khoảng một phần ba tới nửa vai, đế áp đất, mũi chân hơi mở. Không dạng chân, không bước, không nhón gót.
- Áo rủ thẳng theo người, tóc và vạt áo chỉ lay rất nhẹ một bên. Không chống hông, không giơ tay thủ thế.
- Không quay lại dáng cũ bị chê "khép nép": chân không khép sát, vai không xuôi, một tay ở sau lưng nên không đối xứng. Trọng lượng dồn nhẹ một chân, vai và đai nghiêng ngược nhau 2–3 độ.
- Mặt bình thản, mắt nhìn thẳng. Không cau mày, không nâng cằm.

**Nhất quán cả bộ:** cùng mặt, quan hoa sen, áo, đai, ngọc và tua bên trái cơ thể, cùng màu, cùng cỡ đầu và bề rộng vai. Afk dùng chính thế đứng này: đứng thở, sau 12 giây game cho ngồi thiền, rồi đứng dậy về đúng thế cũ.

## Tham khảo

- Đã đọc: [hướng dẫn làm dáng nghỉ của MoCap Online](https://mocaponline.com/blogs/mocap-news/idle-animation-game-dev-guide). Dáng nghỉ mặc định là đứng thả lỏng, thở nhẹ, ít cử động; cử chỉ phụ chạy xong thì về dáng gốc. Đây là bài của bên bán chuyển động mẫu, không phải lời của một studio.
- Chưa tìm được tài liệu studio nào mô tả dáng chờ của game tiên hiệp. Thế chắp tay sau lưng là lựa chọn của Claude theo hình tượng quen thuộc của thể loại, chủ dự án sẽ quyết khi xem hình.

## Lỗi của bản 1 phải tránh

Claude kiểm [bản 1](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-1/so-sanh.png): đúng người, cỡ đầu đạt, [script đo màu](../do-net-mau.py) 6/6. Bốn lỗi:

1. **Tóc ngả tím đỏ ở cả sáu hình:** đỏ hơn lục 6–8 mức, nam gốc là −1. Màu này có sẵn trong ảnh ImageGen, nên phải chỉnh màu bằng script, không chỉ khử viền. Mép tay áo và ngón tay cũng viền hồng.
2. A phải: tay phải đè lên tà áo, bóng đen thành một cột.
3. C phải: chân trước nhón gót, đế nghiêng 27 độ như đang bước lên bậc.
4. Hướng xuống: vai và đai nằm ngang hoàn toàn, thân thẳng đơ như mẫu cũ.

## Cách vẽ

Vẽ **cả bốn hình trong một sheet** để cùng người, cùng cỡ. Ảnh 1 là nam gốc [xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-4/down.png) và [phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-4/right.png), chỉ lấy mặt, trang phục, màu. Ảnh 2 là hình que bốn ô dựng bằng script. Prompt là khối chung cộng khối **Người** của [prompt chuẩn](../../../docs/prompt-imagegen.md), nền `#FF00FF`, rồi thêm:

```text
Four figures in one row, the SAME young male cultivator in one continuous calm moment, identical head size, shoulder width, outfit and ground line. Image 1 = face, hair, outfit and colors only, NOT the pose. Follow image 2 for pose.
Simple, serene xianxia bearing: upright back, open chest, relaxed lowered shoulders, quiet confidence. No action, no fighting stance, no hand on hip, no swagger.
CELL 1, facing screen right, turned 20 degrees toward the viewer: standing, LEFT forearm folded behind the lower back, RIGHT arm hanging naturally slightly away from the robe with background visible between hand and robe. Feet one third to one half shoulder width apart, both soles flat.
CELL 2, facing the viewer: exactly the same standing pose.
CELL 3, facing the viewer: halfway down into sitting, knees bending, left hand coming from behind the back, robe hem starting to spread.
CELL 4, facing the viewer: seated cross-legged in meditation, back as upright as when standing, hands resting on the knees, eyes closed, robe spread evenly on the ground.
Robe falls straight, hair and hem drift only slightly to one side. Weight gently on one leg, shoulder line and belt line tilted 2 to 3 degrees in opposite directions. Not timid: feet not touching, shoulders not narrow.
Hair is neutral charcoal black, no purple, no red, no pink rim light.
```

Tối đa hai lượt vẽ. Lưu `ban-thu/v4-nam-the-dung-2/<dung|ha-nguoi|thien>/<right|down>.png`. Hình đứng cỡ 384 × 800 như `v4-nam-4/`; hình hạ người và ngồi thiền giữ **cùng tỉ lệ**, khung rộng hơn nếu cần, không phóng to cho đầy khung. Mỗi hình kèm bản 360 có chung đường chân đất, hình que và prompt.

## Tiêu chí hoàn thành

- [ ] Đủ bốn hình. Đặt cạnh nhau thấy ngay một người, một bộ đồ, đi từ đứng xuống ngồi.
- [ ] Cỡ đầu bốn hình và nam gốc lệch tối đa 3%, đo bằng khoảng cách hai mắt hoặc quan tới cằm. Áo lệch độ sáng tối đa 3%.
- [ ] Hai hướng đứng là cùng một thế: tay trái sau lưng, tay phải buông, hai đế áp đất, chân không chạm nhau.
- [ ] Tay phải thấy khe nền với tà áo ở cả hai hướng.
- [ ] Cỡ 90 px: nhìn ra dáng đứng ung dung, không khép nép và không giống tư thế đánh.
- [ ] Tóc: trung vị của đỏ trừ lục từ −3 đến +2, lấy các điểm tóc đục có cả ba kênh dưới 110. Phóng 5 lần không thấy viền hồng. Ghi số đo.
- [ ] Đủ ngón, phụ kiện đúng bên và không thừa. Qua [script đo màu](../do-net-mau.py).
- [ ] Ảnh ghép trên nền bản đồ: nam gốc, đứng xuống, hạ người, ngồi thiền, đứng phải; cỡ lớn, 90 px và bóng đen. Kèm GIF ba bước đứng → hạ người → ngồi → đứng.
- [ ] Ghi vị trí bàn tay phải của hai hình đứng để ghép vũ khí sau này.

## Xong thì giao lại

Giao **Claude** kiểm. Đạt thì Claude đưa chủ dự án duyệt cả bộ, rồi mới mở [Phase 1B: nhịp thở](139-claude-phase-1b-ban-3.md). Khung ngồi thở vẫn làm ở Phase 4. Các việc khác giữ nguyên theo [bảng trạng thái](../../README.md). Không mở phase khác.

Chưa kiểm: chưa có hình nào của bộ mới, chưa thử ghép vũ khí, chưa chạy trong game. Game đang chuyển thẳng từ đứng sang ngồi, nên khung hạ người cần sửa code mới dùng được; Claude sẽ giao ở Phase 4.

## Không được ghi đè

`v4-nam-the-dung-1/`, `v4-nam-4/`, `v4-nam-mem-1/` đến `v4-nam-mem-3/`, mọi bản thử cũ, bộ V3, atlas, gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Hình V4 [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).
