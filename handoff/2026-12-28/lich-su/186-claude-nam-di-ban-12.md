# Phase 2 · Nam đi bản 12: thả tay trái, vung hai tay · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án "ok" tay phải và chân của [bản 11](184-claude-xin-duyet-nam-di-ban-11.md) nhưng thấy tay trái để sau lưng khi đi "hơi lạ", rồi chọn **cách A** trong [ba gợi ý](185-claude-goi-y-tay-trai.md): đi thì thả tay trái, vung ngược nhịp tay phải; đứng yên giữ nguyên tay sau lưng. Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Đây là lỗi mới, lần sửa đầu.

**Chỉ thêm tay trái cho 16 khung.** Tay phải, chân, đầu, tóc trước và nhịp nhún giữ như bản 11.

## Mẫu

| Tệp | Dùng để |
|---|---|
| [que-right.png](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/claude/tay-trai/que-right.png), [que-down.png](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/claude/tay-trai/que-down.png) | Vị trí tay trái từng khung, vẽ trên bản 11. Xanh nhạt là bắp tay, xanh đậm là cẳng tay, lục là bàn tay. Hướng phải: đoạn mờ là phần bị thân che |
| [GIF hướng phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/claude/tay-trai/que-right-1.gif), [hướng xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/claude/tay-trai/que-down-1.gif) | Nhịp vung |
| [tay-trai.csv](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/claude/tay-trai/tay-trai.csv) | Vai, khuỷu, cổ tay, khớp ngón trên khung 1080, cùng cột với `tay.csv`. Tạo bằng [dung.py](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/claude/tay-trai/dung.py) |
| [Nháp hai tay](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/claude/hai-tay.png) | Bản chủ dự án đã xem khi chọn A. Chỉ để hiểu ý, không dùng làm mẫu vẽ |

Hướng xuống vung khoảng ⅔ tay phải. Hướng phải phải đưa ra trước xa hơn tay phải, vì biên độ nhỏ thì thân che hết và lại thành người một tay.

## Cách làm

Phiên chính tự làm, không chia subagent.

1. Chép `v4-nam-di-11/` sang `v4-nam-di-12/`, bỏ `claude/`. Lưu tay trái thành lớp riêng `lop/arm-trai-0..7.png` cho cả hai hướng.
2. **Hướng xuống, không vẽ mới:** lật ngang tay phải trong [sheet bản 10](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11/down/arm.png), lệch nửa vòng (khung `i` dùng ô `(i+4) % 8`), nắn theo khớp `down` trong `tay-trai.csv` bằng cách của `arms.py`. Khung 4 dùng cách ghép hai ô như khung xuống 0 của tay phải.
3. **Hướng xuống, bỏ tay cũ:** tay sau lưng là lớp [down-tay-trai.png](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/dung/lop/down-tay-trai.png), thân không tay là [down-ao.png](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/dung/lop/down-ao.png). Bỏ hẳn lớp tay cũ, đừng che đè. Chỗ lộ ra giữa tay và eo phải là nền hoặc tóc sau lưng, không có lỗ hay mảnh áo thừa.
4. **Hướng xuống, thứ tự lớp:** tóc sau, thân, tay trái, đai và tua, tóc trước vai. Tua vàng luôn nằm trên tay.
5. **Hướng phải, vẽ một sheet mới** bằng prompt dưới, vì đây là tay phía xa, nhìn thấy mặt trong. Ảnh 1 là tám ô hình que `right` cắt riêng tay, nền phẳng, cùng thứ tự ô 4 × 2. Ảnh 2 là [tay phải đã duyệt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/dung/lop/right-tay-phai.png), cắt sát và phóng 3 lần.
6. **Hướng phải, ghép:** tay trái nằm **sau** mọi lớp, kể cả tóc, chân và tua. Tối hơn tay phải khoảng 8%, cùng tông ấm. Khung 2, 3, 6, 7 gần như bị che hết là đúng.
7. Ghép thử phải 0, 4 và xuống 0, 4 cạnh thế đứng trước. Bốn khung này đạt rồi mới ghép đủ.

