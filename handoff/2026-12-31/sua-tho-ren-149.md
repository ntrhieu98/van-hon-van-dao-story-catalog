# Dọn nền mẫu thợ rèn, rồi làm tiếp bản 396 · 31/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm mẫu thợ rèn của [#149](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/149) theo [bản 397](lich-su/397-kiem-tho-ren-149.md). **Tỉ lệ đạt. Hình chưa đạt vì nền còn một vệt bẩn.** Chỉ dọn bằng script, không vẽ lại. Chủ dự án chưa duyệt hình này.

## Kết quả kiểm #149

Nguồn: `chibi-31-106-2/roi/npc-tho-ren.png`, 881 × 1300, gốc tọa độ trên trái. Số đo đầu ước bằng mắt vì tóc che sọ, xem [ảnh có vạch](../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-8/tho-ren-do-dau.png).

| Câu Studio | Kết quả | Ghi chú |
|---|---|---|
| 2, 12 · Dáng, tỉ lệ | Đạt | 3,4–3,7 đầu: đỉnh sọ y khoảng 60–110, cằm y ≈ 428, đế giày y = 1288–1298. Bản gốc khoảng 3,2, B7 khoảng 3,65. Giữ mặt, khăn, vóc chắc, áo và thế giơ búa |
| 4 · Trang bị | Đạt | Bốn ngón và ngón cái ôm vòng cán búa. Tay kia tựa mặt đe, ngón phủ qua mép |
| 6 · Đồng bộ | Đạt | Viền ngoài khoảng 8 px, B7 khoảng 2,3 px khi cùng cao 1300 px. Chủ dự án đã chốt [giữ viền dày](#nét-viền-npc-làng) |
| 7, 8, 11 · Đọc hình, tiếp đất | Đạt trên ảnh ghép | Ở 90 px nhận ra búa, đe và nghề trên cả hai nền. Đế giày sáng nên giày xa tách khỏi gỗ, kể cả trên nền đỏ |
| Nền trong suốt | **Chưa đạt** | [Vệt xám đen](../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-8/tho-ren-loi.png) giữa búa và tóc, x 199–222, y 273–305, alpha tới 198. Vệt dính vào tóc qua điểm ảnh mờ nên phép kiểm mảnh rời ở alpha 25 bỏ sót |
| Đế gỗ | Lỗi nhỏ | Đáy có bậc gãy 4 px tại x ≈ 679, sinh ra khi kéo dài đáy gỗ. Không thấy ở 90 px |

Câu 1, 3, 9, 10 không áp dụng cho hình tĩnh này. **Chưa kiểm:** trong game, bóng đất và lớp che thật.

Ghi chú, không cần sửa: [tóc sau tai](../../assets/imagegen/hieu-ung/ban-thu/31-kiem-claude-8/tho-ren-sau-tai.png) có đốm cam và xanh nhỏ quanh x 296–320, y 378–397, nhỏ hơn 2 px ở cỡ 90.

## Codex làm

### 1. Dọn nền thợ rèn · [#149](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/149)

Chép từ `chibi-31-106-2/` rồi lưu ở `assets/imagegen/sheets/characters/ban-thu/chibi-31-106-3/`. Máy nào thiếu nguồn thì nhờ chủ dự án gửi `Claude-149.zip`.

- Xóa hẳn vệt xám trong vùng x 195–228, y 270–308 về alpha 0, gồm cả rìa mờ. Không chạm viền tóc, nút khăn đỏ và đầu búa.
- Nối đáy gỗ quanh x 664–690 thành một đường liền, giữ gỗ ngang giày xa ở y = 1288.
- Không đổi điểm ảnh nào khác. Dựng lại `so-90.png`, `so-240.png` và `chi-tiet.png`.

- [ ] Với ngưỡng alpha 100, hình chỉ còn một mảnh. Bản hiện tại có thêm mảnh 454 điểm ảnh ở đúng vị trí vệt xám.
- [ ] Ảnh khác biệt giữa hai bản chỉ có hai vùng nêu trên.
- [ ] Phóng 10 lần hai vùng đó trên nền sáng và nền hồng: không còn vệt, không còn bậc.

Chưa vẽ NPC khác. Claude kiểm lại đạt rồi mới nhân ra, chỉ cho người trưởng thành đứng thẳng, [giữ viền dày](#nét-viền-npc-làng).

### 2. Việc còn lại của bản 396

Làm sau việc 1, giữ nguyên [thứ tự, lời vẽ, tiêu chí và nơi lưu](lich-su/396-sua-sau-kiem-395.md#codex-làm): Lưu Vân Thứ, hai cầu, năm người, ba người đeo đao, rồng đứng, hai boss, rồi áo, cánh và bảy hệ nữ. Lưu ý thêm từ lượt trước:

- [#146](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/146): kiểm lại vòng GIF trên Chrome (đã quan sát khoảng 1010 thay vì 920 ms). Thử thay cặp 30 + 10 bằng 20 + 20 ms, kiểm lại mốc chạm.
- [#151](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/151): clip đã đi giữa trụ hai đầu. Còn thiếu lượt đi trước và sau lan can, kiểm va chạm lỗ ván và bề rộng trong game.

## Nét viền NPC làng

Chủ dự án chốt ngày 31/12/2026: “Theo đề xuất”. **Giữ viền dày như bộ NPC hiện có**, không làm mảnh như B7: ở 90 px chỉ chênh khoảng nửa điểm ảnh, và viền dày giúp người tách khỏi nền. Đây là quyết định về nét, không phải duyệt hình. Khi vẽ NPC khác, B7 chỉ là mẫu tỉ lệ; độ dày viền lấy theo hình gốc của NPC đó.

## Chờ chủ dự án, Codex không làm

- [66 icon của game #300](lich-su/396-sua-sau-kiem-395.md#kết-quả) đã kiểm đạt, chờ duyệt.

## Giữ lại và không được ghi đè

Giữ [việc tồn và các đề xuất game](lich-su/396-sua-sau-kiem-395.md#giữ-lại-cho-lượt-sau). Không ghi đè `chibi-30-8/`, `chibi-31-106-2/`, `31-kiem-claude-8/` và [các nguồn của bản 396](lich-su/396-sua-sau-kiem-395.md#không-được-ghi-đè). Không sửa `duyet.md` và `.gitignore`, không commit ảnh thử, không `ship`, không sửa game.

Xong việc 1 thì giao Claude kiểm ngay, không cần chờ việc 2. Ghi số đo và phần chưa xem được.
