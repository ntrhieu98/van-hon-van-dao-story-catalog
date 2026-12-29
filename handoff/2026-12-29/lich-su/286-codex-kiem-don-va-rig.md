# Kiểm Áo vải 29-4, hai đòn và rig lần 1 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm ba bản thử theo [bản 285](285-claude-don-kiem-thuong-va-rig.md) và [Studio game](../../../AGENTS.md#studio-game-review-đồ-họa). Hai đòn và rig **chưa đạt**. Giao lại Codex các lỗi cần sửa sau khi kiểm, chưa mở sáu món tiếp theo.

## Đi phải · [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54)

[29-4](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-4/) đã chỉnh màu tay nắm, dọn mép đai khung 2 và alpha dưới 80 ở khung 6 bằng script. Chạy `bash run.sh` được DAT, ghép lại 16/16, bốn GIF đủ tám khung. Không gọi ImageGen cho bước này. Kiểm lại ba vùng ở ảnh gốc trước khi cho qua.

## Hai đòn · [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62)

[Thư mục](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-don-1/) · [Kiếm](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-don-1/kiem/map1.gif) · [Thương](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-don-1/thuong/map1.gif) · [prompt thực tế](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-don-1/prompt.txt) · [tiêu chí và ảnh mẫu](../ra-don-kiem-thuong.md).

Chạy `python3 build.py` trong thư mục đòn, giữ thư mục rig cạnh nó. Mỗi món có `overlay.png`, `map4.gif`, `khop.csv` theo bảng đích, các lớp và sáu cặp khung. Đã ghép lại đúng 24/24, GIF 420 và 1680 ms. Vũ khí cùng tỉ lệ 0,414. Khung 2 đơn dùng để thử dáng. Bản ghép dùng sheet sáu tư thế, chân và phần lớn tay gần lấy từ rig do biến dạng khi ép toàn thân theo khớp. Vì vậy cột đầu GIF chém so sánh là bản ghép lai.

- Câu 3 và 12. Kiếm 1 dùng đầu rời, cần so búi tóc và đoạn tay qua trán. Kiếm 2–3 tay xa lẫn tóc. Thương 5 đế ở y 521, thiếu 13 px so với đất vì hai cổ chân cùng y 493. Kiểm cách hạ chân trụ khi về thế đứng mà vẫn giữ khớp. Các khung 1–4 đều chạm y 534.
- Câu 4 và 9. Kiểm ngón trái ôm cán Thương 1–4, nhất là 2–3. Lớp tay trái dùng tay nắm lật và tách ngón theo trục cán. Có nguy cơ còn viền tay gốc. Kiểm cả tay phải khi tắt vũ khí.
- Chưa xác nhận sai số từng khớp trên ảnh, mũi, màu, cỡ đầu, nhịp nối với hình đứng và phát liên tục trong game. Bảng đích không phải số đo.

## Rig · [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54)

[Thư mục](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-1/) · [đi](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-1/walk1.gif) · [chém](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-1/slash1.gif) · [prompt](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-1/prompt.txt) · [tiêu chí](../thu-rig-2d.md).

`python3 rig.py` dùng cùng chuyển động cho blue và white. `python3 verify.py` xác nhận hai lần dựng giống nhau 44/44, y 427 khi đi và 534 khi chém. Xem `verify.txt`, `check.txt`, các GIF đuôi 4 và sheet phóng ba lần hai nền. Đi theo thứ tự B5, 29-4, rig xanh, rig trắng. Chém theo thứ tự bản ghép lai, rig xanh, rig trắng.

- Dùng chung được chuyển động. Chưa đề nghị dùng rig làm chính. Câu 3, 9 và 12 còn lộ ổ vai khi vung, giáp vai trắng chồng hai lớp, tay xa chưa có mảnh lòng tay riêng. Khung đi 5 cẳng chân và 7 cẳng tay co còn 63%. Chém 2–3 còn gập tà, văng về trước muộn tới khung 4. Kiểm lại độ rủ và chỗ đùi qua tà. Chưa đo độ dày viền, chưa kiểm trong game.
- Ước lượng biên độ ngang khi đi so với hông bằng mép trái y 247–255 được B5 44 px, 29-3 26 px. Mép trái riêng lớp tà sau rig được 33 và 48 px. Hai phép đo khác vùng, có thể lẫn tay hoặc quần ở bộ vẽ tay. Chưa thể dùng số này để kết luận độ mềm.

Giữ nguyên ba thư mục thử, các nguồn và [danh sách cấm ghi đè](285-claude-don-kiem-thuong-va-rig.md#không-được-ghi-đè). Mọi việc [còn chờ](285-claude-don-kiem-thuong-va-rig.md#còn-chờ) và [bảng trạng thái](../../README.md#việc-và-trạng-thái) giữ nguyên, gồm ba áo, ba chiêu, ba hướng B5 và Đao. Chưa có duyệt mới. Không ship hình.