Ghi [khối chung](../../../docs/prompt-imagegen.md#khối-chung) lên trước, bỏ câu "thin delicate outlines… lighten on the lit side". Nền `#FF00FF`:

```text
Image 1 = eight stick arms in a 4x2 grid: keep every shoulder, elbow, wrist and knuckle position, bend and cell order exactly. Image 2 = the approved right arm of this man, enlarged: copy its line weight, colors, sleeve width, hand size and hand shading exactly.
Paint his LEFT arm in every cell. He walks toward SCREEN RIGHT in pure side view and this is the far arm, so we see its INNER side: the thumb is on the front edge of the hand (screen right), nearest to the viewer, and part of the palm is visible behind it. The back of the hand faces away from us. Only the arms: no body, no hair, no robe.
A calm walk, not a march. Cells 1-2: arm swung forward, elbow softly bent, wrist loose, hand hanging a little below the line of the forearm. Cells 3, 4, 7 and 8: arm passing the hip. Cells 5-6: arm swung gently behind, elbow nearly straight.
Hand: relaxed adult male hand, fingers together and slightly curled, all five fingers believable. Never a fist, never spread, never pointing.
Sleeve: wide flared cuff with one teal cloud embroidery band, as wide as in image 2 compared with the arm length, hanging down from the forearm by its own weight. When the arm is forward the lower edge of the cuff droops below the wrist.
Outline: one continuous dark indigo-brown line around the sleeve, the cuff opening and every finger, as dark and as thick as in image 2.
Fabric: warm cream ivory with beige-grey shadows, never pink or lilac.
Top of the sleeve: the cloth simply continues upward past the shoulder, with no outline, no seam and no rounded cap.
Landscape 3:2 sheet, uniform solid #FF00FF background.
```

## Tiêu chí hoàn thành

- [ ] Khuỷu, cổ tay, khớp ngón lệch `tay-trai.csv` tối đa 12 px, ghi bảng từng khung. Bàn tay dịch tối đa 95 px mỗi khung, cả khung 7 về 0 (hình que: 86 px, ở khung 6 sang 7, lúc tay khuất sau thân).
- [ ] Hướng phải: thấy bàn tay trái ló **trước** bụng ở khung 0, 1 và **sau** lưng ở khung 4, 5. Ngón cái ở phía trước, nhìn ra là mặt trong bàn tay.
- [ ] Hướng xuống: không còn khuỷu tay cũ sau lưng, tua vàng không bị che ở khung nào, hai vai cân và liền nét. Vai trái không có vết ghép.
- [ ] `python3 handoff/2026-12-28/do-tay.py assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12 trai` báo `ok` 16/16. Bỏ chữ `trai` để đo tay phải, vẫn `ok` 16/16. Khung nào thân che hết mà báo sai thì ghi rõ, không cần nắn cho đạt số.
- [ ] `lop/arm-0..7.png` và `lop/leg-0..7.png` giống bản 11 từng byte.
- [ ] Vẫn `ok` 16/16 ở [đo vải tím và lỗ hở](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-7/claude/do-manh.py), [đo áo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-6/claude/do-ao.py), [đo nét màu](../do-net-mau.py). Script nào sai vì có thêm tay trái thì ghi khung và lý do.
- [ ] `so-sanh.png`, `so-sanh-1.gif`, `so-sanh-4.gif` đặt **bản 11 cạnh bản 12**, có thế đứng ở đầu, cả cỡ lớn và cỡ 90 px trên cỏ.
- [ ] `dung-di-dung-1.gif` và `dung-di-dung-4.gif`, hai hướng: đứng thở, đi hai vòng **bắt đầu từ khung 2**, rồi về đứng. Tay trái từ sau lưng ra hông không được nhảy thấy rõ ở cỡ 90 px. Nếu còn nhảy, ghi lại để Claude quyết, đừng tự vẽ thêm khung chuyển.

## Không làm trong lượt này

- Không sửa thế đứng, kể cả bàn tay trái bị che ở hướng phải: chủ dự án chọn A, không chọn "sửa cả đứng".
- Không dọn các lỗi nhỏ của bản 11 đã ghi ở [danh sách dọn](../phase-v4.md#ghi-lại-để-sau). Riêng mép trái áo và đai ở chỗ vừa bỏ tay cũ thì phải sạch.
- Không động tới vũ khí. Khi cầm vũ khí, tay phải giữ thế Phase 1D.

## Đã kiểm và chưa kiểm

Claude đã xem hình que ở dạng ảnh tách khung: không khung nào che tua, bàn tay dịch tối đa 86 px. Script đo đã chạy thử trên bản nháp: đo được cả hai hướng, tay phải bản 11 vẫn 16/16. Chưa xem hình que phát liên tục, chưa thử vẽ tay phía xa bằng ImageGen, chưa kiểm khung đi với vũ khí.

## Tiếp theo

Codex giao Claude kiểm, kèm prompt đã dùng. Đạt thì Claude đưa chủ dự án duyệt Phase 2. Việc khác giữ theo [bảng trạng thái](../../README.md#việc-và-trạng-thái). Tài liệu lượt này chưa commit, Claude `ship` ở lần giao chủ dự án tới.

## Không được ghi đè

`v4-nam-di-8/` tới `v4-nam-di-11/`, `v4-nam-di-xuong-2/` và [các bộ đã khóa](175-claude-nam-di-ban-8.md#không-được-ghi-đè). Chưa thay bộ đang dùng, commit hay `ship` hình khi chưa có lệnh "merge V4".
