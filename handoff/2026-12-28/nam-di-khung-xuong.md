# Phase 2 · Thử vẽ nam đi hướng phải theo khung xương · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Xong.** Bản 1 và bản 2 đã vẽ, chủ dự án "ok" bản 11 trên chân bản 8, nên [tiếp tục với chân đó](lich-su/190-claude-xin-duyet-nam-di-ban-13.md).

Chủ dự án muốn Codex vẽ lại dáng đi dựa trên khung xương tính bằng máy, rồi tự xem và chọn. Làm **ngay sau khi xong [bản 7](lich-su/173-claude-nam-di-ban-7.md)**, giao Claude cả hai một lượt, **trước khi** mời chủ dự án duyệt Phase 2. Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54).

Chỉ thử hướng phải, 8 khung × 80 ms. Hướng xuống giữ theo bản 7, vì khung xương nhìn từ trước chưa thấy rõ chân đổi bước.

## Tệp mẫu

Tất cả nằm trong `assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-1/`:

| Tệp | Dùng để |
|---|---|
| [guide0.png](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-1/right/guide0.png), [guide4.png](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-1/right/guide4.png) | Hình que khung 0–3 và 4–7, cùng khổ với hình que bản 5. Cam là chân phải (gần), xanh là chân trái |
| [khop.csv](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-1/right/khop.csv) | Vị trí hông, gối, cổ chân, mũi chân từng khung trên ô 240 × 360; độ nhún; góc tay phải |
| [so-sanh.png](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-1/claude/so-sanh.png), [di-1.gif](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-1/claude/di-1.gif) | Hình que cũ và khung xương cạnh nhau |

Khác hình que cũ: chân trụ lùi đúng 18 px mỗi khung (cũ 25 px), gối và gót nhấc theo khớp thật, khuỷu tay có gập.

Đường đất của hình que ở y 326, của nhân vật ở y 314. Dời cả khối cho khớp, không co giãn chân.

## Cách làm

Một hướng nên phiên chính tự làm, không chia subagent.

1. Chép `build.py`, `review.py`, `tone.py` và các lớp đã duyệt từ `v4-nam-di-7/` sang thư mục trên. Giữ nguyên `guide*.png`, `khop.csv` và `claude/`.
2. Vẽ mới `sheet0.png` và `sheet4.png` bằng prompt dưới. Ảnh 1 là thế đứng hướng phải `idle.png`, ảnh 2 là `guide0.png` hoặc `guide4.png`, ảnh 3 là [thế đứng đã duyệt](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/claude/the-dung-da-duyet.png). Không đưa sheet bản 5, 6 hay 7 vào làm mẫu, để dáng chân không bị kéo về dáng cũ.
3. Chỉ lấy phần dưới đai và tóc sau vai từ hình vẽ. Đầu, thân, tay trái là lớp đã duyệt, nhún theo cột `nhun@360`.
4. Tay phải là lớp đã duyệt, xoay cả cánh tay theo cột `tay-tren-do` (0 là buông thẳng, số dương là đưa về trước). Không bẻ khuỷu bằng script. Cột `cang-tay-do` chỉ để tham khảo.

Ghi [khối chung](../../docs/prompt-imagegen.md#khối-chung) lên trước:

```text
Image 1 = the approved standing man: copy him exactly. Image 2 = four numbered stick figures computed from a real walking skeleton. Image 3 = the approved man in both views, for costume and colors.
Four full-body figures in a 2x2 grid, same cell order as image 2, all facing SCREEN RIGHT in pure side view, calm unhurried xianxia walk.
Image 2 controls the pose: place each hip, knee, ankle and toe exactly on the matching joint. Orange is his own right leg, nearest to the viewer; blue is his own left leg, farther away. Keep the supporting leg as straight and the lifted heel as high as drawn. Do not exaggerate the stride.
From the belt up he is identical to image 1: upright back, left hand resting behind the lower back. The near arm is bent with the forearm level across the chest, sleeve and hand entirely ABOVE the belt.
Paint the complete ivory robe skirt from belt to hem with smooth continuous folds and one clean teal trim line. It opens over the leading leg and trails softly behind the rear leg, never a straight tube. Paint the full long hair strands behind the shoulder and back, ending in soft natural tips.
Ivory trousers gathered above dark charcoal wrapped boots. Low slate blue-grey shoes with a thin cream sole edge, never purple. The far leg is one tone darker with real painted folds. All fabric shadows are warm beige-grey as in image 1, never pink, lilac or purple; the background color does not tint the cloth.
No loose scraps between the legs, no holes, no jagged edges. No tassel, no hanging ribbons, no weapon, ground, shadow or text.
Uniform solid #FF00FF background. Portrait 2:3 sheet.
```

## Tiêu chí hoàn thành

- [ ] Đủ 8 khung. Gối, cổ chân, mũi chân lệch `khop.csv` tối đa 6 px ở cỡ 360, sau khi dời đường đất.
- [ ] Chân trụ lùi 16–20 px mỗi khung khi bàn chân bám đất, chân ở y 314.
- [ ] Không có lỗi A–F của [bản 5](lich-su/171-claude-sua-nam-di.md#sai-ở-đâu) và G–L của [bản 6](lich-su/173-claude-nam-di-ban-7.md#việc-1--bản-7). [Đo áo](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-6/claude/do-ao.py) `ok` 8/8: `python3 ../v4-nam-di-6/claude/do-ao.py . right`. Giày và ủng lệch thế đứng tối đa 8 mức mỗi kênh, [đo nét màu](do-net-mau.py) `ok` 8/8.
- [ ] Một ảnh `so-sanh-3.png` ba hàng: bản 7, hình que khung xương, bản vẽ theo khung xương; mỗi hàng 8 khung.
- [ ] Một GIF đặt bản 7 và bản khung xương cạnh nhau trên nền cỏ, người cao 90 px, tốc độ thật và chậm ¼.

## Tiếp theo

Codex giao Claude kiểm theo [bảy câu studio](../../AGENTS.md#studio-game-review-đồ-họa). Claude đưa chủ dự án ảnh so sánh và GIF để **chọn bản 7 hay bản khung xương**. Bản được chọn mới dùng cho Phase 2 và làm cách vẽ cho Phase 3.

## Đã kiểm và chưa kiểm

- Đã đo khung xương: chân trụ lùi đúng 18 px ở cả hai chân, vòng lặp khép kín, không chân nào với hụt. Claude đã xem ảnh tĩnh.
- Chưa xem GIF phát liên tục, chưa thử trong game.
- Khung xương tạo bằng một phần của [GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A) (Apache-2.0), không cài vào máy. Codex **không cần tải hay chạy** phần đó, chỉ dùng hình que và bảng khớp.

## Không được ghi đè

`v4-nam-di-5/`, `v4-nam-di-6/`, `v4-nam-di-7/` và [các bộ trong bản 169](lich-su/169-claude-nam-di.md#không-được-ghi-đè). Không commit hình, không thay bộ đang dùng khi chưa có lệnh "merge V4".
