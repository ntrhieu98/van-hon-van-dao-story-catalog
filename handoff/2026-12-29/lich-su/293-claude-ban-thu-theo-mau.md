# Bản thử trong game theo ảnh mẫu · 29/12/2026

> **Chủ dự án đã trả lời:** giữ 2D, vẽ mới nhân vật. [Bản tiếp theo](../ve-lai-nhan-vat.md).

**Người nhận: Chủ dự án.**
**Trạng thái: Chờ duyệt.**

## Chủ dự án nói gì

> Chuyển 3D thì thôi không đủ đầu tư, nhất là nhân vật và animation tôi vẫn không thấy ổn · Tạo hình quá nhỏ, rig mới thì ghép lại không khớp với animation

> Phân tích đồ hoạ này, build theo, có phải pixel không? *(kèm ảnh màn hình một game tu tiên)*

> tôi nghĩ animation quá chi tiết như 3D làm con game 2.5D không được tự nhiên

[Hướng 3D đã bỏ](292-claude-chot-25d-lai-3d.md). Giữ 2D.

## Ảnh mẫu làm thế nào

Không phải pixel. Đó là hình 2D vẽ nét mịn, đặt trên bản đồ nhìn chéo từ trên xuống.

| Điểm | Ảnh mẫu | Bản thử trước | Bản thử này |
|---|---|---|---|
| Nền | Sáng, gần như không màu: bão hòa 10%, tương phản 12 | Bão hòa 51%, tương phản 31 | Làm nhạt bằng script |
| Cây | To hơn người nhiều, một tông xanh lam, che trước người | Mảng xám | Cây có sẵn trong kho V3, dùng tạm |
| Điểm sáng | Vòng trận vàng dưới chân | Không có | Vẽ tạm bằng code |
| Chuyển động | Chưa biết, ảnh chụp không cho thấy | 16 khung chạy, vải và tóc uốn liên tục | 8 dáng chạy, mỗi đòn 6 dáng, vải gần như yên |
| Cỡ người | 14,5% chiều cao màn hình | 11,7% | Khoảng 22% |
| Dáng người | Chibi | 5,5–6 đầu | Không theo chibi, vì chủ dự án đã bảo bớt |

## Đã sửa trong bản game tạm

- **Khớp:** mỗi tay, chân là một dải liền uốn ở khớp, không còn hở gối hay vòng bạc lộ ra.
- **Đứng, chạy, đánh** lấy từ cùng một người, có khung nối nên dừng lại không giật sang dáng khác.
- **Cầm vũ khí** giữ yên theo tay khi chạy; ánh sáng quanh lưỡi mờ đi khi không đánh.
- **Chân:** đất trôi 240 px mỗi giây trong game, bước vẽ lệch khoảng 2% nên gần như không trượt. Đo với bản 16 khung; bản 8 khung giữ nguyên sải chân.
- **Cảnh:** Vực Khởi Nguyên, không còn hình pixel hay mảng xám.

61 khung hình mỗi giây, không có lỗi trong trình duyệt, 10 bài kiểm của phần xem trước đạt.

## Chưa đạt hoặc chưa kiểm

- Áo, tóc và gương mặt vẫn là Áo vải cũ: tóc nâu thành từng búi, mặt nghiêng hẳn, áo ngắn. Đây là khác biệt lớn nhất so với ảnh mẫu và phải vẽ mới, [#101](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/101).
- Đi lên và đi xuống dùng tạm dáng nhìn ngang.
- Trúng đòn, ngồi thiền dùng tạm dáng đứng.
- Mới có Kiếm và Thương. Các vũ khí khác hiện dáng cũ.
- Cây lấy từ hình V3, soi gần còn cạnh răng cưa. Cần vẽ lại.
- Chưa thử trên điện thoại.

Tất cả chỉ có trên máy: `ban-thu/b6-rig-mem-1/` gồm script, khung hình và `game-tam.patch`. Chưa thay bộ đang dùng, chưa đưa vào repo game.

## Sau khi chủ dự án trả lời

- **"Được, vẽ tiếp"**: Claude giao Codex áo tu tiên mẫu #101, rồi cây và nền của một bản đồ. Claude sửa `docs/nhan-vat-v4.md` và `bang-mau.md` cho khớp hướng này.
- **Chưa được**: ghi điểm còn lạ, sửa tiếp trên bản game tạm, chưa giao vẽ.

Ba áo B6, ba chiêu R và dáng đi B5 vẫn chờ duyệt. Giữ nguyên danh sách [không được ghi đè](291-claude-duyet-rig.md#không-được-ghi-đè).
