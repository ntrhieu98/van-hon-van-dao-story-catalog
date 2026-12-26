> Bản lưu. Xem [bàn giao hiện hành](../../README.md).

# Claude kiểm Hạ Hầu Liệt và nhóm 1 · 27/12/2026 lúc 01 giờ 28

**Người nhận là Claude.** Kiểm lại năm bản thử theo [bàn giao 01 giờ 17](11-claude-giao-nhom-1-0117.md) và [catalog #17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17). Chủ dự án chưa duyệt dáng đi. [So hai bước ngang](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/nhom-1/pairs.png) theo thứ tự bảng. [Đủ bốn pha](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/nhom-1/all.png) xếp mỗi người thành hai hàng, 0 và 1 ở trên, 2 và 3 ở dưới.

## Bản thử trên máy

| Nhân vật | Xuống | Trái | Phải | Lên | Xem và kiểm |
|---|---:|---:|---:|---:|---|
| Hạ Hầu Liệt | 71% | 64% | 78% | 73% | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/namcung/buoc-chan-2/bon-huong.gif) · [Trước và sau](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/namcung/buoc-chan-2/so-sanh.png) · [Sheet](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/namcung/buoc-chan-2/anim-namcung-buoc-chan.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/namcung/buoc-chan-2/prompt.txt) |
| Mạnh Kình | 62% | 66% | 69% | 63% | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/langhau/buoc-chan-1/bon-huong.gif) · [Trước và sau](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/langhau/buoc-chan-1/so-sanh.png) · [Sheet](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/langhau/buoc-chan-1/anim-langhau-buoc-chan.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/langhau/buoc-chan-1/prompt.txt) |
| Lạc Kinh Hồng | 64% | 76% | 79% | 68% | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/chudat/buoc-chan-1/bon-huong.gif) · [Trước và sau](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/chudat/buoc-chan-1/so-sanh.png) · [Sheet](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/chudat/buoc-chan-1/anim-chudat2-buoc-chan.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/chudat/buoc-chan-1/prompt.txt) |
| Lạc Thanh Y | 76% | 71% | 79% | 71% | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/diepv/buoc-chan-1/bon-huong.gif) · [Trước và sau](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/diepv/buoc-chan-1/so-sanh.png) · [Sheet](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/diepv/buoc-chan-1/anim-diepv-buoc-chan.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/diepv/buoc-chan-1/prompt.txt) |
| Hạ Hầu Trấn | 47% | 75% | 73% | 72% | [GIF](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/thacsen/buoc-chan-1/bon-huong.gif) · [Trước và sau](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/thacsen/buoc-chan-1/so-sanh.png) · [Sheet](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/thacsen/buoc-chan-1/anim-thacsen-buoc-chan.png) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/thacsen/buoc-chan-1/prompt.txt) |

Mỗi thư mục có 16 PNG trong `frames/`. GIF từ atlas có hàng trên là bộ V3 trước sửa và hàng dưới là bản thử, bốn hướng xuống, trái, phải, lên ở khoảng 90 px. Riêng Hạ Hầu Liệt có thêm [mẫu trước](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/namcung/bon-huong.gif) để đối chiếu.

- Hạ Hầu Liệt dùng lại down-0 gốc, lấy thân, tay áo và đao từ dáng đứng gốc cho down-2, giữ bước hẹp. Đã sửa vai phải khi nhìn ngang và thu bước up-2. Đối chiếu điểm ảnh xác nhận giữ nguyên hàng trái và right-0, right-1 của mẫu trước.
- Mạnh Kình đổi cả bước trước sau dưới đai. Hạ Hầu Trấn dùng sheet có râu. Lạc Kinh Hồng và Lạc Thanh Y dùng lại chi tiết tay và vũ khí gốc ở các ô bị thiếu kiếm hoặc thừa tay. Nhờ kiểm kỹ chỗ giao giữa bao kiếm và vạt áo, độ sáng ủng khi luân phiên và biên độ tay ở cỡ nhỏ.
- [Kết quả đo](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/nhom-1/measures) từ [script](../kiem-nhan-vat.py) cho 10 hàng ngang đều vượt 55%. Ngưỡng này áp dụng cho trái và phải. Hàng xuống Hạ Hầu Trấn giữ nguyên. Cả năm sheet giữ nguyên khung 1 và 3. Đã xem từng pha và xác nhận 5 GIF đều có 4 khung 120 ms.
- Bản sao game 3dc30fd dùng 80 PNG đi mới cùng hành động đã duyệt của nhóm 1, giữ hành động gốc Hạ Hầu Liệt. Đóng lại 5 atlas, design/dong-atlas.py --check đạt. [Thước đo](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/nhom-1/thuoc.png) cho độ cao mắt khi đứng và khi ra chiêu lệch dưới 5% theo quan sát, sai số khoảng 2%. Chưa kiểm trực tiếp trong game, điện thoại hay chân dung.

## Còn lại

1. Đợt 2 còn tám người, giao theo nhóm bốn. Đề xuất nhóm 2 gồm uyennhi, thanhthuy2, tuyetvu, liumy. Nhóm 3 gồm thienco, donthien2, char, charf. Theo [yêu cầu từng hàng](07-claude-giao-13-0052.md), hàng trước sau chỉ thay chân, giữ thân, tay áo và vũ khí. Không thu lại hành động đã duyệt. Chỉ thay bộ chính khi chủ dự án duyệt dáng đi.
2. Giữ [đợt 1 đã duyệt](09-claude-giao-dot-2-0107.md). Đợt 3 sửa Ách, Vân Hạc, Tịch Dao áo tím thẫm, người chơi nữ và xóa dây câu vẽ sẵn của chín người theo danh sách trong cùng tài liệu. Giữ cần câu và tay, trình duyệt lại các khung sửa.
3. Không ghi đè sheet chính, frames, review, WebP, Muse, world-v3, Tần Mặc hay các bản thử cũ. Không chạy cut.cjs Tần Mặc hay tải đè v0.1.3-assets. Bản sao riêng drafts-2026-12-27-dot-1 chưa có mẫu Hạ Hầu Liệt và nhóm mới. Chưa commit, push, phát hành hay thay đổi issue.
4. Chờ chủ dự án duyệt chân dung và thế giới theo [C–E](../../2026-12-26/ke-hoach-issue-v3.md) và [F–M](../../2026-12-26/ke-hoach-issue-the-gioi-v3.md), quyết định catalog #12 và #13. Game đã có #149 và #150. Phần kiểm Tần Mặc trên điện thoại thuộc #150.
