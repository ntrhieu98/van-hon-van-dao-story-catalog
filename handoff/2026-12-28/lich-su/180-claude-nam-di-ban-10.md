# Phase 2 · Nam đi bản 10: tay mới liền với người · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Nhịp tay của [bản 9](179-codex-kiem-nam-di-ban-9.md) **đạt, giữ nguyên**. Chưa đạt vì cánh tay mới trông như của hình khác dán vào. Lần này chỉ sửa nét, màu, cỡ và mép ghép của tay phải, 16 khung. Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Đây là lần sửa thứ hai của lỗi tay.

## Sai ở đâu

[Ảnh đánh dấu lỗi](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/claude/loi.png): cột đầu mỗi hàng là thế đứng đã duyệt, ô có chữ `mau`. Hàng trên còn có thế đứng hướng xuống ở cột 4. Số đo ở [do-tay.txt](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/claude/do-tay.txt).

| Lỗi | Khung | Đo được | Cần đạt |
|---|---|---|---|
| A. Nét viền tay áo và bàn tay quá mảnh, nhạt | Cả 16 | Độ sáng nét ngoài: phải 174–196, xuống 161–191 | Thế đứng: 82 và 58 |
| B. Bàn tay phẳng, nhợt; thế đứng có bóng đỏ cam ở ngón và cạnh tay | Cả 8 hướng phải; hướng xuống nhẹ hơn | Màu da lệch 13–18 hướng phải, 5–8 hướng xuống | Lệch tối đa 6 |
| C. Tay áo hồng hơn thân áo | Hướng xuống, rõ ở 4, 5 | Màu vải lệch tới 6 | Lệch tối đa 4 |
| D. Tay áo hẹp, bàn tay nhỏ, đứng sang đi thấy tay teo lại | Tay áo: phải 0–3, 7; xuống 0–3, 7. Bàn tay: cả hướng phải, xuống 0 và 2 | Tay áo 0,74–0,88 lần, bàn tay 0,61–0,73 lần thế đứng | Tay áo 0,9–1,1. Bàn tay 0,8–1,25 |
| E. Đầu tay áo có viền tròn, trông như khớp búp bê; vai lồi một nấc | Viền: cả hướng phải, xuống 0, 2–6. Nấc: phải 0, 1 | Nhìn bằng mắt | Vai liền như thế đứng |
| F. Mảnh thừa | Phải 0, 1 cạnh ngón cái; phải 1 cạnh cổ tay áo; phải 4, 5 mảnh nâu sau lưng áo; xuống 0 mẩu đai cạnh khuỷu; xuống 0, 1, 7 mảng nâu ở kẽ ngón cái | Vị trí khoanh đỏ trong ảnh | Không còn |
| G. Đuôi tóc răng cưa bậc thang, có lỗ vuông | Cả hướng phải | Nhìn bằng mắt | Mép mềm, ngọn nhọn như thế đứng |

## Cách làm

Có hai hướng nhưng một cách vẽ, phiên chính tự làm, không chia subagent.

1. Chép `v4-nam-di-9/` sang `v4-nam-di-10/`, bỏ `claude/`. Giữ nguyên `tay.csv`, cách đặt khớp trong `arms.py`, chân, đầu, thân, tay trái và nhịp nhún.
2. **A, B, D:** vẽ lại hai sheet tay bằng prompt dưới, giữ dáng từng ô của sheet bản 9. Ảnh 1: sheet bản 9 cùng hướng, [phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/right/arm.png) hoặc [xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-9/down/arm.png). Ảnh 2: tay đã duyệt, [phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/dung/lop/right-tay-phai.png) hoặc [xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/dung/lop/down-tay-phai.png), cắt sát và phóng 3 lần để thấy rõ nét. Đo lại các mốc `pts` trên sheet mới.
3. **B, C:** sau khi tách nền, dời riêng màu da và màu vải về màu trung vị của tay đã duyệt cùng hướng. Đừng dời chung một mức cho cả tay.
4. **A, nếu vẽ lại vẫn nhạt:** làm đậm dải viền trong 2–3 px của lớp tay bằng màu nét của tay đã duyệt. Không viền ở đầu vai.
5. **E:** bỏ nét ở đầu tay áo, cho 30–40 px trên cùng mờ dần vào vai thân áo. Chỉ giữ nếp may mảnh như thế đứng. Đường bao vai ngoài phải là một nét cong liền.
6. **F:** kẽ ngón cái còn sót màu nền sheet nên thành mảng nâu: tách nền cả vùng kín này. Mảnh nâu ở phải 4, 5 nằm sau lưng áo, trước đây bị tay che: xóa khi ghép, **không sửa tệp `leg-*.png`**.
7. **G:** `backing.py` phóng tóc từ vùng cắt rộng 106 px và cắt mép cứng nên có bậc. Dùng lớp [tóc đã duyệt cỡ 1080](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-4/dung/lop/right-toc.png) cho phần đuôi. Phần bị tay che mà lớp này thiếu thì vẽ bù ở cỡ lớn, rồi thu nhỏ với mép mềm.
8. Ghép thử phải 0, 4 và xuống 0, 5 cạnh thế đứng trước. Bốn khung này nhìn cùng một người rồi mới ghép đủ.

