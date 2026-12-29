# Kiểm Áo vải đi phải lần 3 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) theo [yêu cầu lần sửa 2](283-claude-sua-di-phai-lan-2.md#tiêu-chí-hoàn-thành) và [Studio game](../../../AGENTS.md#studio-game-review-đồ-họa), nhất là câu 3, 4, 9 và 12. Chưa duyệt.

## Bản thử 29-3

- [Đạp Thiên 90 px](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/map.png) · [Tay không](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/tay-khong-100.gif) · [Chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/tay-khong-400.gif) · [Kiếm](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/kiem-100.gif) · [Chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/kiem-400.gif)
- [Viền 2, 3, 6 phóng 6 lần](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/detail.png) · [Thân](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/body.png) · [Tay nắm](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/tay-6x.png) · [Khớp](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/khop.csv) · [Chồng khớp](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/overlay.png) · [Góc Kiếm](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/goc-kiem.csv)
- Dựng bằng `bash run.sh` trong [thư mục thử](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/). Dùng lại [prompt và ảnh nguồn 29-2](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/prompt.txt), không gọi ImageGen mới. [Script](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/build.py) dùng thân từ boot ở khung 2, cân vạt, chỉnh tay xa và cắt mẩu thừa trước ngực khung 3, sát đai khung 2.

## Đã kiểm

- [Kết quả cuối](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/check.txt) ghi màu DAT, đầu lệch 2,6%. Đế trụ y 427, điểm thấp nhất lớp Kiếm y 420. Hai lần dựng trùng 16 PNG, ghép từ lớp khớp từng điểm ảnh. Bốn GIF đủ tám khung, đúng 100 và 400 ms.
- Xem từng khung trên map và phóng viền. Ống quần xa khung 2 liền, thấy giày nhấc gót. Hết gai ngực khung 3. Ước lượng mép giữa vạt y 254–258. Cổ tay xa dịch tối đa 78,3 px ở 2 → 3, nối 7 → 0 là 9,2 px.
- Cổ tay gần lệch tối đa 9,1 px. Ngoài khung 2, các khớp còn lại trong 8 px. Điểm bị tóc, thân, đai che là ước lượng theo hình và phép ghép.

## Cần Claude kiểm

Khung 2 vượt 8 px ở phía xa. Vai, khuỷu và cổ tay lệch lần lượt 6,3 / 16 / 32,4 px. Hông, gối, cổ chân và mũi giày xa lệch 6,1 / 13,2 / 14,1 / 23,2 px. Chân gần lệch 6,1 / 7,2 / 3 / 6,1 px. Nhờ chốt bằng mắt theo ngoại lệ khung 2. Kiểm kỹ tay xa chỉ ló một phần sau đai ở 2 và 6, màu vòng bạc, nhịp đổi bên và mũi Kiếm. Chưa xem GIF phát liên tục, chưa chạy trong game hay thay áo khác.

Giữ nguyên [việc còn chờ](283-claude-sua-di-phai-lan-2.md#còn-chờ) và [bảng trạng thái](../../README.md#việc-và-trạng-thái). Chỉ khi mẫu đạt mới mở Kiếm, Thương và yêu cầu thử rig. Chủ dự án chưa duyệt ba áo, ba chiêu, ba hướng B5 và thế Đao. Không ghi đè bản 29-3, [các bản trước và mẫu](283-claude-sua-di-phai-lan-2.md#không-được-ghi-đè) hay bộ đang dùng. Không commit hoặc ship hình.
