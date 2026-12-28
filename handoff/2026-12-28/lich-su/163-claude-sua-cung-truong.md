# Phase 1D · Sửa dây Cung và màu vàng của Trượng · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bảy vũ khí V4](162-codex-kiem-bay-vu-khi-v4.md): **Kiếm, Đao, Thương, Bút, Quạt đạt; Cung và Trượng mỗi món còn một lỗi**. Sửa hai lỗi này là xin duyệt được. Issue: [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58), [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74).

## Việc cần làm

Cả hai làm bằng script trên ảnh đã có, **không cần ImageGen**. Chỉ có hai phần nên không chia subagent.

Chép `v4-vu-khi-2/` sang `v4-vu-khi-3/` (bỏ `claude-kiem/` và `scratch/`), sửa hai tệp ở đó rồi ghép lại Cung và Trượng, dựng lại ảnh kiểm chung.

### 1. Cung: dây gần như biến mất ở cỡ trong game

- **Thấy gì:** hướng phải, trái và xuống, đủ 8 khung. [Ảnh cỡ trong game phóng 6 lần](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/claude-kiem/day-cung-co-game.png), từng cặp cũ rồi mới: đoạn dây qua áo trắng mất hẳn, đoạn trên cỏ và đá chỉ còn vệt mờ. Không còn dây thì cây cung trông như dải lụa.
- **Vì sao:** dây trong `cung.png` là một cột kem sáng `#fffcd5` kẹp giữa hai cột viền xám, cả thảy khoảng 1,3 px trên khung 360. Thu nhỏ thì kem và xám hòa vào nhau thành màu áo.
- **Sửa:** thay cả ba cột bằng một dây **một màu đặc**, xanh xám đậm khoảng `#4c5775`, rộng 5–6 px trên ảnh gấp 3, tức 1,7–2 px trên khung 360. Dây thẳng, liền, hai đầu chạm đầu cánh cung. Phần nới rộng đi về phía cánh cung để bề ngang vẫn trong 36–42 px. Không sửa cánh cung, cán, điểm nắm.

### 2. Trượng: vàng ngả đồng

- **Thấy gì:** đặt cạnh nhau, [Trượng ra màu đồng, ba món kia ra vàng](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/claude-kiem/mau-vang.png). Hue giữa của phần kim loại là 24; Kiếm 37, Đao 38, Thương 36, Cung 37, Bút 34.
- **Sửa:** chỉ trên điểm ảnh kim loại (hue 8–50, độ đậm trên 0,25), xoay hue thêm khoảng 12–13 độ để hue giữa về 35–39, giữ nguyên sáng tối. So bằng mắt với Đao, còn xỉn thì tăng nhẹ độ đậm. Không đổi ngọc lục, cán tím, viền.

## Tiêu chí hoàn thành

- [ ] Ở cỡ trong game, thấy dây Cung thành một đường liền từ đầu này sang đầu kia trên cỏ, đường đá và áo trắng, ở cả ba hướng. Chỗ dây đi qua tóc hoặc đai tối thì được phép chìm.
- [ ] Dây không cắt qua ngón, không chạm nắm tay ở cả 8 khung.
- [ ] Hue giữa phần kim loại của Trượng 35–39; đặt cạnh Đao và Thương thấy cùng một thứ vàng.
- [ ] [Đo nét màu](../do-net-mau.py) hai món vẫn `ok`, không viền hồng, số đo dài ngang vẫn trong [bảng số đo](161-claude-ve-sau-vu-khi.md#số-đo-từng-món).
- [ ] Đủ 168 khung, trái là ảnh lật của phải. **120 khung của năm món đạt giống `v4-vu-khi-2` từng byte.**

**Kèm khi giao lại Claude:** ảnh dây Cung cỡ trong game phóng 6 lần, trước và sau, trên cỏ và đá; ảnh Kiếm, Đao, Thương, Trượng cạnh nhau; ảnh bảy món, ảnh trước và sau, GIF quay người thường và chậm ¼, `vi-tri.csv` như lượt trước.

## Studio game review

| Câu | Kết quả |
|---|---|
| 1. Sống động | Chưa xem GIF phát liên tục. Trên khung rời, nhịp thở giữ như bản đã duyệt |
| 2. Dáng | Đạt, [xem cả người](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/claude-kiem/ca-nguoi.png) |
| 3. Chuyển động | Đạt trên khung rời: tay và vũ khí dịch cùng nhau. Đi, đánh thuộc phase sau |
| 4. Trang bị | Đạt cả bảy món, hai hướng, 8 khung: tay ôm khít, cán vào và ra khỏi tay thẳng hàng, chấm nâu đỏ ở Kiếm đã hết. Ảnh `tay-<món>-<hướng>.png` trong `v4-vu-khi-2/claude-kiem/` |
| 5. Thú cưỡi | Không áp dụng |
| 6. Đồng bộ | **Chưa đạt ở Trượng** (vàng). Nét và độ chi tiết của bảy món liền với nhau và với người, thế cầm Kiếm, Đao hợp với Đạo Ảnh |
| 7. Nổi bật | **Chưa đạt ở Cung** (dây). Sáu món kia nhận ra ngay trên cỏ và đá |

## Đã xét và bỏ qua, không sửa

Ba subagent còn nêu các điểm sau. Claude đối chiếu thì mọi lớp tay của Bút, Cung, Quạt, Thương, Trượng giống `v4-nam-cam-7` từng byte, nên không phải lỗi của lượt này:

- Mép tay áo, mu bàn tay ở Thương, Trượng: soi từng điểm ảnh không có chấm hồng hay đường ghép.
- Bút xuống: bầu lông nằm trước lọn tóc sau vai, [giống bản trước](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/claude-kiem/but-xuong-truoc-sau.png). Ngòi không chạm tóc.
- Mép da ở cổ tay Cung xuống, vải kem dưới cổ tay Quạt: có từ các bản tay trước, không thấy ở cỡ trong game.

## Đã kiểm và chưa kiểm

- Claude tự đo bằng [script riêng](../../../assets/imagegen/sheets/characters/ban-thu/v4-vu-khi-2/claude-kiem/check.py): đủ 168 khung, 56 khung trái là ảnh lật của phải, đáy thấp nhất y 316, không điểm hồng, `vi-tri.csv` chỉ đổi điểm nắm và số đo.
- **Chưa xem GIF phát liên tục và chưa chạy trong game.** [Game #319](https://github.com/giathanh/van-hon-van-dao/issues/319) chờ #74 đóng, #74 chờ chủ dự án duyệt Phase 1D.

## Tiếp theo

Claude kiểm Cung và Trượng. Đạt thì xin chủ dự án duyệt Phase 1D một lần, rồi mới mở [Phase 2](../phase-v4.md#các-phase). Việc khác giữ theo [bảng trạng thái](../../README.md).

## Không được ghi đè

`v4-vu-khi-2/`, `v4-vu-khi-1/`, `v4-nam-cam-7/`, `v4-nam-cam-6/`, [các tệp trong bản 156](156-claude-sua-cung-but.md#không-được-ghi-đè) và `src/client/trang-suc/` của repo game. Chưa thay bộ đang dùng hay `ship` hình khi chưa có lệnh "merge V4".
