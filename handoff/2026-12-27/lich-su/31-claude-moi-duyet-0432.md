# Mời duyệt bước chân, chi tiết đợt 3 và ba mẫu chiêu · 27/12/2026 lúc 04 giờ 32

**Người nhận: Chủ dự án.**
**Trạng thái: Chờ duyệt.**

Phần vẽ của [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17) và ba mẫu chiêu của [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25) đã xong. Claude kiểm đạt, giờ cần bạn xem và quyết. Ảnh chỉ mở được trên máy có bản thử, vì hình chưa duyệt không đưa lên repo.

**Trả lời một câu là đủ:** "Duyệt hết", hoặc "Duyệt, trừ …" kèm tên nhân vật hay chiêu và chỗ chưa ưng.

## Bốn phần cần xem

| Phần | Ảnh | Nội dung |
|---|---|---|
| 1. Bước chân 13 người | [GIF bốn hướng](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/duyet-buoc-chan.gif) | Hai chân đổi trước sau rõ ràng khi đi |
| 2. Ách, Vân Hạc, Tịch Dao | [Hành động cũ và mới](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/duyet-dot-3.png) · [Chân dung Tịch Dao cũ và mới](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/duyet-chan-dung-tich-dao.png) | Ách có liềm trên lưng khi niệm chú và ngồi thiền, áo về màu đen. Vân Hạc có viền lông hạc. Tịch Dao áo tím thẫm, mang hài đen thay ủng |
| 3. Dây câu | [18 khung câu cá](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/day-cau-2/day-cau.png) | Xóa dây và phao vẽ sẵn của chín người, giữ cần câu |
| 4. Ba mẫu chiêu | Lưu Vân Thứ: [GIF](../../../assets/imagegen/hieu-ung/ban-thu/luu-van-thu-4/chieu.gif), [trên nền](../../../assets/imagegen/hieu-ung/ban-thu/luu-van-thu-4/tren-nen.png) · Thập Tam Kiếm Ảnh: [GIF](../../../assets/imagegen/hieu-ung/ban-thu/thap-tam-kiem-anh-3/chieu.gif), [trên nền](../../../assets/imagegen/hieu-ung/ban-thu/thap-tam-kiem-anh-3/tren-nen.png) · Huyết Nguyệt Đương Không: [GIF](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-duong-khong-2/chieu.gif), [trên nền](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-duong-khong-2/tren-nen.png) | Chốt phong cách lấp lánh. Duyệt xong mới vẽ 37 chiêu còn lại |

Duyệt phần 1 đến 3 thì các bộ này thay hình nhân vật đang dùng, cùng với khung hành động đợt 1 bạn đã duyệt. Duyệt phần 4 thì Codex bắt đầu vẽ 37 chiêu, từng vũ khí một.

## Lỗi nhỏ còn lại

Các chỗ này phải phóng to mới thấy, nên Claude không giao sửa thêm:

- Tịch Dao đi ngang, khung 1: hài sau hơi ngả xanh so với hài trước. Subagent kiểm hình chấm chỗ này chưa đạt. Claude mở lại, đo hai hài gần cùng màu nên chấm đạt.
- Ách, khung đánh đầu tiên: còn vài điểm hồng nhạt dưới bàn tay trên.
- Vân Hạc: chỗ vá trong lông hơi phẳng, rõ nhất ở khung niệm chú 2.

## Chưa kiểm

Chưa chạy hình trong game thật hay trên điện thoại, chưa đo độ cao mắt, chưa đóng atlas, chưa thử các lớp trang phục của người chơi. Đổi chân ngang của Tịch Dao tăng từ 59 lên 62 là số Codex đo. Các bản vẽ từ 02 giờ 36 chưa sao lưu.

## Việc khác cũng đang chờ bạn

Không gấp và không chặn bốn phần trên: chân dung V3, [bộ thế giới V3](../../2026-12-26/ke-hoach-issue-the-gioi-v3.md), đóng hay giữ [#12](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/12) và [#13](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/13).

## Cho Claude sau khi được duyệt

1. Ghi nguyên văn câu duyệt vào `handoff/duyet.md` theo mục "Vòng tự động" của [AGENTS.md](../../../AGENTS.md).
2. Giao Codex thay bộ đang dùng. Mọi đường dẫn tính từ `assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/`:
   - Dáng đi: `diepv/buoc-chan-6`, `namcung/buoc-chan-5`, `uyennhi/buoc-chan-4`, `thanhthuy2/buoc-chan-4`, `tuyetvu/buoc-chan-3`, `langhau/buoc-chan-3`, `chudat/buoc-chan-4`, `thacsen/buoc-chan-6`, `liumy/buoc-chan-4`, `thienco/buoc-chan-3`, `donthien2/buoc-chan-3`, `char/buoc-chan-4`, `charf/buoc-chan-4`.
   - Hành động: `donthien/hanh-dong-2`, `thienco/hanh-dong-2`, `liumy/hanh-dong-1`. Chân dung: `liumy/chan-dung-2`.
   - Câu cá: `day-cau-2` cho sáu người còn lại. Ách, Vân Hạc và Tịch Dao đã có khung câu cá mới trong thư mục hành động, không lấy `day-cau-2` đè lên.
   - Khung hành động [đợt 1 đã duyệt](09-claude-giao-dot-2-0107.md#đợt-1-đã-duyệt-những-gì).
3. Giao Codex vẽ 37 chiêu theo [yêu cầu vẽ](../hieu-ung-chieu.md). Thêm yêu cầu đặt chân Huyết Nguyệt ở hàng 214 của khung 256 px vào đề xuất issue game, rồi chờ lệnh đăng.
4. Chưa được duyệt thì không ghi đè sheet chính, `frames/`, `review/`, `chan-dung/`, WebP đang dùng, Muse, `world-v3/`, Tần Mặc và mọi bản thử cũ, không commit hình.

## Claude đã kiểm lượt này

So từng điểm ảnh với bản trước: khung đi Tịch Dao chỉ đổi từ hàng 209 trở xuống, hàng phải là ảnh lật đúng của hàng trái. Khung hành động của Ách chỉ đổi một khung, Vân Hạc năm khung, đúng các khung được giao. [Đo lệch khung](../do-lech-khung.py) của Tịch Dao: cao lệch tối đa 4 px, sáng tối đa 107%. Một subagent và Claude cùng xem ảnh phóng to vùng sửa. Bản Codex giao: [lúc 04 giờ 26](30-codex-bon-cho-sua-0426.md).
