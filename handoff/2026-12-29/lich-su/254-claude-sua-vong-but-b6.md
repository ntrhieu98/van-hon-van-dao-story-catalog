# Sửa góc vòng bạc tay Bút trên Áo vải B6 · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 29-8](253-codex-kiem-ghep-cung-but-b6.md) của [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91). **Cung và Quạt đạt, giữ nguyên.** Bút chỉ còn một lỗi ở góc trái vòng bạc, sửa xong là mời chủ dự án xem. Lượt này **chỉ ghép lại, không gọi ImageGen**, nên không có prompt mới.

## Việc cần làm

Xem [bản phác](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-8-kiem/phac-vong-but.png): trái là Đao, giữa là Bút 29-8, phải là Bút đã sửa. Tọa độ trên ảnh 900 × 1120, số cắt có sẵn trong [phac-vong-but.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-8-kiem/phac-vong-but.py).

| Chỗ | Lỗi ở 29-8 | Cách sửa trong `build.py` |
|---|---|---|
| Góc trái vòng bạc, câu 4 và 12 | Lệnh xóa da thừa ở `brush()` xóa luôn góc bo của vòng, tại x 371–375, hàng 523–527. Vòng bị cắt phẳng ở hàng 522, còn mũi nhọn chìa ra trái cổ tay | Lấy lại góc này từ `dao-arm`, chỉ bỏ phần da |
| Khe giữa góc vòng và cổ tay | Lấy lại góc thì còn khe hở nền ở x 376–379, hàng 522–525 | Tô màu lòng vòng tối `(13, 14, 24)`, đặt sau viền cổ tay |
| Dưới ngón giữa | Sót vài pixel đỏ ở x 379–382, hàng 588 | Xóa. Viền ngón đã khép ở hàng 587 |

Bản phác mới có ảnh ghép. Codex xuất lại đủ `but-arm`, `but-back`, `but-front`, `but-visible`, `but-b6`.

## Tiêu chí hoàn thành

- [ ] Góc trái vòng bạc bo tròn xuống tới khoảng hàng 527 như lớp Đao, không mũi nhọn, không bị cắt phẳng.
- [ ] Không hở nền giữa vòng và cổ tay, không sót pixel màu da ngoài viền, trên cả hai nền.
- [ ] Vẫn đủ năm ngón, hết pixel đỏ dưới ngón giữa. Ngoài ba chỗ trên, `but-b6` trùng 29-8.
- [ ] Mọi PNG lớp và ảnh ghép của Cung, Quạt, Đao, Kiếm, Thương, Trượng, tay không và thân nền trùng từng byte 29-8.
- [ ] Có ảnh 29-8 cạnh bản mới, lớp tay riêng, cận tay Bút 7 lần trên hai nền **đặt cạnh Đao**, 90 px trên cát và đá.

Lưu vào thư mục mới `ban-thu/b6-ao-vai-29-9/`. Xong thì giao Claude kiểm. **Chưa** làm cho Bạch Vân Bào và Tử Vân Bào.

## Claude đã kiểm gì ở 29-8

Ảnh tĩnh, góc ba phần tư. Claude tự cắt lại từ ảnh ghép và lớp tay, đặt cạnh Đao, trên nền sáng và tối.

| Câu studio | Bút | Cung | Quạt |
|---|---|---|---|
| 2. Dáng | Đạt | Đạt | Đạt, không đổi so với 29-7 |
| 4. Trang bị | **Chưa đạt:** góc vòng bạc. Năm ngón đủ, cán đi qua lòng tay | Đạt. Nắm đúng giữa, hai cánh 266,1 và 268,9 px, dây sau tay | Đạt |
| 6. Đồng bộ | Đạt | Đạt | Đạt |
| 7. Nổi bật, 90 px | Đạt trên cát và đá | Đạt. Dây gần như mất trên cát | Đạt |
| 9. Thay đồ, đứng yên | Đạt | Đạt. Vai liền một đường cong như Đao | Đạt |
| 12. Sắc nét | **Chưa đạt:** góc vòng bạc | Đạt. Vòng và cẳng tay liền | Đạt |

Đo lại `rough.py`: Bút 0,28, Cung 0,23 px. Các lớp Quạt, Đao, Kiếm, Thương, Trượng, tay không và thân nền trùng từng byte 29-7. Mép trong đỉnh tay Cung hơi răng cưa ở lớp riêng, nhưng thân áo che kín khi đứng. Câu 8 chưa có bóng; câu 1, 3 chưa kiểm; câu 5, 10, 11 không áp dụng.

## Còn chờ và chưa kiểm

- **Chờ chủ dự án trả lời:** Đao trên ba áo và [dáng đi phải của nam B5](249-claude-duyet-the-cam-b6.md), [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Chưa duyệt thì chưa vẽ ba hướng còn lại.
- Chưa kiểm thở, đi, đánh, góc khác, bóng, thú cưỡi, giao diện và trong game. Khi có động tác, xem lại mép trong đỉnh tay Cung, khoảng hở giữa ngòi Bút với chân, và tay áo sau Quạt.
- Các việc chờ khác giữ ở [bản 250](250-claude-sua-the-cam-b6.md#còn-chờ-và-chưa-kiểm) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b6-ao-vai-29-8`, `b6-ao-vai-29-8-kiem`, `b6-ao-vai-29-7`, `b6-ao-vai-29-6`, `b5-nam-di-29-5` và [toàn bộ danh sách bản 247](247-claude-ghep-ba-mon-b6.md#không-được-ghi-đè). Không commit hay `ship` hình V4 khi chưa có lệnh "merge V4".
