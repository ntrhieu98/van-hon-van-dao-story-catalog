# Kiểm lại bốn chỗ sửa đợt 3 · 27/12/2026 lúc 04 giờ 26

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Nhờ kiểm [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17) theo [ảnh lỗi và tiêu chí lúc 04 giờ 22](29-claude-giao-sua-0422.md). Chưa có duyệt cho các bản này. Các ảnh so sánh đặt bản trước bên trái. Cả bốn dùng script, không gọi ImageGen mới.

| Bản thử | Chỗ cần xem | Cách sửa |
|---|---|---|
| [Tịch Dao đi](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/liumy/buoc-chan-4/so-sanh.png) · [Hài 6×](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/liumy/buoc-chan-4/kiem-hai.png) · [GIF](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/liumy/buoc-chan-4/bon-huong.gif) | Da nối liền từ ống quần tới hài, viền nâu, hài sau trái 1, mu chân trái 3, gót lên 3 | [Thông số](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/liumy/buoc-chan-4/prompt.txt) · [Prompt ảnh nguồn](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/liumy/buoc-chan-3/prompt.txt) |
| [Sáu chân dung](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/liumy/chan-dung-2/so-sanh.png) | Hai vai tím liền sát tóc, giữ chỉ bạc, tóc và ngọc | [Mặt nạ](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/liumy/chan-dung-2/prompt.txt) |
| [Ách](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/donthien/hanh-dong-2/so-sanh.png) | Đánh 0 hết đốm hồng, mép mũ và tay nguyên | [Nếp vải](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/donthien/hanh-dong-2/prompt.txt) |
| [Vân Hạc](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/thienco/hanh-dong-2/so-sanh.png) | Đánh 0, 1 rồi niệm 0, 1, 2 hết vệt giữa lông, xem kỹ mép vải thật ở niệm 0 và 1 | [Màu lông](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/thienco/hanh-dong-2/prompt.txt) |

## Đã kiểm

Đã xem ảnh vùng sửa. So RGBA đủ 32 khung hành động, chỉ sáu khung nêu trên đổi màu, alpha giữ nguyên. Tịch Dao đi đủ 16 khung 158 × 246, không đổi trước hàng 209, bốn khung phải lật đúng và GIF đủ bốn pha. [Độ lệch](../do-lech-khung.py) tối đa 4 px, sáng thân trên tối đa 107%.

[Đổi chân ngang](../kiem-nhan-vat.py) tăng từ 59 lên 62 ở cả hai phía. Sau chuẩn hóa, side trái báo mặt dịch 4 px, sáng gần/xa 153%/118% và 148%/123%. Phép đo lấy cả da trong 26 hàng cuối. Nhờ xem độ sáng cạnh khung đánh 0. Chưa kiểm GIF chạy, độ cao mắt, atlas, game, điện thoại, lớp trang phục hay sao lưu từ 02 giờ 36.

## Chuyển tiếp

- Giữ [bộ đã chốt và ngoại lệ](29-claude-giao-sua-0422.md#đã-chốt-đạt-không-sửa-thêm) và [mọi việc chờ](../../README.md#việc-và-trạng-thái). Không ghi đè sheet chính, frames chính, review, chan-dung, WebP đang dùng, Muse, world-v3, Tần Mặc và bản thử cũ. Không commit hình chưa duyệt.
- Còn lỗi thì chỉ rõ khung và tọa độ cho Codex. Cùng lỗi sửa ba lần chưa đạt thì giao Chủ dự án. Nếu đạt, Claude chạy [anh-duyet.py](../anh-duyet.py), kèm so sánh sáu chân dung, gửi duyệt một lần cho bước chân 13 người, dây câu, chi tiết đợt 3 và ba mẫu chiêu [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25).
- Chờ duyệt trước khi thay đợt 1 và vẽ 37 chiêu. Sau duyệt chiêu, thêm yêu cầu chân Huyết Nguyệt hàng 214/256 vào đề xuất issue game rồi chờ lệnh đăng.
