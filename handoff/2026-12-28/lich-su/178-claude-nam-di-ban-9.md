# Phase 2 · Nam đi bản 9: tay vung tự nhiên · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án chưa duyệt [bản 8](177-claude-xin-duyet-nam-di.md): **"Chưa ổn, dáng đi tay phải tự nhiên"**. Việc lần này là vẽ mới tay phải cho 16 khung, hướng phải và xuống. Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54).

## Sai ở đâu

Claude chấm bản 8 đạt là sai. Đo từ vai tới bàn tay ở hướng phải (0 là buông thẳng, số dương là ra trước):

| Khung | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bản 8 | −34° | −30° | −20° | −8° | −2° | −5° | −16° | −27° |

- **Tay không bao giờ ra trước thân**, chỉ kéo từ sau về ngang hông. Hướng xuống chỉ lắc khoảng 11°, luôn dạt ra ngoài.
- **Khuỷu và cổ tay cứng, ngón tay y nguyên** cả 8 khung, vì `sleeve()` chỉ xoay một hình tay của thế đứng. Yêu cầu cũ "không bẻ khuỷu bằng script" và "tay không che dải lưng" góp phần gây lỗi này.

## Hình mẫu

| Tệp | Dùng để |
|---|---|
| [que-right.png](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/claude/tay/que-right.png), [que-down.png](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/claude/tay/que-down.png) | Hình que cánh tay từng khung trên thân bản 8. Cam: bắp tay. Đỏ sẫm: cẳng tay. Tím: bàn tay |
| [que-right-1.gif](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/claude/tay/que-right-1.gif), [que-down-1.gif](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/claude/tay/que-down-1.gif) | Nhịp cần đạt, tốc độ thật. Có bản `-4` chậm ¼ |
| [tay.csv](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-8/claude/tay/tay.csv) | Góc và vị trí vai, khuỷu, cổ tay, khớp ngón trên khung 1080, **đã cộng nhịp nhún** |

Tay phải ra sau khi chân phải bước trước (khung 0), ra trước khi chân trái bước trước (khung 4). Khuỷu gập ít khi ra sau, nhiều hơn khi ra trước, trễ một khung sau vai. Tay ra trước **được phép** đi qua trước dải lưng, không che ngọc và tua.

## Cách làm

Đang thử cách vẽ mới nên phiên chính tự làm, không chia subagent.

1. Chép `v4-nam-di-8/` sang `v4-nam-di-9/`, bỏ `claude/`. Giữ nguyên chân, vạt áo, đầu, thân, tay trái chắp sau lưng và nhịp nhún.
2. Vẽ một sheet 8 cánh tay rời cho **hướng phải** bằng prompt dưới. Ảnh 1: `v4-nam-mem-4/dung/lop/right-tay-phai.png`. Ảnh 2: thế đứng `right/idle.png`. Ảnh 3: `que-right.png`.
3. Ghép thử khung 0, 2, 4 trước. Đặt vai, khuỷu, cổ tay theo `tay.csv`, thu phóng đều cả cánh tay, không kéo giãn. Ba khung này nhìn tự nhiên rồi mới ghép đủ 8, sau đó mới vẽ hướng xuống (thay ảnh mẫu `down`).
4. Tay là lớp trên cùng. Đầu tay áo nằm chồng lên đường may vai, thân áo phía dưới để đủ, không khoét.
5. Tay ra trước sẽ **lộ tóc và nách** ở khung 2–6. Phần này phải sạch: bỏ nhát cắt thẳng ở mép tóc sau vai, nét viền rỗng ở đuôi tóc, viền trắng ở nách.

