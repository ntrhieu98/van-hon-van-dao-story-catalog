# Phase 2 · Sửa nam đi bản 7, rồi thử theo khung xương · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 6](172-codex-kiem-nam-di-ban-6.md): **chưa đạt, còn gần**. Giày, ủng, vạt áo và cách cầm vũ khí đã ổn. Còn màu áo và các mép ghép. Đây là lần sửa thứ hai, còn lỗi cũ sau lần thứ ba thì giao chủ dự án. Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54).

Làm hai việc theo thứ tự, phiên chính tự làm, xong cả hai mới giao Claude:

1. **Bản 7:** sửa G–L bằng script, **không vẽ lại hình**.
2. **[Bản khung xương hướng phải](../nam-di-khung-xuong.md):** dùng lại script đã sửa ở việc 1.

## Việc 1 · Bản 7

**[Ảnh lỗi, đánh chữ G–L](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-6/claude/loi-ban-6-con-lai.png)**. Chép `v4-nam-di-6/` sang `v4-nam-di-7/`, bỏ `claude/`.

| Lỗi | Hướng · khung | Nguyên nhân | Sửa |
|---|---|---|---|
| **G.** Áo dưới đai và quần ngả hồng tím; đứng sang đi thấy đổi màu | Phải · cả 8. Xuống · 0, 1, 3 rõ nhất, rồi 7, 6, 2 | Bóng vải ám màu nền hồng của hình vẽ. `tune()` chỉ khớp phần vải sáng (`g>174`) nên bóng giữ nguyên sắc tím | Đổi màu vải theo độ sáng: mỗi mức sáng lấy màu tương ứng trên áo thế đứng, giữ nguyên độ sáng và nếp. Chừa viền, hoa văn xanh và da |
| **H.** Nấc trắng ở vai, cạnh tay áo; mép vai có chấm trắng | Phải · 3–6 rõ nhất, chấm ở cả 8. Xuống · 3–5 | Mảnh vai `cap` cắt ngang ở y 404 (xuống: 445) và đứng yên, còn cánh tay thì xoay | Bỏ nhát cắt ngang. Chỉ giữ `cap` ở phía trong đường may vai và cho mờ dần vào cánh tay; phía tóc không để lộ `cap` hay mép áo của lớp thân |
| **I.** Tóc cắt bậc; chấm đen rời ở mép; đuôi tóc cụt, có mẩu rời cạnh đai | Xuống · bậc ở 1, 2, 5, 6, chấm ở cả 8. Phải · 0, 1, 2, 6, 7 | Xuống: xoay tóc rồi xóa thẳng từ y 351 trở lên; viền tóc cũ còn trong lớp thân. Phải: đa giác trong `locks()` cắt chéo đuôi tóc | Xuống: hòa dần tóc xoay với tóc đứng yên như hướng phải đang làm. Phải: lấy trọn đuôi tóc từ `edit0`, ngọn thon mềm. Xóa viền tóc cũ khỏi lớp thân ở cả hai hướng |
| **K.** Viền cam của dải lưng đứt thành nét gạch | Cả hai · cả 8 | `clean()` xóa mọi điểm `g>143`, trúng cả viền cam sáng | Lọc nền trắng quanh dải theo khối liền, không theo ngưỡng màu. Viền liền từ đai tới mũi dải |
| **L.** Mẩu tím dính mép sau áo | Phải · 7, quanh x 500, y 600 | Sót nền hồng | Xóa, mép áo trơn |

Giữ nguyên mọi thứ khác của bản 6: hình chân, vạt áo, giày, ủng, nhịp nhún, góc tay, vị trí vũ khí.

### Tiêu chí bản 7

- [ ] [Script đo áo và mẩu rời](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-6/claude/do-ao.py) báo `ok` 16/16. Trong thư mục bản 7 chạy `python3 ../v4-nam-di-6/claude/do-ao.py .`. Sắc tím không quá thế đứng 4, phần bóng không quá 8, không còn mẩu rời. [Bản 6](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-6/claude/do-ao.txt): 0/16.
- [ ] G–L hết ở cả 16 khung, xem `lop/walk-*.png` cỡ 1080 phóng 2 lần, và xem lại ở cỡ 360.
- [ ] Viền xanh, hoa văn, da và mặt không đổi màu so với bản 6.
- [ ] Vẫn đạt như bản 6: giày và ủng lệch tối đa 8, [đo nét màu](../do-net-mau.py) `ok` 16/16, chân y 314, chân trụ lùi 16–20 px.
- [ ] Ảnh cắt đúng 12 ô của ảnh lỗi để so trước và sau. Chép [loi.py](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-6/claude/loi.py) sang `v4-nam-di-7/claude/` rồi chạy, script tự lấy khung của bản 7.

## Việc 2 · Bản khung xương

Theo [bàn giao riêng](../nam-di-khung-xuong.md), đã đổi sang chép script từ bản 7 và so với bản 7. Tiêu chí G–L áp dụng cho cả bản này.

## Kết quả kiểm bản 6

| Câu studio | Kết quả |
|---|---|
| Sống động, dáng | Đạt: đi thong thả, lưng thẳng, tay trái chắp sau |
| Chuyển động | Đạt trên khung tách từ GIF: đổi chân rõ ở cỡ 90 px, vạt áo hai nửa bước đã cùng nhịp |
| Trang bị | Đạt với Kiếm, Thương, Quạt: tay nắm đúng cán, Thương hết rụt vai, không chạm đất |
| Đồng bộ | Chưa đạt: G |
| Nổi bật | Đạt trên cỏ và đá. H, I, K thấy được ở cỡ 360, gần như mất ở cỡ 90 px |

A–D của bản 5 đã hết. E và F còn lại một phần, nay là K, H và I.

**Chưa kiểm:** Claude xem GIF bằng cách tách khung, chưa xem phát liên tục, chưa xem trong game. Bốn vũ khí còn lại (Đao, Cung, Trượng, Bút) chưa ghép vào khung đi.

## Tiếp theo

Codex giao Claude kiểm cả hai bản. Đạt thì Claude đưa chủ dự án **chọn bản 7 hay bản khung xương**, rồi mới mở [Phase 3](../phase-v4.md). Việc khác giữ theo [bảng trạng thái](../../README.md#việc-và-trạng-thái). Tài liệu từ lượt duyệt Phase 1D tới nay chưa commit, Claude `ship` ở lần giao chủ dự án tới.

## Không được ghi đè

`v4-nam-di-5/`, `v4-nam-di-6/` (kể cả `claude/`), `guide*.png`, `khop.csv` và `claude/` của `v4-nam-di-xuong-1/`, cùng [các bộ trong bản 169](169-claude-nam-di.md#không-được-ghi-đè). Chưa thay bộ đang dùng hay `ship` hình khi chưa có lệnh "merge V4".
