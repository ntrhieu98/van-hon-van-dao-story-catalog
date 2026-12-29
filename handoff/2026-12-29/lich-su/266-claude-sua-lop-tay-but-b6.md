# Sửa lớp cánh tay và cổ tay Bút trên ba áo B6 · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude kiểm [bản 265](265-codex-kiem-but-cheo-b6.md): thế cầm và cây bút đạt, còn **hai lỗi ghép**. Ghép lại bằng script, **không vẽ thêm bằng ImageGen**. Lỗi 1 do Claude: thứ tự lớp ghi ở [bản 264](264-claude-sua-the-cam-but-b6.md#thế-cầm-mới) sai, mục dưới thay cho dòng đó.

Issue: [#91](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/91). Ảnh kiểm nằm trong `assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-11/claude-kiem/`, chỉ có trên máy.

## Lỗi 1: cánh tay đè lên ngực và vai giáp

[Ảnh so sánh](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-11/claude-kiem/thu-tu-lop.png): cột 1 là bản nộp, cột 2 là thử đúng lớp, cột 3 là tay không đã có.

- **Áo vải:** bắp tay phồng như quả bóng, che mất cổ áo chéo và đường may vai. Nhìn thấy ngay khi xem cả người.
- **Bạch Vân Bào, Tử Vân Bào:** tay áo che hai lớp dưới của vai giáp.

Trong hình tay không, cánh tay nằm **sau** thân. Claude ghép `tay-khong-arm` rồi `base` thì trùng hoàn toàn `tay-khong-b6` ở cả ba áo. Thứ tự đúng, từ dưới lên:

1. `but-back`: phần cánh tay ngoài vùng trước.
2. Thân: `base`, riêng Bạch Vân Bào là `but-base`.
3. `but-weapon`.
4. `but-front`: phần cánh tay trong vùng trước, là `y >= 560`, hoặc `y >= 500` và `x < 410`.

Hai phần bù nhau, không chồng, nên mép không bị đậm gấp đôi. Vùng trước không đụng chỗ tay nằm sau thân, và chứa đủ chỗ tay che bút. Claude đã thử, vai trở lại đúng: [toàn thân ba áo](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-11/claude-kiem/thu-ca-hai.png).

## Lỗi 2: viền cổ tay đứt ở chỗ nối

[Cổ tay phóng 12 lần](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-11/claude-kiem/co-tay.png): cột 1 là tay không, cột 2 là bản nộp, cột 3 là lớp tay trên nền hồng.

Bàn tay mới rộng hơn cổ tay cũ 2–5 px ở chỗ nối, nên hai viền lệch nhau và cùng mờ đi khi hòa.

| Áo | Chỗ lỗi |
|---|---|
| Cả ba | Mép trái cổ tay, khoảng y 540–550: viền tối mất, còn một vệt mờ trên cán |
| Bạch Vân Bào | Mép phải, khoảng (402–407, 541–552): bàn tay phình ra thành bậc, viền nhòe vào lớp lót xanh |

Mép da đo theo màu, tính bằng px:

| y | Áo vải cũ | Bạch Vân Bào cũ | Tử Vân Bào cũ | Tay mới |
|---|---|---|---|---|
| 541 | 376–403 | 371–399 | 376–403 | 373–403 |
| 547 | 373–405 | 369–401 | 373–404 | 369–405 |
| 553 | 370–406 | 367–402 | 371–405 | 366–407 |
| 559 | 368–406 | 366–403 | 368–404 | 363–407 |

Cách làm: co ngang phần trên của `but-hand` cho hai mép trùng mép cổ tay cũ của từng áo ở chỗ nối, rồi giãn dần về cỡ gốc trước y 580. Từ y 580 trở xuống giữ nguyên bàn tay, vì ngón và cán đã khớp.

- **Làm mượt mép trước khi co:** khớp mỗi mép bằng một đường thẳng hoặc đường cong trơn theo y. Claude thử co theo mép đo từng hàng thì [viền bị răng cưa](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-11/claude-kiem/noi-co-tay.png), cột 2. Đừng chép cách đó.
- **Bạch Vân Bào:** khi tay hẹp lại, chỗ hở bên phải phải lấy lớp lót xanh và viền tay áo từ `tay-khong-arm`, không để thủng nền.
- Bàn tay riêng cho từng áo được phép khác nhau trên y 580. Dưới đó phải trùng nhau.

[Script Claude đã thử](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-29-11/claude-kiem/thu.py) có sẵn phần chia lớp ở lỗi 1.

## Cách làm

Làm Áo vải trước, đạt rồi ghép hai áo còn lại. Không cần subagent. Lưu vào `b6-ao-vai-29-12/`, `b6-bay-mon-29-10/`, `b6-tu-van-bao-29-7/`, chép nguyên từ `b6-ao-vai-29-11`, `b6-bay-mon-29-9`, `b6-tu-van-bao-29-6` rồi chỉ thay `but-arm`, `but-front`, `but-back`, `but-hand`, `but-visible`, `but-b6` và các bảng `but-*`. Không chép `claude-kiem`.

## Tiêu chí hoàn thành

- [ ] Vùng vai và ngực (360–660, 260–500) của `but-b6` trùng `tay-khong-b6` cùng áo, trừ chỗ bút đi qua và vài điểm mép lệch do làm tròn alpha.
- [ ] Viền tối cổ tay liền một nét ở cả hai mép, không bậc, không răng cưa, không vệt mờ, không thủng nền. Xem 12 lần trên nền sáng, tối và hồng.
- [ ] Ghép lại `but-back`, thân, `but-weapon`, `but-front` theo thứ tự trên thì ra đúng `but-b6`.
- [ ] `but-weapon` trùng từng byte bản 265. Cán vẫn đi sau cẳng tay và tay áo, trước vạt áo. Ngón và cán dưới y 580 không đổi.
- [ ] Bảy thế còn lại và thân nền trùng từng byte bản trước.
- [ ] Có bản 265 và bản mới cạnh nhau cả người ở ba áo; vai phóng to cạnh tay không; cổ tay 12 lần; 90 px trên cát và đá.

Xong thì giao Claude kiểm.

## Claude đã kiểm

**Đạt, giữ nguyên:** hướng cán và chỗ nắm khớp ảnh mẫu; tay buông thả lỏng, đủ năm ngón, ngón ôm vòng; cán thẳng hàng trên dưới bàn tay; màu da khớp tay trái; đầu lông tách khỏi áo trắng ở 90 px trên cát và đá; đuôi không chạm tóc, ngòi không chạm giày. Đo lại: đuôi (233, 327), ngòi (541, 840), lệch tối đa 1 px. Bút trùng từng byte trên ba áo, 37 + 41 + 30 tệp giữ nguyên.

| Câu studio | Kết quả |
|---|---|
| 2. Dáng, 7. Nổi bật | Đạt |
| 4. Trang bị | Đạt thế cầm. Chưa đạt cổ tay, lỗi 2 |
| 6. Đồng bộ, 9. Thay đồ | Chưa đạt, lỗi 1 |
| 12. Sắc nét | Chưa đạt ở viền cổ tay, lỗi 2 |
| 1, 3, 5, 8, 10, 11 | Chưa kiểm hoặc không áp dụng: ảnh tĩnh, chưa có bóng, chưa chạy trong game |

## Còn chờ

Giữ [các việc chưa xong của bản 264](264-claude-sua-the-cam-but-b6.md#còn-chờ-và-chưa-kiểm) và [bảng trạng thái](../../README.md#việc-và-trạng-thái). Cung, Quạt trên hai áo và ba hướng đi của nam B5 đã mời duyệt, **chưa được trả lời**. Đợi chủ dự án duyệt Bút B6 rồi mới đổi Bút B5 và V4.

## Không được ghi đè

`b6-ao-vai-29-11`, `b6-bay-mon-29-9`, `b6-tu-van-bao-29-6` và [toàn bộ danh sách bản 264](264-claude-sua-the-cam-but-b6.md#không-được-ghi-đè). Không tự duyệt. Không commit hay `ship` hình V4 khi chưa có lệnh "merge V4".
