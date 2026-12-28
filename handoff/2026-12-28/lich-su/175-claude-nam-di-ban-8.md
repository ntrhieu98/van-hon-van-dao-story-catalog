# Phase 2 · Sửa nam đi bản 8 và khung xương bản 2 · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 7 và bản khung xương](../lich-su/174-codex-kiem-nam-di-ban-7.md): **cả hai chưa đạt, chưa mời chủ dự án chọn**. Bản 7 còn lỗi ở script, không phải vẽ lại. Bản khung xương bước chân đúng nhưng ủng và gấu áo đổi hình giữa các khung. Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54).

Phiên chính tự làm, theo thứ tự, xong cả hai mới giao Claude:

1. **Bản 8:** sửa G, M, N bằng script, không vẽ lại.
2. **Khung xương bản 2:** dùng script đã sửa ở việc 1, vẽ lại hai sheet để hết P, Q, R, rồi sửa S.

Bản 8 là lần sửa thứ ba của các lỗi màu áo và mép ghép. Vẫn còn G hoặc M thì không sửa tiếp, Claude giao chủ dự án.

## Việc 1 · Bản 8

**[Ảnh lỗi, đánh chữ G, M, N](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-7/claude/loi-ban-7.png)**. Chép `v4-nam-di-7/` sang `v4-nam-di-8/`, bỏ `claude/`.

| Lỗi | Hướng · khung | Nguyên nhân | Sửa |
|---|---|---|---|
| **G.** Gấu áo và ống quần còn hồng tím, có vạch cắt ngang | Phải · cả 8, rõ nhất 2, 6, 3. Xuống · 2, 0, 7, 3, 1 | `tune()` trong `tone.py` chỉ đổi màu vải khi `y<816`; `delta` cũng tắt dần từ y 755 tới 820. Phải 2: vải tím 2% ở y 800–809, 56% ở y 820–829 | Bỏ giới hạn theo y cho vải. Chừa giày, da mu bàn chân và đế bằng vùng hoặc màu của chúng. Vải trong bóng cũng đổi, kể cả mảng tím ở vạt sau xuống 3. Đế giày đang nhấc ở phải 2 cũng hồng, đưa về màu kem của thế đứng |
| **M.** Đường chấm hở nhìn xuyên thấy nền, chạy giữa tóc và vai áo. **Lỗi mới của bản 7** | Xuống · cả 8, hai vai. Phải · cả 8 | Khả năng cao do `body.putalpha(...)` trong hai `build.py`: xóa thân áo rộng hơn tóc 1 px, tóc mới đã dời nên không che hết | Chỉ xóa viền tóc cũ, không khoét thân áo. Nơi tóc và áo giáp nhau phải đặc: cho tóc hoặc áo nằm chồng xuống dưới vài px. Khe giữa tóc và tay phải ở xuống 4, 5, 6 cũng lấp bằng tóc phía sau tay |
| **N.** Mảng xám giữa hai chân, có đốm tím | Phải · 3, 0 | Lót áo phía xa ngả xám tím, chỉ đổi màu một phần | Tô liền một màu lót như phần be nâu ngay phía trên, giữ nếp, không để đốm |

Giữ nguyên mọi thứ khác của bản 7: chân, vạt áo, giày, ủng, đuôi tóc, dải lưng, nhịp nhún, góc tay, vị trí vũ khí.

### Tiêu chí bản 8

- [ ] [Script đo vải tím và lỗ hở](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-7/claude/do-manh.py) báo `ok` 16/16 khung đi: trong thư mục bản 8 chạy `python3 ../v4-nam-di-7/claude/do-manh.py .`. Vải tím tối đa 2,5% (thế đứng 1,4% và 0,9%), lỗ hở tối đa 6 (thế đứng 4 và 1). Bản 7: 0/16, vải tím tới 6,7%, lỗ hở 18–95.
- [ ] G, M, N hết ở cả 16 khung khi xem `lop/walk-*.png` phóng 2 lần trên nền `#809380`, không còn vạch ngang nào ở gấu áo và ống quần.
- [ ] Vẫn đạt như bản 7: [đo áo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-6/claude/do-ao.py) và [đo nét màu](../do-net-mau.py) `ok` 16/16, giày và ủng lệch tối đa 8 mức mỗi kênh, chân ở y 314, chân trụ lùi 16–20 px.
- [ ] Ảnh cắt đúng các ô của ảnh lỗi, đặt cạnh nhau trước và sau.

## Việc 2 · Khung xương bản 2

**[Ảnh lỗi, đánh chữ P–S](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-1/claude/loi-xuong-1.png)**. Chép `v4-nam-di-xuong-1/` sang `v4-nam-di-xuong-2/`, bỏ `claude/`. Đây là lần sửa đầu của bản này. Đề bài gốc: [nam-di-khung-xuong.md](../nam-di-khung-xuong.md).

