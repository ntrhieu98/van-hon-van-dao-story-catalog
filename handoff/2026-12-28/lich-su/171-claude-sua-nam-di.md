# Phase 2 · Sửa nam đi hướng phải và xuống, bản 6 · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 5](170-codex-kiem-nam-di.md): **chưa đạt, còn gần**. Dáng đi, mặt, thân, nhịp và cỡ người đều tốt. Hình ImageGen vẽ ra sạch; lỗi chủ yếu do script cắt ghép. Đây là lần sửa thứ nhất. Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54).

## Sai ở đâu

**[Ảnh lỗi, đánh chữ A–F](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/claude/loi-ban-5.png)**, cắt từ `lop/walk-*.png` ở cỡ 1080.

| Lỗi | Hướng · khung | Nguyên nhân trong `build.py` | Sửa |
|---|---|---|---|
| **A.** Ống ủng gãy bậc; giày xa khung 4 đứt thẳng | Xuống · 3, 4, 7 | Dán giày thế đứng đè từ y 859, ô xóa ăn cả giày xa | Bỏ đoạn dán. Khung 4 dùng thẳng giày trong `sheet4` ô 0, vốn đã đúng. Khung 3 và 7 vẽ lại mũi giày (prompt 2) |
| **B.** Ủng xa tím, có vạch ngang; giày ngả nâu xám hoặc xanh rêu; đốm hồng ở mũi giày | Xuống · 0–3 rõ nhất, 5 có đốm. Phải · 1–3 ngả xanh | Vùng đổi màu cắt theo hàng y. `tone.py` đo chung giày với ủng nên không thấy lệch | Chọn vùng theo màu tối liền khối từ miệng ủng tới đế, không cắt theo y. Khớp giày và ủng **riêng** |
| **C.** Vạt áo thẳng như ống, chỉ một nửa bước xòe | Phải · 2 | Hình gốc | Vẽ lại (prompt 1) |
| **D.** Hở nền cạnh ngọc; mảnh xám trôi giữa hai chân | Phải · 5, 6; mảnh xám ở 7 | Phần tay áo che bị cắt mất, không vẽ bù | Hết khi có hình không bị tay che (prompt 1) |
| **E.** Mép áo, viền xanh và mép dải lưng răng cưa | Phải · cả 8, rõ nhất 1, 4, 5 | Kéo nếp áo theo từng hàng, mỗi hàng một độ rộng | Bỏ hẳn đoạn vá nếp và trộn hàng, chỉ cắt dưới đai rồi co giãn trơn cả khối |
| **F.** Vết cắt dọc trong tóc; tóc cụt thẳng sau vai | Phải · 2–6 | Xóa ô chữ nhật x < 460 của thân; lớp tóc không có phần nằm sau tay | Tách tóc theo mặt nạ, bù phần sau vai từ hình prompt 1 rồi khớp màu |

## Cách làm

Hai hướng nên phiên chính tự làm, không chia subagent. Chép `v4-nam-di-5/` sang `v4-nam-di-6/`, bỏ `claude/` và các tệp `.bak`.

