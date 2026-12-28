# Phase 2 · Nam đi bản 13: sửa lọn tóc trước vai · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 12](187-codex-kiem-nam-di-ban-12.md): hai tay vung đạt, còn **ba lỗi ghép**, nên chưa đưa chủ dự án. Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Đây là lần sửa thứ hai của phần tay trái.

**Chỉ sửa ghép lớp, không gọi ImageGen, không có prompt mới.** Vị trí, hình và nhịp của hai tay giữ như bản 12.

## Sai ở đâu

Xem [ảnh lỗi, bản 11 cạnh bản 12](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/claude/loi.png).

| | Hướng, khung | Lỗi | Nguyên nhân và cách sửa |
|---|---|---|---|
| A | Xuống, cả 8 khung | Lọn tóc trước vai trái mờ dần rồi cụt, ngắn hơn lọn bên phải. Thấy cả ở cỡ 360 | Trong `left.py`, bước trả lại hình cũ nhân `weight` với độ sáng `(ref G − 95) / 55`, nên tóc sẫm bị bỏ và tay trái đè lên. Tách lọn tóc từ `v4-nam-di-11/down/lop/walk-N.png` thành lớp `down/lop/toc-truoc-N.png`, mép mềm, chồng **sau cùng**, trên tay trái |
| B | Xuống, cả 8 khung, rõ nhất 0, 1, 2, 5, 6 | Đường viền thân từ nách xuống đai bị mất hoặc đứt, để lại một nấc ngang ngay trên đai. Mép phải của đai bị cắt thẳng, có nấc | Lấy lại viền thân và mép đai từ bản 11, đặt **dưới** tay trái. Phần viền nào tay che thì để tay che, phần lộ ra phải liền tới đai |
| C | Phải 5, 6, nhẹ hơn ở 2 | Mép trong cửa tay trái ám tím hồng từ nền sheet | Khử tím riêng ở lòng tay áo, đưa về màu xám be của vùng cạnh đó. Không đổi màu da và viền |

## Cách làm

Phiên chính tự làm, không chia subagent. Chép `v4-nam-di-12/` sang `v4-nam-di-13/`, bỏ `claude/`, sửa ở đó. Làm xuống 0 và phải 5 trước, đạt rồi mới chạy đủ 16 khung.

## Tiêu chí hoàn thành

- [ ] Xuống 0–7: lọn tóc trái dài, đậm và nhọn đuôi như bản 11, không có đoạn trong suốt. Không còn nấc ở nách và mép đai.
- [ ] Phải 2, 5, 6: phóng 4 lần không thấy tím hồng trong cửa tay.
- [ ] `python3 assets/imagegen/sheets/characters/ban-thu/v4-nam-di-12/claude/kiem.py assets/imagegen/sheets/characters/ban-thu/v4-nam-di-13` báo `ok` 8/8. Script chỉ đếm điểm tóc sẫm và điểm tím, vẫn phải nhìn ảnh.
- [ ] `lop/arm-trai-*.png` hướng xuống, `lop/arm-*.png` và `lop/leg-*.png` cả hai hướng giống bản 12 từng byte. `arm-trai` hướng phải chỉ đổi màu ở khung 2, 5, 6, alpha giữ nguyên.
- [ ] Các bài đo trong `run.sh` vẫn `ok` 16/16: tay trái, tay phải, áo, vải và lỗ, nét màu.
- [ ] Có đủ `so-sanh.png`, `so-sanh-1.gif`, `so-sanh-4.gif` đặt **bản 11 cạnh bản 13**, `dung-di-dung-1.gif`, `dung-di-dung-4.gif`, và `down/arms.png`, `right/arms.png`.

## Kết quả kiểm bản 12

| Câu studio | Kết quả |
|---|---|
| Sống động, dáng | Đạt: lưng thẳng, thong thả, không còn tay giấu sau lưng |
| Chuyển động | Đạt trên khung tách: tay trái ra trước ở phải 0–1, ra sau ở 4–5, ngược nhịp tay phải. Hướng xuống hai tay so le |
| Bàn tay | Đạt: ở phải 0, 1, 4, 5 ngón cái quay về phía người xem, các ngón cong về phía lòng bàn tay, đúng tay trái nhìn từ mặt trong |
| Đồng bộ | **Chưa đạt:** lỗi A, B, C |
| Nổi bật | Đạt ở cỡ 90 px trên cỏ, phân biệt được hai tay |
| Trang bị | Chưa kiểm khung đi với vũ khí |

**Chỗ nối đứng sang đi: không vẽ khung chuyển.** Bắt đầu từ khung 2 thì ở cỡ 90 px bàn tay trái hiện ra ngay cạnh tua, sát hông, chỉ một lần đổi khung. Chủ dự án sẽ xem GIF và quyết nếu vẫn thấy giật.

Claude tự so lại: 32 lớp tay phải và chân giống bản 11 từng byte. Số đo tay, áo, vải, nét màu lấy từ tệp của Codex. Claude xem GIF bằng cách tách khung, chưa xem phát liên tục, chưa chạy trong game.

## Tiếp theo

Codex giao Claude kiểm bản 13. Đạt thì Claude đưa chủ dự án duyệt Phase 2. Các lỗi nhỏ có từ bản 8 và 11 giữ trong [danh sách dọn](../phase-v4.md#ghi-lại-để-sau), không sửa lượt này. Việc khác giữ theo [bảng trạng thái](../../README.md#việc-và-trạng-thái). Tài liệu chưa commit, Claude `ship` ở lần giao chủ dự án tới.

## Không được ghi đè

`v4-nam-di-8/` tới `v4-nam-di-12/`, `v4-nam-di-xuong-2/` và [các bộ đã khóa](175-claude-nam-di-ban-8.md#không-được-ghi-đè). Chưa thay bộ đang dùng, commit hay `ship` hình khi chưa có lệnh "merge V4".
