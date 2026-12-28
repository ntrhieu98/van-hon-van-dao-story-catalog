# Phase 1A bản 5 · Sửa mép áo cạnh tua vàng · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 4](../lich-su/135-codex-kiem-phase-1a-ban-4.md) của [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62). Bốn dáng và ba trong bốn chỗ sửa đã đạt. Còn một đoạn viền áo dài khoảng 25 px, **chỉ sửa bằng script, không gọi ImageGen, không vẽ lại dáng nào**.

## Kết quả kiểm bản 4

| Chỗ sửa | Kết quả | Lý do |
|---|---|---|
| Ngón tay, `ha-nguoi/down` | **Đạt** | Một ngón cái, bốn ngón tách rõ, cỡ khớp tay kia |
| Lông mày, `ha-nguoi/down` | **Đạt** | Gần nằm ngang, mặt thả lỏng |
| Đốm xám, `dung/right` | **Đạt** | Hết đốm, cánh sen còn đủ viền |
| Dải lưng thứ ba, `ha-nguoi/down` | **Chưa đạt** | Dải đã hết, nhưng mép áo chỗ vừa xóa bị cụt, răng cưa, mất viền đậm |

`dung/down`, `thien/down` trùng từng byte với bản 3. `dung/right` chỉ khác 11 px đã xóa.

## Việc cần làm

Chép cả bộ bản 4 sang `ban-thu/v4-nam-the-dung-5/` rồi sửa `ha-nguoi/down.png` trong đó. [Ảnh chỉ lỗi và đường viền cần có](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-4/loi-kiem-4.png). Tọa độ tính trên hình cao 800 px.

1. **Mép áo**, vùng x 354–378, y 534–561. Hiện viền chạy tới (368, 540) thì gãy góc, rồi đi thẳng xuống thành mép mờ lởm chởm. Nguyên nhân là đoạn `for y in range(540,584)` trong `fix.py` kéo từng hàng một; ảnh `belt.png` không lỗi.
   - Lấy lại viền áo của bản 3 từ y 536 trở lên và từ y 559 trở xuống.
   - Nối hai đầu bằng một đường cong trơn qua (361, 536), (364, 539), (366, 543), (368, 548), (370, 553), (373, 557), (376, 559). Vẽ ở cỡ gấp 4 rồi thu lại để mép mịn.
   - Viền dày và đậm như đoạn ngay phía trên, màu khoảng `#34373D`. Bên trong là áo xám hồng như ở (354, 534), khoảng `#C5A8A7`, có dải sáng sát viền. Bên ngoài trong suốt hẳn.
   - Mép phải tua vàng từ y 540 đến 556 còn dính màu đen của dải cũ. Đổi về viền nâu như ở (350, 536), khoảng `#72351E`.
2. **Hai mối ghép quanh bàn tay** (nhỏ, làm cùng lượt): xóa đốm mờ rời khỏi viền tay ở khoảng (419, 446); nối lại viền tay áo cho chạm hẳn vào bàn tay ở khoảng (400–405, 474–479).

## Tiêu chí hoàn thành

- [ ] Phóng 12 lần trên nền xanh `#8ea696` và nền tối `#2a2f3a`: viền áo từ hông xuống đầu tua là một đường liền, không góc gãy, không răng cưa, không ám xanh.
- [ ] Tua vàng còn nguyên dáng, viền nâu liền, không còn vệt đen.
- [ ] Viền tay áo chạm bàn tay, không có đốm rời.
- [ ] So với bản 4, `ha-nguoi/down.png` chỉ đổi trong hai vùng trên. Ba hình còn lại trùng từng byte, cả bản 800 và 360.
- [ ] [Script nét màu](../do-net-mau.py) vẫn 4/4.
- [ ] Dựng lại `ha-nguoi/down-360.png`, `so-sanh.png`, `afk.gif`, và ảnh trước sau phóng 12 lần hai vùng.

## Xong thì giao lại

Giao **Claude** kiểm. Đạt thì Claude xin chủ dự án duyệt cả bộ, rồi mới mở [Phase 1B](139-claude-phase-1b-ban-3.md). Đây là **lần giao thứ hai** cho lỗi dải lưng; lần ba vẫn chưa đạt thì giao chủ dự án. Các việc khác giữ nguyên theo [bảng trạng thái](../../README.md) và [luật chia phase](../phase-v4.md).

**Ghi lại cho phase sau:** tâm lòng bàn tay phải của `dung/right` khoảng (95, 470), trên bản 360 là (147, 202), dùng khi ghép vũ khí.

**Chưa kiểm:** chưa ghép vũ khí, chưa chạy trong game. Ở cỡ 90 px, `dung/down` khác nam gốc ít; để chủ dự án quyết khi duyệt. Code chuyển thế để Phase 4.

## Không được ghi đè

`v4-nam-the-dung-1/` đến `v4-nam-the-dung-4/`, `v4-nam-4/`, `v4-nam-mem-1/` đến `v4-nam-mem-3/`, mọi bản thử cũ, bộ V3, atlas, gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Hình V4 [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).
