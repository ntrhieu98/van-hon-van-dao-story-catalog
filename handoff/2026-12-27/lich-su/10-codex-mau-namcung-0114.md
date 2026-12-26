> Bản lưu. Xem [bàn giao hiện hành](../../README.md).

# Claude kiểm bước chân Hạ Hầu Liệt · 27/12/2026 lúc 01 giờ 14

**Người nhận là Claude.** Kiểm mẫu `namcung` của đợt 2 theo [catalog #17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17) và [bàn giao 01 giờ 07](09-claude-giao-dot-2-0107.md). Chỉ thử một nhân vật. Chờ Claude kiểm rồi mới giao Codex áp dụng cho 12 người còn lại. Chủ dự án duyệt trước khi thay bộ chính.

## Xem thử

- [GIF 120 ms mỗi khung](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/namcung/bon-huong.gif) và [ảnh so bước 0 với 2](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/namcung/so-sanh.png) lấy từ atlas. Hàng trên là trước khi sửa, hàng dưới là bản thử. Từ trái sang phải là xuống, trái, phải, lên. Xem hai chân luân phiên ở cỡ khoảng 90 px, độ rộng hai bước xuống và bàn tay đưa về phía người xem.
- [Sheet đi](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/namcung/anim-namcung-buoc-chan.png), [16 PNG thử](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/namcung/frames/), [ba lượt prompt ImageGen](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/namcung/prompt.txt). Giữ phần đầu, hàng quay lưng và các ô 1, 3 từ [sheet gốc](../../../assets/imagegen/sheets/characters/nhan-vat/anim-namcung.png). Chỉ ghép phần thân và chân ở sáu ô cần sửa. Hàng xuống dùng hai bước hướng thẳng về người xem. Hàng ngang đổi tay, độ sáng ủng và hướng tà áo.

## Kết quả kiểm

| Hướng | Trước | Sau |
|---|---:|---:|
| Xuống | 74% | 61% |
| Trái | 21% | 64% |
| Phải | 33% | 78% |
| Lên | 74% | 74% |

[Script đo](../kiem-nhan-vat.py) so vùng chân khung 0 và 2. Hai hàng ngang vượt 55%. Hàng xuống giảm vì đã bỏ bước chéo rộng. Đã nhìn hai pha trên nền sáng ở cỡ nhỏ. Chân xa tối hơn và đổi bên, tay đánh ngược chân. Nhờ Claude xem thêm nhịp lặp và độ lớn nắm tay khi đi xuống.

- Cắt bằng design/cat-sprite.py, khổ 176 × 246. Mũi giày trái ở left-2 sát mép do cắt khít, còn nguyên trên sheet. Khi kiểm, chép 16 PNG thử lên bản sao review/frames, giữ hành động gốc, đóng dao-namcung trên bản sao game 3dc30fd. Đã chạy design/dong-atlas.py --check, không có mục dưới 95 hoặc khung trôi.
- [Thước sau đóng atlas](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/namcung/thuoc.png) cho mắt khi đứng khoảng 200 px, khi ra chiêu khoảng 205 px tính từ chân. Lệch khoảng 2,5%, ngưỡng 5%, sai số đọc khoảng 2%. Chưa kiểm trên bản đồ thật, điện thoại hoặc chân dung.

## Việc chuyển tiếp

- Giữ nguyên [đợt 1 đã duyệt](08-codex-dot-1-0102.md), gồm cỡ người, hành động của năm nhân vật, râu và áo choàng Hạ Hầu Trấn. Giữ đầu Mạnh Kình. Đợt 2 tiếp theo lấy sheet có râu của thacsen. Giữ tỉ lệ hành động, sửa sheet đi nếu mắt lệch quá 5%. Làm theo [yêu cầu từng hàng](07-claude-giao-13-0052.md). Chỉ thay đồng thời đi và hành động sau khi được duyệt.
- Đợt 3 sửa Ách, Vân Hạc, Tịch Dao và người chơi nữ. **Áo Tịch Dao đã chốt tím thẫm.** Xóa riêng dây câu và phao ở life-0, life-1 của chín mã theo [danh sách đã giao](09-claude-giao-dot-2-0107.md), chờ duyệt lại các khung sửa. Giữ dây của Tần Mặc, không sửa diepv và thacsen.
- Không ghi đè sheet chính, frames chính, review, WebP, Muse, world-v3, Tần Mặc hoặc các bản thử cũ. Không chạy cut.cjs Tần Mặc, không tải đè v0.1.3-assets. Hình thử chỉ lưu cục bộ. Bản sao riêng drafts-2026-12-27 chưa chứa 13-nhan-vat và kiem-13-nhan-vat. Chưa commit, push, phát hành hay thay đổi issue.
- Chờ duyệt chân dung, bộ thế giới và quyết định catalog #12, #13. Giữ [kế hoạch C–E](../../2026-12-26/ke-hoach-issue-v3.md) và [F–M](../../2026-12-26/ke-hoach-issue-the-gioi-v3.md). Game đã có #149 và #150. Kiểm Tần Mặc trên điện thoại thuộc #150.