Ghi [khối chung](../../../docs/prompt-imagegen.md#khối-chung) lên trước. Nền `#FF00FF`:

```text
Image 1 = the approved right arm with its sleeve: copy its design exactly. Image 2 = the approved man, for costume, skin and light. Image 3 = eight numbered cells of a walking man; the thick stick is his right arm: orange upper arm, dark red forearm, purple hand.
Paint ONLY the isolated right arm with sleeve and hand, eight times, in a 4x2 grid, same cell order as image 3. No body, no head, no hair, no robe.
Each arm follows its own stick: same shoulder, elbow, wrist and knuckle position and the same bend. All eight arms have the same length, thickness and scale. The arms are NOT copies of one another turned around the shoulder: the elbow bend, the sleeve folds and the hand change from cell to cell.
A calm, relaxed walk. Cells 1-2: arm swung gently behind, elbow nearly straight, sleeve opening trailing forward. Cells 3 and 8: arm passing the hip. Cells 4-7: forearm swings forward in front of the body, elbow softly bent, wrist loose, hand hanging a little below the line of the forearm.
Hand: a relaxed adult male hand, fingers together and slightly curled, thumb resting beside the index finger, back of the hand facing outward to the viewer. Never a claw, never spread fingers, never a fist.
Wide ivory sleeve that hangs down from the forearm by its own weight, with one teal cloud embroidery band and one plain cuff as in image 1. The sleeve opening lags slightly behind the motion. Folds gather at the inner elbow. The rounded top of the sleeve is fully painted, so it can overlap the shoulder seam.
Fabric shadows are warm beige-grey, never pink, lilac or purple.
Landscape 3:2 sheet, uniform solid #FF00FF background.
```

Hướng xuống: thay đoạn "A calm, relaxed walk…" bằng:

```text
Seen from the front; the arm hangs on the left side of the picture. Cells 1-2: arm swung behind him, hand slightly smaller and partly hidden by the cuff. Cells 3 and 8: arm hanging beside the hip. Cells 4-7: arm swings toward the viewer, forearm foreshortened, elbow softly bent, hand slightly larger and closer to the thigh, back of the hand visible.
```

## Tiêu chí hoàn thành

- [ ] Khuỷu, cổ tay, khớp ngón lệch `tay.csv` tối đa 12 px trên khung 1080, ghi bảng từng khung. Hướng phải: bàn tay **ở sau vai tại khung 0, 1 và ở trước vai tại khung 3–6**.
- [ ] Khuỷu gập khác nhau giữa khung 0 và 4. Ngón khép hờ, không xòe, không giống hệt nhau cả 8 khung. Cánh tay cùng độ dài ở hướng phải, sai lệch tối đa 4%.
- [ ] Tay áo rủ xuống theo cẳng tay, hoa văn đủ ở mọi khung. Vai không có đường ghép, nấc hay chấm trắng.
- [ ] Tóc sau vai và nách ở khung 2–6 sạch khi phóng 2 lần.
- [ ] Đứng sang đi và khung 7 về 0: tay không nhảy. Bàn tay dịch tối đa 80 px mỗi khung (hình que: 65 px) ở cỡ 1080.
- [ ] Vẫn đạt như bản 8: [đo vải tím và lỗ hở](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-7/claude/do-manh.py), [đo áo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-6/claude/do-ao.py), [đo nét màu](../do-net-mau.py) `ok` 16/16. Lớp chân giống bản 8 từng điểm ảnh.
- [ ] `so-sanh-1.gif` và `so-sanh-4.gif`: bản 8 và bản 9 cạnh nhau, **mỗi hướng một hàng, cả cỡ 90 px trên nền cỏ và cỡ lớn 300 px**. Thêm ảnh `so-sanh.png` đủ 16 khung, hình que ở hàng giữa.

## Tiếp theo

Codex giao Claude kiểm, kèm prompt đã dùng. Claude so góc tay từng khung với `tay.csv` và xem GIF trước khi đưa chủ dự án duyệt lại. Đây là lần sửa đầu của lỗi tay.

Chủ dự án chưa chọn giữa bản 8 và bản khung xương cho phần chân. Claude cho làm tay trên chân bản 8 trước, giữ nguyên `v4-nam-di-xuong-2/`; lớp tay mới dùng lại được cho bản khung xương nếu chủ dự án muốn.

Việc khác giữ theo [bảng trạng thái](../../README.md#việc-và-trạng-thái).

**Chưa kiểm:** Claude mới xem hình que ở dạng ảnh tách khung, chưa xem phát liên tục và chưa thử vẽ. Tay cầm vũ khí khi đi vẫn giữ nguyên thế cầm đã duyệt ở Phase 1D, không sửa trong lượt này.

## Không được ghi đè

`v4-nam-di-8/`, `v4-nam-di-xuong-2/` và [các bộ đã khóa](175-claude-nam-di-ban-8.md#không-được-ghi-đè). Chưa thay bộ đang dùng, commit hay `ship` hình khi chưa có lệnh "merge V4".
