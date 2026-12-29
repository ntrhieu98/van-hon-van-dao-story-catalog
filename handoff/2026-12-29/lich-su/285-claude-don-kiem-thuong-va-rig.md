# Vẽ đòn Kiếm và Thương, thử rig 2D · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 284](../lich-su/284-codex-kiem-di-phai-lan-3.md) cho [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54): **Áo vải đi phải tám khung đạt**, cả tay không và cầm Kiếm. Hai việc đang chờ mẫu này được mở. Đây là hình Claude cho qua để làm tiếp, chủ dự án chưa duyệt.

## Việc cần làm, theo thứ tự

| # | Việc | Lưu vào `assets/imagegen/sheets/characters/ban-thu/` |
|---|---|---|
| 1 | Dọn ba điểm nhỏ của bộ đi, bằng script. Không gọi ImageGen | `b6-ao-vai-di-29-4/` |
| 2 | [Vẽ đòn Kiếm và Thương, hướng phải](../ra-don-kiem-thuong.md), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) | `b6-ao-vai-don-1/`, `mau/` đã có sẵn |
| 3 | [Thử rig 2D: Áo vải, Bạch Vân Bào, một Kiếm](../thu-rig-2d.md), [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) | `b6-rig-1/` |

Cả ba là cách vẽ mới hoặc phần sau cần phần trước, nên phiên chính tự làm, không chia subagent. Xong việc 1 và 2 mà chưa kịp việc 3 thì giao Claude kiểm luôn, ghi việc 3 là còn lại.

### Việc 1: dọn bộ đi

Chép nguồn và `build.py` từ `b6-ao-vai-di-29-3` sang `b6-ao-vai-di-29-4`, sửa trong `build.py` rồi chạy `bash run.sh`.

| Chỗ | Thấy gì | Sửa |
|---|---|---|
| Bàn tay nắm Kiếm, tám khung | Hồng và tối hơn bàn tay buông: (235, 172, 145) so với khoảng (249, 193, 155) | Nhân kênh đỏ 1,06, lục 1,13, lam 1,08 cho `ban-tay-nam` trước khi đặt vào khung. Claude đã thử, hết lệch |
| `than-6`, x 198–204, y 225–250 | Vệt hồng mờ rời khỏi mép áo, alpha dưới 80 | Xóa điểm ảnh rời, giữ viền đen của áo |
| `than-2`, mép phải dải đai | Hàng chấm nâu đứt quãng của bọc tay xa | Xóa hàng chấm, giữ bàn tay xa ló sau đai |

Ở 90 px không thấy ba điểm này, nhưng việc 2 và 3 dùng lại bàn tay nên dọn trước. Đạt khi `do-mau-di.py` vẫn in `DAT` và 16 hình ghép lại đúng từng điểm ảnh.

## Kết quả kiểm bản 29-3

| Tiêu chí | Kết quả |
|---|---|
| Vạt áo giữa thân y 250–262 | Đạt, 254–258 |
| Ống quần và giày xa khung 2 | Đạt. Ống liền, có viền, giày nhấc gót, thấy gần trọn giày |
| Tay xa đi dần, không quá 80 px mỗi khung | Đạt, lớn nhất 78,3 px ở khung 2 sang 3 |
| Gai trước ngực khung 3 | Đã hết |
| Vụn viền khung 2 và 6 | Còn vài điểm mờ, xem việc 1 |
| Màu và cỡ đầu | Đạt, đầu lệch 2,6% |
| Khớp | Đạt. Khung 2 lệch bảng tới 32 px ở tay xa và 23 px ở giày xa, **Claude chốt cho qua**: hai chân đọc rõ, giày xa nằm dưới gối của nó, tay xa ló sau đai đúng lúc đổi bên |
| Giày trụ y 427, mũi Kiếm không chạm đất | Đạt, mũi thấp nhất y 420 |

Studio game: câu 3, 4, 6, 7, 12 đạt trên tám khung. Câu 9 mới đạt phần đổi Kiếm; thay áo khác được thử ở việc 3. Cho qua: tóc gần như giữ một dáng, giống B5 đã duyệt; quần khung 0–3 sáng hơn khung 4–7 khoảng 10 mức.

- **Đã kiểm:** từng khung tay không và cầm Kiếm, phóng 5 lần ở khung 2, 3, 5, 6; tám khung ở 90 px trên Đạp Thiên; ghép lại 16 hình; thời lượng bốn GIF. Bảng khớp đòn đánh đã tính lại theo cỡ vũ khí thật, không mũi nào ra ngoài ô.
- **Chưa kiểm:** GIF phát liên tục, chạy trong game. Prompt của việc 2 và 3 chưa chạy thử. Chưa dựng thử rig.

## Còn chờ

- **Chủ dự án:** [ba áo và ba chiêu](../moi-duyet-ba-ao-va-ba-chieu.md), ba hướng đi mới của nam B5, Đao vác vai hay hạ thấp. Chưa có câu trả lời, đừng coi là đã duyệt.
- **Sau việc 2 và 3:** đòn của sáu vũ khí còn lại, các hướng đi khác và hai áo bào khi đi. Rig đạt thì làm bằng rig, không đạt thì vẽ như việc 2.
- Các việc khác: [bản 279](../lich-su/279-claude-ao-vai-di-phai.md#còn-chờ) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b6-ao-vai-di-29-3`, `b6-ao-vai-don-1/mau` và [danh sách bản 283](../lich-su/283-claude-sua-di-phai-lan-2.md#không-được-ghi-đè). Không tự duyệt. Không commit hay `ship` hình. Chỉ sửa `handoff/README.md` khi mọi tệp hình đã xong.
