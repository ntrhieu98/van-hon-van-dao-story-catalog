# Kiểm năm chiêu Kiếm · 27/12/2026 lúc 07 giờ 59

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm bốn bản thử của [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25) theo [tiêu chí đã giao](32-claude-giao-kiem-0753.md#đạt-khi) và [quy cách](../hieu-ung-chieu.md). Xem [năm chiêu ở cỡ thật](../../../assets/imagegen/hieu-ung/ban-thu/kiem-nam-chieu.png) theo thứ tự thường, Q, W, E, R. Hình thử và prompt nằm trên máy, chưa đưa lên Git.

| Bản thử | GIF ba nền | Prompt đã dùng | Điểm cần kiểm |
|---|---|---|---|
| Lưu Vân Thứ 5 | [400 ms](../../../assets/imagegen/hieu-ung/ban-thu/luu-van-thu-5/chieu.gif) | [Giữ gen.png và prompt bản 4](../../../assets/imagegen/hieu-ung/ban-thu/luu-van-thu-5/prompt.txt) | [Tám khung 128 px trên cát, tuyết và đêm](../../../assets/imagegen/hieu-ung/ban-thu/luu-van-thu-5/ba-nen.png). Kiểm độ rõ trên tuyết. |
| Phong Hồi 1 | [600 ms](../../../assets/imagegen/hieu-ung/ban-thu/phong-hoi-1/chieu.gif) | [Q](../../../assets/imagegen/hieu-ung/ban-thu/phong-hoi-1/prompt.txt) | Một kiếm ngang và hai dải gió khép lại. |
| Tật Phong Hoàn 1 | [600 ms](../../../assets/imagegen/hieu-ung/ban-thu/tat-phong-hoan-1/chieu.gif) | [W](../../../assets/imagegen/hieu-ung/ban-thu/tat-phong-hoan-1/prompt.txt) | Vòng dẹt nở rộng. Đã nâng vành sau, còn chạm tóc và vạt áo ở pha tụ. |
| Thanh Phong Bất Tuyệt 1 | [600 ms](../../../assets/imagegen/hieu-ung/ban-thu/thanh-phong-bat-tuyet-1/chieu.gif) | [E](../../../assets/imagegen/hieu-ung/ban-thu/thanh-phong-bat-tuyet-1/prompt.txt) | Đếm được năm dải ở khung 2–5. Kiểm bóng kiếm nhỏ ở từng đầu dải và ánh bạc đi lên. |

## Codex đã kiểm

- Lưu Vân Thứ dùng script, sao 7–11 px đổi chỗ từng khung, phản chiếu ở khung 2–5 và năm hạt ở khung 3–6. So WebP giải mã với bản 4, không đổi điểm ảnh ngoài vùng thêm. Q/W/E dùng ImageGen theo mẫu chất liệu Thập Tam Kiếm Ảnh 3 rồi thêm sao 9–11 px ở cỡ 192. Dùng WebP ngay trong mỗi thư mục, bỏ qua bản trung gian trong `truoc-lap-lanh/`.
- Đã xem các khung, ảnh ghép ba nền và [W/E phủ lên nhân vật 80 px](../../../assets/imagegen/hieu-ung/ban-thu/kiem-w-e.png). Mặt và thân trên còn rõ. Đã đọc thời lượng và số khung GIF. Claude xem lại chuyển động liên tục ở tốc độ thật, nhất là pha tan và độ ổn định của tâm. Chưa thử trong game hay trên điện thoại.
- [Atlas thử](../../../assets/imagegen/hieu-ung/ban-thu/kiem-atlas.png) 2048 × 1024 chứa đủ 40 khung, dùng 960 hàng. Cắt lại khớp toàn bộ RGBA, không chạm mép. Trắng tối đa 4,87% theo [số đo](../../../assets/imagegen/hieu-ung/ban-thu/kiem-atlas.txt). Thập Tam Kiếm Ảnh 3 dùng nguyên bản [đã duyệt](../../duyet.md).

## Việc tiếp theo

Nếu còn lỗi, giao Codex vị trí và tiêu chí sửa. Nếu bộ Kiếm đạt, giao tiếp Đao trong 34 hiệu ứng còn lại, từng vũ khí một. Chỉ chủ dự án duyệt hình. Chưa thay hay phát hành bản thử.

Giữ [các việc chờ](../../README.md#việc-và-trạng-thái). Sau bản giao này, chủ dự án [đã duyệt](../../duyet.md) 13 dáng đi, dây câu và đợt 3: đưa việc [thay bộ nhân vật](../thay-bo-nhan-vat.md) vào bản giao Codex kế tiếp, làm trước phần vẽ chiêu. Claude giữ đề xuất issue game đặt chân Huyết Nguyệt ở hàng 214/256, chờ lệnh đăng. Các bản từ 02 giờ 36 chưa sao lưu. [Giới hạn từ bản trước](32-claude-giao-kiem-0753.md#giữ-từ-các-bản-trước) vẫn áp dụng. Không ghi đè sheet chính, frames, review, chân dung, WebP đang dùng, Muse, world-v3, Tần Mặc, bản cũ hay hai mẫu đã duyệt. Không commit hình chưa duyệt.
