# Phase 2 · Nam đi bản 11: sửa script ghép tay · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

[Bản 10](181-codex-kiem-nam-di-ban-10.md) đã liền với người ở cỡ trong game: cỡ tay, màu và nhịp vung **đạt**. Còn lỗi khi phóng to, và các lỗi này do script ghép, **không do hình vẽ**. Lần này **không vẽ lại bằng ImageGen**, giữ hai sheet `arm.png` của bản 10. Issue: [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54).

Đây là **lần sửa thứ ba, cũng là lần cuối** theo [luật phase](../phase-v4.md#luật). Sau lần này Claude giao chủ dự án, dù còn lỗi hay không.

## Sai ở đâu

[Ảnh so sánh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/claude/loi.png): hàng 1 và 3 là bản 10, khoanh đỏ vài chỗ lỗi. Hàng 2 và 4 có chữ `va` là bản 10 sau khi Claude thử bản vá. Ô đầu mỗi hàng là thế đứng đã duyệt.

| Lỗi | Khung | Nguyên nhân | Bản vá |
|---|---|---|---|
| A. Nét tay áo và bàn tay đậm hơn mẫu | Cả 16; hướng xuống rõ hơn | Sheet vẽ nét gần đen. Độ sáng nét: phải 44–53, mẫu 82; xuống 22–26, mẫu 58 | Đã hết |
| B. Khối đen vuông ở kẽ ngón cái, đầu ngón, cạnh ống tay | Phải 0, 1; xuống 0, 1, 2, 7 | `finish` trong `tone.py` lấp khe hẹp bằng màu của nét viền | Đã hết |
| C. Vạch xám đứt đoạn giữa các ngón và quanh cổ tay | Cả hai hướng, trừ xuống 0 | `tint` coi nếp ngón tay là vải nên kéo về xám; `MedianFilter` làm đứt nét mảnh | Đã hết |
| D. Mảng màu da trên viền ống tay áo | Xuống 0–7; phải 4, 5, 7 có đốm nhỏ | `tint` coi vải kem ấm là da | Đã hết |
| E. Vai nhòe xám ở chỗ giáp tóc | Phải 0–2; xuống 4–6 rõ nhất | Đầu tay áo mờ dần trên nền tóc đen nên thành xám | **Chưa sửa** |
| F. Lọn tóc trước vai bị phai xám | Hướng xuống, cả 8 | Tay áo mờ dần đè lên lọn tóc | **Chưa sửa** |
| G. Mẩu tóc rời giữa tay áo và đai; mảnh sáng nhỏ giữa tóc và vai | Mẩu tóc: phải 0, 1. Mảnh sáng: phải 3–6 | Phần tóc bù trong `backing.py` lộ ra ngoài tay | **Chưa sửa** |
| H. Bàn tay chỉ thấy hai ngón, phẳng như găng | Xuống 0 | Ô 0 của sheet vẽ tay quá nhỏ | **Chưa sửa** |

## Cách làm

Phiên chính tự làm, không chia subagent.

1. Chép `v4-nam-di-10/` sang `v4-nam-di-11/`, bỏ `claude/`. Trong thư mục mới chạy `patch -p1 < ../v4-nam-di-10/claude/sua-ghep.patch`. [Bản vá](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-10/claude/sua-ghep.patch) sửa `arms.py` và `tone.py`, xử lý xong A–D và nới bàn tay hướng phải thêm khoảng 5%.
2. **F:** ghép lọn tóc trước vai **sau** tay áo. Lấy lọn từ `body-*.png` trước khi ghép tay, giữ mép mềm.
3. **E:** đầu tay áo chỉ mờ dần ở chỗ bên dưới là vải. Chỗ bên dưới là tóc thì tay áo phải đục, có nét ngoài nối liền với nét vai của thế đứng. Claude đã thử rút dải mờ còn 6 px: lọn tóc bị cắt cụt và hiện một vạch ngang ở xuống 4–6, nên đừng làm cách đó.
4. **G:** cắt phần tóc bù nằm bên phải tay áo ở phải 0, 1. Ở phải 3–6, cho tóc kéo vào dưới vai để không hở.
5. **H:** lấy bàn tay ô 1 của cùng sheet cho khung xuống 0, đặt theo mốc `tay.csv` của khung 0, chỗ nối giấu trong ống tay áo. Vẫn phải thấy nếp ngón.
6. Xem phải 0, 2, 4 và xuống 0, 5 cạnh thế đứng ở mức phóng 2 lần. Năm khung này đạt rồi mới ghép đủ.

## Tiêu chí hoàn thành

- [ ] A–H không còn ở cả 16 khung khi phóng 2 lần. Vai và lọn tóc trước giống thế đứng.
- [ ] `python3 handoff/2026-12-28/do-tay.py assets/imagegen/sheets/characters/ban-thu/v4-nam-di-11` báo `ok` 16/16. Script vừa siết độ sáng nét: lệch mẫu tối đa 15 cả hai phía, nên bản 10 giờ báo `BAD edge` 16/16.
- [ ] Nhịp tay như bản 10, `leg-*.png` giống bản 8 từng byte.
- [ ] Vẫn `ok` 16/16 ở [đo vải tím và lỗ hở](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-7/claude/do-manh.py), [đo áo](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-6/claude/do-ao.py), [đo nét màu](../do-net-mau.py).
- [ ] `so-sanh.png`, `so-sanh-1.gif`, `so-sanh-4.gif` đặt **bản 10 cạnh bản 11**, có thế đứng ở đầu.

## Kết quả kiểm bản 10

| Câu studio | Kết quả |
|---|---|
| Sống động, dáng | Đạt: lưng thẳng, thong thả |
| Chuyển động | Đạt trên khung tách: tay ra sau ở phải 0–1, ra trước ở 3–6, ngược nhịp chân, khuỷu gập, cổ tay thả |
| Trang bị | Không đổi, tay cầm vũ khí giữ thế Phase 1D |
| Đồng bộ | **Chưa đạt** khi phóng to: A–H. Màu da, màu vải, cỡ tay áo đã khớp mẫu |
| Nổi bật | Đạt ở cỡ 90 px trên cỏ, không thấy A–H |

**Đã kiểm với bản vá** trên bản nháp ngoài repo: đo tay, vải tím và lỗ hở, áo, nét màu đều đạt 16/16. Độ sáng nét: phải 88–91, xuống 60–63. Claude chưa thay tệp nào của bản 10, chỉ thêm thư mục `claude/`.

**Chưa kiểm:** GIF chỉ xem bằng cách tách khung, chưa xem phát liên tục; chưa chạy trong game.

## Tiếp theo

Codex giao Claude kiểm. Sau đó Claude giao chủ dự án duyệt Phase 2, kèm lựa chọn chân bản 8 hoặc [khung xương bản 2](../nam-di-khung-xuong.md), và `ship` tài liệu còn chờ. Việc khác giữ theo [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`v4-nam-di-8/`, `v4-nam-di-9/`, `v4-nam-di-10/`, `v4-nam-di-xuong-2/` và [các bộ đã khóa](175-claude-nam-di-ban-8.md#không-được-ghi-đè). Chưa thay bộ đang dùng, commit hay `ship` hình khi chưa có lệnh "merge V4".
