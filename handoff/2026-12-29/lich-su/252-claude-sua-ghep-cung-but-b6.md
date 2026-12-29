# Sửa chỗ ghép Cung và Bút trên Áo vải B6 · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 29-7](251-codex-kiem-the-cam-b6-7.md) của [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91). **Ba thế cầm đều đúng hướng, giữ nguyên.** Quạt đạt. Cung và Bút còn lỗi ở khâu cắt, ghép nên chưa mời chủ dự án xem. Lượt này **chỉ ghép lại, không gọi ImageGen**, nên không có prompt mới.

## Việc cần làm

Theo [bản phác: trái là 29-7, phải là đã sửa](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-7/claude-kiem/phac-ghep.png) và [toàn thân: Cung 29-7, Cung sửa, Bút sửa](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-7/claude-kiem/phac-toan-than.png). Số cắt và thứ tự lớp ở [phac-ghep.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-7/claude-kiem/phac-ghep.py), dùng lại được cho `build.py`. Tọa độ trên ảnh 900 × 1120.

| Món | Lỗi ở 29-7 | Cách sửa |
|---|---|---|
| Cung, vai | Đỉnh tay áo bị cắt vát từ (400, 352) tới (435, 312). Góc áo nhô ra thành bậc ở (439, 303), thấy được ở ảnh toàn thân. Câu 9, 12 | Lấy chỏm vai của `dao-arm` 29-6, chuyển mềm sang tay gập của `but-arm` 29-6 trong hàng 336 tới 350. Hai mép ngoài trùng nhau ở đó |
| Cung, cổ tay | Vòng bạc cao hơn cẳng tay khoảng 4 px, tạo bậc ở (372, 464). Câu 4 | Dời bàn tay xuống 4 px, tâm nắm tay thành (334, 440) |
| Cung, điểm nắm | Đoạn quấn xanh lộ khoảng 12 px trên tay, 3 px dưới tay, nên mắt vẫn thấy nắm lệch. Đây đúng là điều chủ dự án chê. Câu 4 | Dời cung (1, 8). Đoạn xanh lộ gần bằng nhau, hai đầu cách tâm tay 266,0 và 266,4 px. Bản 29-7 đo được 270,0 và 262,4 |
| Bút, ngón | Đầu ngón trỏ ló ra dưới cán ở (384, 595) như một mẩu rời, nhìn thành sáu ngón. Câu 4 | Xóa mẩu đó. Ngón trỏ kết thúc sau cán, còn đủ năm ngón. Giữ nguyên viền ngón giữa |
| Bút, vòng bạc | Hai góc dưới bị cắt cụt, còn gai nhọn ở (371, 522). Câu 12 | Cắt `dao-arm` theo mép dưới thật của vòng. Dọn nốt vệt da nhỏ còn sót ở (374, 524), bản phác chưa dọn |

Bản phác chưa xuất lớp riêng và chưa cập nhật `cung-visible`, `but-visible`. Codex làm đủ hai phần này.

## Tiêu chí hoàn thành

- [ ] Cung: vai liền một đường cong với áo như lớp Đao, không góc nhô, không nét đen thừa giữa vai. Xem cả lớp tay riêng.
- [ ] Cung: vòng bạc và cẳng tay liền mép trên và dưới, không bậc quá 1 px, không gai.
- [ ] Cung: đoạn quấn xanh lộ trên và dưới tay chênh tối đa 3 px. Hai đầu cung cách tâm tay chênh tối đa 3%. Dây vẫn đi sau cẳng tay, không chạm mặt và tóc.
- [ ] Bút: đếm đúng năm ngón, không mẩu rời. Vòng bạc đủ hai góc dưới, không hở nền ở cổ tay trên cả hai nền.
- [ ] Độ gồ viền tay Bút và Cung mức 95% tối đa 0,4 px theo `rough.py`.
- [ ] Quạt, Đao, Kiếm, Thương, Trượng, tay không và thân nền trùng từng byte 29-7.
- [ ] Có ảnh 29-7 cạnh bản mới, lớp tay riêng, cận tay 7 lần trên hai nền, **cận vai Cung 5 lần**, 90 px trên cát và đá.

Lưu vào thư mục mới `ban-thu/b6-ao-vai-29-8/`. Phiên chính tự làm, chỉ có hai món. Xong thì giao Claude kiểm, đạt thì Claude mời chủ dự án xem. **Chưa** làm cho Bạch Vân Bào và Tử Vân Bào.

## Claude đã kiểm gì ở 29-7

Góc ba phần tư, ảnh tĩnh. Đã mở lại ảnh Bút của Vương Giả Vinh Diệu, Cung của Where Winds Meet và Quạt của Nghịch Thủy Hàn trong [bảng tham khảo](250-claude-sua-the-cam-b6.md#game-thật-làm-thế-nào).

| Câu studio | Bút | Cung | Quạt |
|---|---|---|---|
| 2. Dáng | Đạt, tay buông, ngòi chúc xuống như ảnh game | Đạt | Đạt, tay gần trục giữa thân |
| 4. Trang bị | **Chưa đạt:** mẩu ngón rời | **Chưa đạt:** nắm lệch đoạn quấn, bậc ở cổ tay | Đạt |
| 6. Đồng bộ | Đạt | Đạt | Đạt |
| 7. Nổi bật, 90 px | Đạt trên cát và đá | Đạt, đếm được hai cánh. Dây gần như mất trên cát | Đạt |
| 9. Thay đồ, đứng yên | Đạt | **Chưa đạt:** hở góc vai | Đạt |
| 12. Sắc nét | **Chưa đạt:** vòng bạc cụt góc | **Chưa đạt:** viền vai bị cắt vát | Đạt |

Đo lại `rough.py`: Bút 0,28, Cung 0,31 px. Script chỉ đo hàng 320 tới 390 ở mép trái nên không bắt được bậc vai. Đao, Kiếm, Thương, Trượng, tay không và thân nền trùng từng byte 29-6. Câu 8 chưa có bóng để kiểm; câu 5, 10, 11 không áp dụng.

## Còn chờ và chưa kiểm

- **Chờ chủ dự án trả lời:** Đao trên ba áo và [dáng đi phải của nam B5](249-claude-duyet-the-cam-b6.md), [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Chưa duyệt thì chưa vẽ ba hướng còn lại.
- Chưa kiểm thở, đi, đánh, góc khác, bóng, thú cưỡi, giao diện và trong game. Khi đi cần xem lại khoảng hở giữa ngòi Bút với chân, và tay áo sau Quạt khi quạt rời chỗ.
- Các việc chờ khác giữ ở [bản 250](250-claude-sua-the-cam-b6.md#còn-chờ-và-chưa-kiểm) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b6-ao-vai-29-7` (kể cả `claude-kiem/`), `b6-ao-vai-29-6`, `b5-nam-di-29-5` và [toàn bộ danh sách bản 247](247-claude-ghep-ba-mon-b6.md#không-được-ghi-đè). Không commit hay `ship` hình V4 khi chưa có lệnh "merge V4".
