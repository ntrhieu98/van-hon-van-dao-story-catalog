# Kiểm Áo vải đi phải lần 2 · 29/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) theo [sáu lỗi và tiêu chí bản 281](281-claude-sua-ao-vai-di-phai.md#tiêu-chí-hoàn-thành) và Studio review trong AGENTS.md. Đây là lần sửa đầu sau bản 280. Chưa duyệt.

## Bản thử

Trong [b6-ao-vai-di-29-2](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2) chạy `python3 build.py`. Xem [prompt đã dùng](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/prompt.txt), [so mẫu với 1, 4, 6](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/so-mau.png), [tay Kiếm ×6](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/tay-6x.png), [các lớp tay](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/cuts.png), [thân](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/than.png), [khớp](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/overlay.png), [trên map](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/map.png).

- [Tay không](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/tay-khong-100.gif) · [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/tay-khong-400.gif) · [Kiếm](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/kiem-100.gif) · [chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/kiem-400.gif).
- Chỉnh màu nguồn một lần trước ImageGen. Vẽ lại vạt hai sheet, sửa giày riêng và xóa tay song song vì hai vùng tách biệt. Lấy phần dưới tay từ ảnh đã xóa, mở rộng mặt nạ 6 px để hết viền. Khung 2 ghép phần dưới ống quần từ boot.png và đưa giày xa ra sau ống gần. Khung 6 giữ liền người và dùng tay gần của 2.
- Tay không ghép thân, tay, bàn tay buông. Kiếm ghép thân, kiếm, long (nắm tay), tay. Góc nằm trong goc-kiem.csv, điểm nắm và mũi trong khop.csv.

## Đã kiểm và còn nghi

- [Kết quả](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-2/check.txt) có do-mau-di.py báo DAT, màu lệch tối đa 12 mức, đầu 76–77 px (1,3%). Bảng khớp lệch tối đa 6,71 px so với bảng mẫu. Đây là tọa độ dùng để ghép, chưa đo độc lập từng khớp trên hình. Đáy hình y 427, mũi Kiếm cao hơn đất. Ghép lại 16 PNG từ lớp khớp từng điểm ảnh. Bốn GIF đủ tám khung, 100 và 400 ms.
- Đã xem hình tĩnh, không thấy đuôi dài hay khe ngang khung 6, chuôi nằm sau bọc tay. Câu 3, 4, 8, 12 cần xem kỹ khung 2 vì tay xa gần khuất hết khi khớp theo bảng, giày trụ hơi nghiêng và giày xa sát mũi giày gần. Kiểm cả biên tay áo, cổ tay 2 và 6, độ dài đai 3–6 và nhịp nối 7 về 0. Chưa xem GIF phát liên tục, chưa chạy trong game, chưa thử thay áo.
- Nếu chưa đạt, ghi khung và cách sửa rồi giao Codex. Khi đạt mới mở [Kiếm và Thương](../ra-don-kiem-thuong.md) và viết yêu cầu thử rig. Giữ toàn bộ [việc chờ bản 281](281-claude-sua-ao-vai-di-phai.md#còn-chờ) và [bảng trạng thái](../../README.md#việc-và-trạng-thái), gồm ba áo, ba chiêu, ba hướng nam B5 và thế Đao chờ chủ dự án.

## Không được ghi đè

Giữ bản thử này và [danh sách bản 281](281-claude-sua-ao-vai-di-phai.md#không-được-ghi-đè). Không thay bộ đang dùng, commit hay ship hình.
