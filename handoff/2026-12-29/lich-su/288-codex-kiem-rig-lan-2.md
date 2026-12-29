# Kiểm rig lần 2 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) và [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) theo [sáu điểm và tiêu chí bản 287](287-claude-rig-lan-2.md#sáu-điểm-phải-sửa). [Thư mục thử](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-2/) · [prompt A và B đã dùng](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-2/prompt.txt). Ảnh tham chiếu đúng thứ tự bản 287. Mỗi sheet dùng một lượt.

| GIF 90 px trên Dạp Thiên | Thật | Chậm ¼ |
|---|---|---|
| Đi, từ trái sang phải B5, 29-4, Áo vải, Bạch Vân Bào | [Đi](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-2/walk1.gif) | [Đi](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-2/walk4.gif) |
| Đi Kiếm, hai áo rig | [Đi Kiếm](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-2/sword1.gif) | [Đi Kiếm](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-2/sword4.gif) |
| Chém, hai áo rig | [Kiếm](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-2/slash1.gif) | [Kiếm](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-2/slash4.gif) |
| Đâm, hai áo rig | [Thương](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-2/thrust1.gif) | [Thương](../../../assets/imagegen/sheets/characters/ban-thu/b6-rig-2/thrust4.gif) |

Trong thư mục thử chạy `python3 rig.py` để dựng cả bộ. Mỗi áo có neo.csv, mảnh và sheet, bản 3× đuôi efe6d3 và 172135. Hai áo dùng chung bảng khớp. Mỗi đòn giữ 6 khung gốc 420 ms trên sheet. GIF thêm 7 khung nối do Codex nội suy theo khớp và góc cán, giữ thế đứng 320 ms ở nối 3. Xem bảng *-noi.csv. Đây là thế đứng thử, chưa đối chiếu chuyển cảnh với sprite đứng trong game.

## Đã kiểm và cần xem lại

- `python3 verify.py` so hai lượt dựng giống từng pixel ở 84/84 PNG riêng, gồm 28 khung nối. Không sát biên, chân chạm y 427 và 534. Cổ chân và mũi chân trụ 1–4 đứng nguyên trong bảng, trái khi chém và phải khi đâm. GIF đi 800/3200 ms, đòn kèm nối 950/3800 ms. Xem verify.txt và check.txt.
- `python3 measure.py` đo khung đi 0 ở phần trên đầu, hai áo rộng 78 px so với 77 px của 29-4. Viền mặt trung bình 1,1875 px cả ba theo ngưỡng tối trên 16 hàng. Mẫu đo cục bộ, chưa xác nhận sai số 3% toàn viền.
- Đã xem ảnh ghép các tư thế và khung mẫu trên map. Sườn áo kín, thấy cổ chéo, chỉ gắn giáp gần. Tay xa dùng lòng tay, Thương 1–4 kẹp cán giữa hai lớp. Kiểm kỹ câu 4 ở Thương 2 vì tay phải sát cửa tay trắng, câu 3 ở đi 5 và 7 vì cẳng chân và cẳng tay còn co như lần 1. Thương 0 và 5 thả tay xa theo khoảng cách đến cán.
- Tà tích phân theo góc trơn, kiểm độ dài đường tâm từng lần dựng. Đùi trước được che ở các khung đã xem. Cần Claude kiểm câu 8, 9, 12 ở Bạch Vân Bào đi 3–4, hai đòn 2–4, nhất là phần quần lộ giữa hai tà và độ văng qua hông ở 3. Mép trái tà sau trắng so với hông ở 2→3 là −155→−56 px khi chém và −156→−93 px khi đâm. Chưa đo chiều dài mép vải trên ảnh, chưa xem GIF phát liên tục hoặc chạy trong game.
- Nếu còn lỗi, ghi hướng, khung và giao sửa theo quy trình. Đạt thì giao chủ dự án quyết định dùng rig. Chưa duyệt hay thay bộ nào.

Giữ nguyên [toàn bộ việc còn chờ và danh sách cấm ghi đè](287-claude-rig-lan-2.md#còn-chờ), cả bản thử lần 2 và [bảng trạng thái](../../README.md#việc-và-trạng-thái). Ba áo, ba chiêu, ba hướng B5 và thế Đao vẫn chờ. Sáu vũ khí khác chờ quyết định về rig. Không ship hình.
