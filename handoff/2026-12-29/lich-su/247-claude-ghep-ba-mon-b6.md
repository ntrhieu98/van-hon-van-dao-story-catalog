# Ghép lại tay Bút, Cung, Quạt của Áo vải B6 · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 29-5](246-codex-kiem-tay-but-quat-b6.md). **Cán Đao Bạch Vân Bào đạt. Bút, Cung, Quạt chưa đạt**, nên chưa đưa chủ dự án. **Lần này không cần gọi ImageGen:** các phần đã vẽ đủ dùng, chỉ ghép lại. Issue: [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91).

## Kết quả kiểm

Góc ¾, ảnh tĩnh, tọa độ trên ảnh 900 × 1120. Xem [lớp tay và hình ghép bản 29-5](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-5/layers.png).

| Món | Câu | Kết quả |
|---|---|---|
| Đao, Bạch Vân Bào | 4 | **Đạt.** Cạnh cán liền, hết bậc thang |
| Bút | 4 | Đạt bàn tay: đủ bốn ngón ôm cán, hai vòng bạc tách nhau, cán rộng đều |
| Bút | 9, 12 | **Chưa đạt vai.** Tay lệch sang phải nên chìm sau thân. Góc áo ở (438, 303) nhô ra như áo cụt tay, cẳng tay như mọc từ hông. Mép trái tay áo ở hàng 340 là 438, của Đao là 420 |
| Bút | 4 | Gốc bàn tay bị cắt vuông một nấc cạnh cán, dưới ngón út: [cận tay](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-5/but-hand-7x.png) |
| Cung | 9, 12 | Viền đã mượt, nhưng **vai tụt 14 px** sau khi xoay: đỉnh tay ở hàng 316, của Đao là 302. Góc áo cũng nhô ra |
| Quạt | 6, 12 | **Bàn tay nhỏ và nhạt hơn các món khác:** vùng da 39 × 37 px, Bút 54 × 48, Cung 55 × 61. Mất viền tối. Ở B5, tay cầm Quạt to gần bằng tay cầm Cung |
| Quạt | 12 | Bắp tay mảnh hơn Đao 14 tới 24% ở hàng 340, 360, 380 |

Bốn thế Kiếm, Thương, Trượng, tay không và Đao Áo vải giữ nguyên theo `check.py`. Câu 1, 3, 5, 8, 10, 11 và phần chuyển động chưa kiểm hoặc không áp dụng.

## Việc cần làm

Claude đã ghép thử bằng [ghep-thu.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-5/claude-kiem/ghep-thu.py) và soi đạt bằng mắt: [lớp tay và hình ghép](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-5/claude-kiem/ghep-thu.png), [Bút và Quạt 7 lần](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-5/claude-kiem/can-tay-7x.png), [90 px trên cát và đá](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-5/claude-kiem/ghep-thu-90.png). Đưa đúng số trong script này vào `build.py` của bản mới rồi xuất đủ bộ lớp.

| Món | Cách ghép |
|---|---|
| Bút | Giữ nguyên tay, cỡ và góc. **Dời cả tay lẫn Bút sang trái 18 px**, điểm nắm mới là (335, 435). Lót đỉnh vai của tay không dưới tay áo. Xóa que theo đa giác, không cắt vuông vào gốc bàn tay |
| Cung | Giữ bàn tay, cung và dây. Lấy vai của tay không tới hàng 345, trượt mềm phần bắp tay về khớp vai, tắt dần tới hàng 440, tính ở cỡ gấp 4 |
| Quạt | Dùng **bàn tay thứ hai trong [new.png](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-5/new.png)**, cỡ 0,335 như Bút, kèm vòng bạc bên trái. Cánh tay từ `trace.png` phóng 0,41, xoay 5°, nằm sau quạt. Giữ nguyên quạt và tua |

Quạt che gần hết cánh tay, nên bắp tay chỉ cần sai tối đa 15% so với Đao, thay mức 10% của bản 245. Cung được phép trượt mềm như trên, không dời từng hàng theo số nguyên của ảnh gốc.

## Tiêu chí hoàn thành

- [ ] Bút, Cung: đỉnh vai liền với áo, không còn góc áo nhô ra, xem ở 3 lần trên nền sáng và tối.
- [ ] Bút: thấy bắp tay, khuỷu, cẳng tay có hai vòng bạc. Gốc bàn tay còn viền, không có nấc vuông. Ngòi không chạm mặt và tóc.
- [ ] Quạt: vùng da rộng 46 tới 56 px, viền tối liền, đủ ngón cái. Không sót vòng bạc giả bên phải, không lộ góc cẳng tay dưới cổ tay.
- [ ] Lớp tay riêng của ba món không còn vệt que hồng, đốm rời hay đường nối mờ trên cẳng tay.
- [ ] Độ gồ viền Bút, Cung mức 95% tối đa 0,4 px theo `rough.py`. Bản ghép thử đo được 0,25 và 0,27.
- [ ] Quạt, tua, Bút, cung và dây giữ hình, cỡ và góc bản 29-5. Đao và bốn thế kia trùng từng byte.
- [ ] Có ảnh cạnh B5, lớp tay riêng bốn món, cận tay 7 lần của Bút, Cung, Quạt trên hai nền và 90 px trên cát, đá.

Lưu vào thư mục mới `ban-thu/b6-ao-vai-29-6/`. Không đổi Bạch Vân Bào và Tử Vân Bào. Phiên chính tự làm, không chia subagent. Xong thì giao Claude kiểm. Đạt thì Claude mời chủ dự án xem **trước khi** làm Bút, Cung, Quạt cho hai áo kia.

## Còn chờ và chưa kiểm

- **Chờ chủ dự án duyệt:** [dáng đi phải của nam B5](242-claude-duyet-ba-ao-va-dang-di.md), [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Chưa duyệt thì chưa vẽ ba hướng còn lại.
- B6 chưa kiểm thở, đi, đánh, góc khác, bóng, thú cưỡi, giao diện và trong game.
- Tay Đao của Bạch Vân Bào có một vệt sáng rộng 1 px ở mép trái bàn tay, có từ bản cũ, không thấy ở 90 px. Chưa cần sửa.
- Các mục chờ kiểm chung, phase bị chặn và việc chờ duyệt giữ ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), kể cả [ba đề xuất game chưa đăng](221-codex-trang-bi-12-o.md#đề-xuất-cho-repo-game-chưa-đăng).

## Không được ghi đè

`b6-ao-vai-29-5` (kể cả `claude-kiem/`), `b6-bay-mon-29-6`, `b6-tu-van-bao-29-4` và [toàn bộ danh sách bản 245](245-claude-sua-tay-but-quat-b6.md#không-được-ghi-đè). Không commit hay `ship` hình V4 khi chưa có lệnh "merge V4".
