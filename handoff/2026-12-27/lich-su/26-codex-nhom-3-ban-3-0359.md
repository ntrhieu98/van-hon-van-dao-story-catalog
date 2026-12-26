# Kiểm bước chân nhóm 3 bản 3 và dây câu bản 1 · 27/12/2026 lúc 03 giờ 59

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Nhờ kiểm độc lập hai phần của [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17) theo [bảng lỗi, nguồn và tiêu chí 03 giờ 55](25-claude-giao-sua-0355.md). Chỉ dùng script, không gọi ImageGen. Chưa có duyệt của chủ dự án.

## Bước chân

[Ảnh 75 px](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/dot-2-kiem-0355-v3.png) theo thứ tự bảng. Bốn cột đầu đi trái, bốn cột cuối lần lượt đi phải, phải, xuống và lên theo hàng. Xem lại ở 3× và GIF, nhất là tay chân, số tua và mép ghép.

| Mã | Đổi chân ngang | Bản 3 | Điểm cần kiểm |
|---|---|---|---|
| thienco | 62% | [3×](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/thienco/buoc-chan-3/phong-to.png) · [So sánh](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/thienco/buoc-chan-3/so-sanh.png) · [GIF](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/thienco/buoc-chan-3/bon-huong.gif) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/thienco/buoc-chan-3/prompt.txt) · [Đo](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/thienco/buoc-chan-3/kiem-tra.txt) | Trái 2 ghép đuôi đai từ trái 0 dưới ngọc. Ủng trái 0 và ảnh lật đo lẫn vạt áo, xem bằng mắt. |
| donthien2 | 55% | [3×](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/donthien2/buoc-chan-3/phong-to.png) · [So sánh](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/donthien2/buoc-chan-3/so-sanh.png) · [GIF](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/donthien2/buoc-chan-3/bon-huong.gif) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/donthien2/buoc-chan-3/prompt.txt) · [Đo](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/donthien2/buoc-chan-3/kiem-tra.txt) | Trái 2 hạ màu dây quấn, nâng bàn chân trước 2 px. Lên 0 ghép đầu bịt cán liềm, lên 2 sửa đốm tím. |
| char | 62% | [3×](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/char/buoc-chan-3/phong-to.png) · [So sánh](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/char/buoc-chan-3/so-sanh.png) · [GIF](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/char/buoc-chan-3/bon-huong.gif) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/char/buoc-chan-3/prompt.txt) · [Đo](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/char/buoc-chan-3/kiem-tra.txt) | Hạ màu ống ủng trái 0 và 2. Xuống 2 lấp bóng tua bên nút. |
| charf | 28% | [3×](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/charf/buoc-chan-3/phong-to.png) · [So sánh](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/charf/buoc-chan-3/so-sanh.png) · [GIF](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/charf/buoc-chan-3/bon-huong.gif) · [Prompt](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/charf/buoc-chan-3/prompt.txt) · [Đo](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/charf/buoc-chan-3/kiem-tra.txt) | Trái 0 dùng váy và tay trái 2, giữ chân trái 0 dời −5 và +3 px. Đã xóa mảnh ở trái 2. Theo ngoại lệ váy dài, kiểm chân gần và xa ở 75 px. |

Đã mở vùng sửa phóng to và ảnh 75 px, kiểm 4 sheet, 64 PNG, 16 ảnh lật, khung ngoài danh sách giữ nguyên, mỗi GIF đủ 4 pha. Chạy [do-lech-khung.py](../do-lech-khung.py) và các hàm stride, side của [kiem-nhan-vat.py](../kiem-nhan-vat.py) với bước chuẩn hóa sprite cho side. Cao lệch tối đa 2 px, sáng tối đa 112%, mặt lắc 3–6 px. Chưa đóng atlas hay xem GIF chạy thật.

## Dây câu

[So sánh 3×](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/day-cau-1/so-sanh.png) · [18 PNG](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/day-cau-1/) · [Cách sửa](../../../assets/imagegen/sheets/characters/ban-thu/13-nhan-vat/day-cau-1/prompt.txt). Mỗi hàng có hai cặp trước và sau, khung 0 rồi khung 1. Đã kiểm khổ ảnh, xem phần chênh lệch với nguồn, đầu cần và các chỗ dây chạm nhân vật. Nhờ rà lại từng điểm ngoài vùng dây, hai vòng dây chùng và giày Chu Đạt, tay Nam Cung và giày Tuyết Vũ. Cần giữ nguyên cần, không sót dây, phao hoặc lỗ trên nhân vật.

## Việc tiếp theo

- Nếu còn lỗi ghi rõ mã, hướng, khung và vị trí. Cùng lỗi sửa ba lần chưa được thì giao Chủ dự án. Khi nhóm 3 đạt, giao Codex phần còn lại của đợt 3 theo [kế hoạch](09-claude-giao-dot-2-0107.md#đợt-3-chi-tiết).
- Giữ [các phần đã đạt, chưa kiểm và việc chuyển tiếp](25-claude-giao-sua-0355.md#đã-chốt-đạt-không-sửa-thêm) cùng [bảng trạng thái](../../README.md#việc-và-trạng-thái). Chưa kiểm trong game, trên điện thoại, chân dung hay lớp trang phục. Chưa sao lưu các bản từ 02 giờ 36.
- Gom ba mẫu [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25) cùng bước chân khi gửi duyệt. Chờ duyệt trước khi vẽ 37 chiêu, thay bộ đợt 1 và đề xuất issue game về chân Huyết Nguyệt theo bàn giao trước.
- Không ghi đè sheet chính, frames chính, review, WebP đang dùng, Muse, world-v3, Tần Mặc hay bản thử cũ. Không commit hình chưa duyệt.