**Prompt 1 · hướng phải, sửa `right/sheet0.png` rồi `right/sheet4.png`.** Mục đích: cất tay phải khỏi vạt áo để không phải vá nữa. Ảnh 1 là sheet cần sửa, ảnh 2 là hình que cùng sheet, ảnh 3 là [thế đứng đã duyệt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/claude/the-dung-da-duyet.png). Ghi [khối chung](../../../docs/prompt-imagegen.md#khối-chung) lên trước:

```text
Edit image 1. Keep all four figures in place: same grid, size, head, belt, leg poses, boots, shoes and foot positions, matching the stick figures in image 2.
Change ONLY the near arm: bend the elbow and hold the forearm level across the chest, sleeve and hand entirely ABOVE the belt. Nothing overlaps the robe below the belt.
Paint what the arm used to hide: the complete robe skirt from belt to hem with smooth continuous folds and one clean teal trim line, and the full long hair strands falling behind the shoulder and back, ending in soft natural tips.
No loose grey scraps between the legs, no holes, no jagged edges.
[sheet0 only: Bottom-left figure: the robe skirt is not a straight tube. Its back hem trails softly behind the rear leg, as wide as in the top-right figure.]
Uniform solid #FF00FF background. No tassel, no hanging ribbons, no weapon, ground, shadow or text.
```

Chỉ lấy phần dưới đai và phần tóc sau vai. Tay phải vẫn là lớp đã duyệt, xoay như bản 5.

**Prompt 2 · hướng xuống, sửa ô dưới phải của `down/sheet0.png` và `down/sheet4.png`.**

```text
Edit image 1. Change ONLY the bottom-right figure's front foot: the shoe is almost flat, toe lifted very slightly, seen from the front like the shoes in image 3. The underside of the sole is not visible; only a thin cream sole edge. The wrapped boot runs straight and unbroken from cuff to shoe. Slate blue-grey shoe, dark charcoal boot.
Keep everything else identical. Uniform solid #FF00FF background.
```

Ba việc nhỏ làm bằng script:

- **Thế đứng để so và làm GIF:** `down/idle.png` lấy thân từ `v4-nam-cam-7`, ống quần có răng cưa và khác khung đã duyệt. Dùng `v4-nam-mem-4/dung/<hướng>/360/idle-0.png` cho GIF; bản 1080 thì lấy quần từ `v4-nam-mem-4/dung/lop/down-quan.png`.
- **Thương:** bản 5 nhấc cả cánh tay 11 px nên vai rụt sát cằm. Giữ tay và vai ở chỗ đã duyệt, chỉ trượt cây thương lên trong nắm tay.
- **Dải lưng, ngọc:** bỏ vệt trắng và chấm đứt quanh dải lưng, dưới vòng dây của ngọc.

## Tiêu chí hoàn thành

- [ ] A–F hết ở **cả 16 khung**, xem `lop/walk-*.png` cỡ 1080 phóng 2 lần, không chỉ các khung nêu trên.
- [ ] Chạy [script đo giày](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-5/claude/do-giay.py) với thư mục bản 6. Giày và ủng lệch thế đứng tối đa 8 mức mỗi kênh. Bản 5: giày xuống khung 2 là 97, 92, 95 so với mẫu 100, 100, 115.
- [ ] Vạt áo sau hướng phải: cột `hem-x@360` của khung 0–3 lệch khung 4–7 tương ứng tối đa 12. Bản 5: khung 2 là 164, khung 6 là 138.
- [ ] Giữ những gì bản 5 đã đạt: đầu và thân trùng thế đứng sau khi trừ nhịp nhún, chân ở y 314, chân trụ lùi 16–20 px, đủ một ngọc một tua, [đo nét màu](../do-net-mau.py) `ok` 16/16.
- [ ] Cầm Thương: vai không cao hơn thế đã duyệt, cán không chạm đất.

**Kèm khi giao Claude:** như bản 5, thêm một ảnh cắt đúng 16 ô của ảnh lỗi để so trước và sau, cùng prompt đã dùng.

## Kết quả kiểm bản 5

| Câu studio | Kết quả |
|---|---|
| Sống động, dáng | Đạt: đi thong thả, lưng thẳng, tay trái chắp sau |
| Chuyển động | Đổi chân rõ ở cỡ 90 px. Chưa đạt: C |
| Trang bị | Kiếm, Quạt đi theo tay, không che mắt. Thương: vai rụt |
| Đồng bộ | Mặt, áo khớp. Chưa đạt: B |
| Nổi bật | Đạt trên cỏ. Lỗi A, B vẫn thấy khi phóng khung 360 |

Các chỗ bản 170 nhờ xem kỹ: nách khung phải 4–5, gối khung xuống 1 và 5, một ngọc một tua, tay trái đều ổn. Vạt áo phải 7→0 và 3→4 bung ra theo bước chân, chấp nhận được.

**Chưa kiểm:** Claude xem GIF bằng cách tách khung liền nhau, chưa xem phát liên tục và chưa xem trong game.

## Tiếp theo

Codex giao lại Claude kiểm. Đạt thì Claude mời chủ dự án duyệt, rồi mới mở [Phase 3](../phase-v4.md). Việc khác giữ theo [bảng trạng thái](../../README.md). Tài liệu từ lượt duyệt Phase 1D tới nay chưa commit, Claude `ship` ở lần giao chủ dự án tới.

## Không được ghi đè

`v4-nam-di-5/` (kể cả `claude/`) và [các bộ trong bản 169](169-claude-nam-di.md#không-được-ghi-đè). Chưa thay bộ đang dùng hay `ship` hình khi chưa có lệnh "merge V4".