| Lỗi | Khung | Sửa |
|---|---|---|
| **P.** Hoa văn gấu áo mất rồi hiện lại, vạt áo đổi kiểu nên áo nhấp nháy khi đi | 1, 2 mất. 0, 3–7 có | Vạt trước có hoa văn ở cả 8 khung, dài tới trên cổ chân |
| **Q.** Ủng cao thấp khác nhau: tính cả giày, thế đứng cao 92 px, khung 1 cao 101 px, khung 5 tới 185 px, gần tới gối. Khung 6 hai ủng dính thành một khối đen | 5, 6 | Ống quần luôn bó ngay trên ủng, ủng cao như thế đứng ở cả hai chân, có viền tách hai ủng khi chồng nhau |
| **R.** Gối chân xa có mảng nâu và nét dây ủng | 2 | Ống quần chân xa màu ngà, tối hơn chân gần một bậc |
| **S.** Tóc sau vai bị cắt thẳng đứng, hở nền giữa tóc và tay; đường chấm hở ở vai như lỗi M. Bàn tay ra trước che dải lưng, sát ngọc bội | Tóc 3–6. Lỗ hở cả 8. Tay 4, 5 | Bỏ nhát cắt theo x trong `locks()`, để tóc nằm chồng xuống dưới tay. Góc bù tay giảm từ 19° xuống khoảng 10°, bàn tay không chạm dải lưng và ngọc bội |

Vẽ lại bằng cách **sửa sheet hiện có**, để giữ vị trí khớp. Ảnh 1 là `right/sheet0.png` hoặc `right/sheet4.png`, ảnh 2 là `guide0.png` hoặc `guide4.png` tương ứng, ảnh 3 là thế đứng `right/idle.png`. Ghi [khối chung](../../../docs/prompt-imagegen.md#khối-chung) lên trước:

```text
Edit image 1. Keep the same four figures, cell order, pose, joint positions, size and head. Image 2 = the stick-figure pose guide. Image 3 = the approved standing man, the only reference for costume.
Fix only the clothing below the belt so that all four figures wear exactly the same outfit as image 3:
- The front robe panel is the same long panel in every figure. It reaches to just above the ankle and always shows the full teal cloud embroidery at its lower corner and the thin teal trim line. It never folds up, never shortens, never shows a plain hem.
- Both legs wear ivory trousers gathered just above the boots. The boots are short wrapped boots, exactly as tall as in image 3, the same height on both legs and in all four figures. Never knee-high.
- The far leg has the same ivory trousers one tone darker. No brown patch and no boot wrapping at the knee.
- Where the two boots overlap, a clear thin outline separates them.
All fabric shadows are warm beige-grey as in image 3, never pink, lilac or purple. No loose scraps, no holes. No tassel, no ribbons, no weapon, ground, shadow or text.
Uniform solid #FF00FF background. Portrait 2:3 sheet.
```

### Tiêu chí khung xương bản 2

- [ ] P–S hết ở cả 8 khung, xem `lop/walk-*.png` phóng 2 lần.
- [ ] Phần tối của ủng và giày cao 85–115 px ở cỡ 1080, đo từ mép quần tới mép trên đế, trên mọi chân trụ không bị che.
- [ ] `python3 ../v4-nam-di-7/claude/do-manh.py . right` báo `ok` 8/8 khung đi. Đo áo và đo nét màu `ok` 8/8.
- [ ] Cổ chân và mũi chân nhìn thấy được lệch [khop.csv](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-xuong-1/right/khop.csv) tối đa 6 px ở cỡ 360, ghi thành bảng từng khung. Gối bị áo che thì chỉ cần nhìn hợp lý.
- [ ] `so-sanh-3.png`, `so-sanh-1.gif`, `so-sanh-4.gif` làm lại với bản 8 và khung xương bản 2.

## Kết quả kiểm

| Câu studio | Bản 7 | Khung xương bản 1 |
|---|---|---|
| Sống động, dáng | Đạt: lưng thẳng, thong thả | Đạt |
| Chuyển động | Đạt trên khung tách: chân đổi rõ, vạt áo hai nửa bước cùng nhịp | Bước chân đạt. Chưa đạt ở áo và ủng: P, Q |
| Trang bị | Đạt với Kiếm, Thương, Quạt ở hai hướng | Đạt với Kiếm, Thương, Quạt |
| Đồng bộ | Chưa đạt: G, N | Chưa đạt: P, Q, R |
| Nổi bật | Đạt ở cỡ 90 px trên cỏ và đá. G còn nhận ra ở phải 2 | Đạt, nhưng P và Q nhận ra được ở cỡ 90 px |

Lỗi I, K, L của bản 6 đã hết. H chỉ còn đường hở, nay là M. Vạch trắng nhỏ dưới đai có sẵn ở thế đứng đã duyệt nên không tính lỗi.

**Chưa kiểm:** GIF chỉ xem bằng cách tách khung, chưa xem phát liên tục; chưa xem trong game; chưa ghép Đao, Cung, Trượng, Bút vào khung đi. Claude chưa chạy thử cách sửa M.

## Tiếp theo

Codex giao Claude kiểm cả hai bản, kèm prompt đã dùng. Đạt thì Claude đưa chủ dự án **chọn bản 8 hay khung xương bản 2**, rồi mới mở [Phase 3](../phase-v4.md). Hướng xuống dùng bản 8. Nếu chỉ bản 8 đạt thì vẫn đưa duyệt bản 8, không chờ khung xương. Việc khác giữ theo [bảng trạng thái](../../README.md#việc-và-trạng-thái). Tài liệu từ lượt duyệt Phase 1D tới nay chưa commit, Claude `ship` ở lần giao chủ dự án tới.

## Không được ghi đè

`v4-nam-di-5/` đến `v4-nam-di-7/`, `v4-nam-di-xuong-1/` (kể cả các thư mục `claude/`), cùng [các bộ trong bản 169](../lich-su/169-claude-nam-di.md#không-được-ghi-đè). Chưa thay bộ đang dùng, commit hay `ship` hình khi chưa có lệnh "merge V4".