Ghi [khối chung](../../../docs/prompt-imagegen.md#khối-chung) lên trước, **bỏ câu "thin delicate outlines… lighten on the lit side"** vì câu này làm nét nhạt đi. Nền `#FF00FF`:

```text
Image 1 = eight isolated right arms in a 4x2 grid: keep every pose, elbow bend, wrist angle, position and cell order exactly. Image 2 = the approved right arm, enlarged: copy its line weight, colors, sleeve width, hand size and hand shading exactly.
Repaint the eight arms of image 1 so that each one looks cut from the same painting as image 2. Only the arms: no body, no hair, no robe.
Outline: one continuous, clearly visible dark indigo-brown line around the whole sleeve, the cuff opening and every finger, as dark and as thick as in image 2, equally strong on the lit side.
Sleeve: a wide flared cuff, as wide as in image 2 compared with the arm length. The same opening width in all eight cells; it does not shrink when the arm swings back.
Hand: the same size and warm skin as image 2, with red-orange shading along the fingers, the knuckles and the edge of the palm. Fingers together, slightly curled, clear flat background visible between thumb and index finger where they separate. All five fingers believable, none missing.
Fabric: warm cream ivory as in image 2, with beige-grey shadows, never pink or lilac.
Top of the sleeve: the cloth simply continues upward past the shoulder, with no outline, no seam and no rounded cap at the top.
Landscape 3:2 sheet, uniform solid #FF00FF background.
```

Hướng xuống thêm: `In cells 1-2 the arm is behind him: the hand may be up to 10% smaller, but it is fully visible below the cuff.` Mục tiêu là có hình riêng cho khung 0 và 1, không mượn ô 2 và 7 nữa.

## Tiêu chí hoàn thành

- [ ] `python3 handoff/2026-12-28/do-tay.py assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10` báo `ok` 16/16. Script đo màu da, màu vải, nét ngoài, bề ngang tay áo và cỡ bàn tay.
- [ ] A–G hết ở cả 16 khung khi phóng 2 lần. Đặt mỗi khung cạnh thế đứng: cùng một nét vẽ.
- [ ] Nhịp tay như bản 9: `joints.txt` lệch `tay.csv` tối đa 12 px, chiều dài tay hướng phải lệch tối đa 4%, bàn tay dịch tối đa 80 px mỗi khung.
- [ ] Vẫn `ok` 16/16 ở [đo vải tím và lỗ hở](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-7/claude/do-manh.py), [đo áo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-6/claude/do-ao.py), [đo nét màu](../do-net-mau.py). `leg-*.png` giống bản 8 từng byte.
- [ ] `so-sanh-1.gif`, `so-sanh-4.gif`, `so-sanh.png` như bản 9 nhưng đặt **bản 9 cạnh bản 10**, và có thế đứng ở đầu mỗi hàng của ảnh `so-sanh.png`. Xóa các ảnh phụ kế thừa từ bản 8 trong thư mục mới để khỏi nhầm.

## Kết quả kiểm bản 9

| Câu studio | Kết quả |
|---|---|
| Sống động, dáng | Đạt: lưng thẳng, thong thả |
| Chuyển động | Đạt trên khung tách. Hướng phải: tay ra sau ở 0, 1, qua hông ở 2 và 7, ra trước ở 3–6, ngược nhịp chân; khuỷu gập dần, cổ tay thả. Claude đặt lại mốc `tay.csv` lên ảnh cuối, vai, khuỷu, cổ tay, ngón đều nằm đúng chỗ. Hướng xuống vung nhẹ, hợp góc nhìn thẳng |
| Trang bị | Không đổi, tay cầm vũ khí giữ thế Phase 1D |
| Đồng bộ | **Chưa đạt**: A–E. Ở ảnh 360 vẫn thấy tay áo hồng, hẹp và viền tròn ở vai |
| Nổi bật | Đạt ở cỡ 90 px trên cỏ, ở cỡ này khó thấy A–G |

**Chưa kiểm:** GIF chỉ xem bằng cách tách khung, chưa xem phát liên tục; chưa chạy trong game. `do-tay.py` mới thử với bản 9 và với chính tay đã duyệt; số bề ngang tay áo phụ thuộc hướng cẳng tay trong `tay.csv`, nên khung nào sát ngưỡng thì xem thêm bằng mắt.

## Tiếp theo

Codex giao Claude kiểm, kèm prompt đã dùng. Đạt thì Claude đưa chủ dự án duyệt Phase 2. Nếu bản 10 còn đúng các lỗi này thì được sửa thêm một lần nữa, sau đó phải giao chủ dự án theo [luật phase](../phase-v4.md#luật).

Chủ dự án chưa chọn giữa bản 8 và bản khung xương cho phần chân; lớp tay mới dùng được cho cả hai. Việc khác giữ theo [bảng trạng thái](../../README.md#việc-và-trạng-thái). Tài liệu từ lượt này chưa commit, Claude `ship` ở lần giao chủ dự án tới.

## Không được ghi đè

`v4-nam-di-8/`, `v4-nam-di-9/`, `v4-nam-di-xuong-2/` và [các bộ đã khóa](175-claude-nam-di-ban-8.md#không-được-ghi-đè). Chưa thay bộ đang dùng, commit hay `ship` hình khi chưa có lệnh "merge V4".
