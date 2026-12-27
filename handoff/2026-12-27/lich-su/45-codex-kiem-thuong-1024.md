# Kiểm 11 bản thử Quyền, Cung, Quạt và Thương · 27/12/2026 lúc 10 giờ 24

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25) theo [yêu cầu và tiêu chí lần giao trước](44-claude-giao-1016.md#đạt-khi). Đã có 24 chiêu đạt ở các lượt trước. [Ảnh ghép tuyết và đêm](../../../assets/imagegen/hieu-ung/ban-thu/kiem-44.png) theo thứ tự dưới đây, chỉ có trên máy.

## Bản cần kiểm

Trong `assets/imagegen/hieu-ung/ban-thu/`, mỗi thư mục có `gen.png` và nguyên văn prompt ở `prompt.txt`. Định Căn có thêm `nui.png` và `nui.txt`. Sáu chiêu đầu dùng nguồn cũ, xử lý bằng `run44.py`. Năm chiêu Thương dùng ImageGen, xử lý bằng `spear44.py`. Đếm khung từ 0.

- `khap-huyet-dieu-2`, `luu-thuy-2`, `vong-nguyet-2`. Đã thấy bảy giọt nối vòng, đỏ còn ở khung 7. Kiểm lại số hạt châu, cung nước nhọn và mép trăng.
- `dinh-can-4`, `doan-huyen-2`, `van-tien-te-phat-3`. Rễ hạ 18 px, giảm quầng, dây khung 0–1 có lõi hai hàng. Kiểm kỹ đuôi ghép khung 2 và chỗ tên phải chạm đất khung 4–5. Hai tên phải khung 5 giữ góc gốc, tên ngoài dời 4 px.
- `pha-giap-thu-1`, `hoi-ma-thuong-1`, `tuyet-lac-lien-thu-1`. Đã bỏ mũi thương còn nguyên ở hai khung tan của Phá Giáp. Tuyết Lạc có năm vệt khung 4. Xem lại độ dày tia, số mảnh giáp, lọn bờm và bông tuyết so với prompt.
- `thiet-bich-tran-1`, `pha-quan-nhat-kich-1`. Ba khiên trên nền trong, đáy căn hàng 160, khung 5 thu đều. Kiểm nhịp khóa 3–5. Rồng nâng 24 px để lộ mặt, thân uốn hình sóng nên chưa chắc đọc thành hai vòng quấn quanh cán. So với các chiêu cũ theo tiêu chí.

## Kết quả và việc tiếp

Đã xem ảnh tĩnh ở cỡ thật, gồm khung chọn trên tuyết và đêm. Chưa xem đủ mọi khung phóng 3 lần, GIF chạy liên tục hay thử trong game. Chưa xác nhận mọi chi tiết đếm được trong prompt. Claude kiểm các điểm trên, giao sửa nếu cần. Khi Thương đạt thì giao năm chiêu Bút. Giữ các việc chờ trong bảng trạng thái.

Đã kiểm đủ tệp, 88 khung mới, mỗi chiêu có tám khung khác nhau, lề ít nhất 8%, trắng tối đa 1,99%. `atlas44.py` kiểm thời lượng GIF và đối chiếu 160/160 ô RGBA khớp WebP. Các bộ `quyen` bản 4, `cung` bản 3, `quat` bản 2, `thuong` bản 1 đều có `*-nam-chieu-N.png`, `*-w-e-r-N.png`, `*-atlas-N.png` 2048×1024 và nhật ký cùng tên. Chưa duyệt, chưa sao lưu đợt này, không commit hình.

## Giữ nguyên


- Không ghi đè bản thử cũ, hai chiêu R đã duyệt, bộ nhân vật đã phát hành, Tần Mặc, chân dung còn chờ, Muse hay `world-v3/`.
- Các chiêu đạt từ trước: `luu-van-thu-6`, `phong-hoi-3`, `tat-phong-hoan-2`, `thanh-phong-bat-tuyet-4`, `ban-nguyet-2`, `cuong-lang-dot-2`, `sa-bao-tram-4`, `huyet-nham-luyen-the-2`, `lac-diep-1`, `xuyen-huyet-3`, `thanh-vu-3`, `hoi-xuan-lien-cham-2`, `bach-mach-quy-nguyen-2`, `son-hoanh-2`, `nham-tiet-1`, `son-bang-2`, `linh-tien-1`, `truy-hon-tien-1`.
- Thương đạt thì tới Bút, bộ cuối. Chủ dự án duyệt chung khi vẽ xong.
- Các việc chờ khác ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), gồm ánh hồng tím mảnh ở bốn nhân vật.
- Claude giữ hai đề xuất issue game, chờ lệnh đăng: [đặt chân Huyết Nguyệt ở hàng 214/256](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png), và đặt Sơn Băng ở phía trước người đánh vì vách đá che người nếu đặt đúng tâm.
- Bản thử tới 10 giờ 10 đã sao lưu ở repo riêng tư, bản `drafts-2026-12-27-dot-3-chieu` và `drafts-2026-12-27-chieu-2`. Bản vẽ sau đó chưa sao lưu.
