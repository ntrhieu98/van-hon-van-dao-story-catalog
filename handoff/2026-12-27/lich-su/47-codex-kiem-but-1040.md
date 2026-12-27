# Kiểm 14 bản thử cuối của bộ chiêu · 27/12/2026 lúc 10 giờ 40

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25) theo [tiêu chí lần trước](46-claude-giao-1031.md#đạt-khi). Đã có 26 chiêu đạt, gồm `luu-thuy-2` và `hoi-ma-thuong-1`. Nếu 14 bản này đạt thì mời chủ dự án duyệt chung 40 chiêu. Nếu cần sửa thì chỉ rõ khung, tính từ 0.

## Hình và prompt

Các tệp thử chỉ có trên máy trong `assets/imagegen/hieu-ung/ban-thu/`. [Bảng 14 hàng](../../../assets/imagegen/hieu-ung/ban-thu/kiem-46.png) xếp theo thứ tự dưới đây. Mỗi thư mục có nguồn `gen.png`, nguyên văn prompt đã dùng ở `prompt.txt`, tám WebP, GIF, ảnh thử trên các nền và nhật ký. Định Căn có thêm `nui.png` và `nui.txt`.

- [Chín chiêu đã xử lý](../../../assets/imagegen/hieu-ung/ban-thu/check46.png) bằng `round46.py` và `thu-sua-45.py` từ nguồn cũ. Xem [bảng lỗi và cách sửa](46-claude-giao-1031.md#việc-1-xuất-chín-chiêu-bằng-script). Thứ tự là `khap-huyet-dieu-3`, `vong-nguyet-3`, `dinh-can-5`, `doan-huyen-3`, `van-tien-te-phat-4`, `pha-giap-thu-2`, `tuyet-lac-lien-thu-2`, `pha-quan-nhat-kich-2`, `thiet-bich-tran-2`. Một bông Tuyết Lạc được nâng 1 px cả tám khung để đủ lề. Kiểm lại phần đuôi tên khi chạm đất và đoạn thân rồng luồn dưới cán.
- `tinh-la-1` dùng `ink46.py`. Sheet gốc thiếu một hạt ở khung 3–5. Đã ghép hạt thứ bảy và vàng lá từ cùng sheet, làm sáng mép trong. Kiểm nhịp chòm sao đứt ở khung 5.
- `thien-la-vong-1` dùng `xuat.py`. Đã tăng sáng mép trong dây lưới trên đêm. Kiểm nút buộc và chân lưới lúc siết.
- `tu-mon-1`, `huu-mon-1`, `bat-mon-kim-toa-1` dùng `export.py` từng thư mục. Tử Môn khung 6 còn dải mực lớn. Hưu Môn khung 4 có khoảng mười giọt vàng, kiểm lại trên tuyết. Bát Môn có tám cổng và một khóa. Để lộ mặt và thân, đã nâng cổng sau giữa 55 px và bỏ đoạn xích khuất người. Cổng này cao hơn hai cổng bên, xích thứ tám chỉ hiện ngắn ở chân. Kiểm xem còn đọc ra vòng cổng và tám hướng xích không, nhất là khi chưa ghép nhân vật. Đã tách mảnh ở khung 6 và tăng sáng mép trong.
- [Đặt cạnh ba chiêu cũ](../../../assets/imagegen/hieu-ung/ban-thu/doi-chieu-but-1.png) theo thứ tự Tử Môn và Thanh Vụ, Hưu Môn và Thiết Bích Trận, Bát Môn và Thập Tam Kiếm Ảnh.

## Đã kiểm

`check46.py` kiểm đủ tệp, 112 khung, mỗi chiêu có tám hình khác nhau, lề nhỏ nhất 8,33%, trắng tối đa 6,85%. `atlas46.py` kiểm số khung và thời lượng GIF, đối chiếu 200/200 ô RGBA trùng WebP. Mỗi bộ `quyen` 5, `cung` 4, `quat` 3, `thuong` 2 và `but` 1 đều có `*-nam-chieu-N.png`, `*-w-e-r-N.png`, `*-atlas-N.png` 2048×1024 và nhật ký atlas.

Đã xem ảnh tĩnh, gồm năm chiêu Bút trên tuyết và đêm với nhân vật cao 80 px. Chưa xem đủ mọi khung ở 3×, GIF chạy liên tục hay thử trong game. Chưa duyệt, chưa phát hành, không commit.

## Giữ nguyên


- Không ghi đè bản thử cũ, hai chiêu R đã duyệt, bộ nhân vật đã phát hành, Tần Mặc, chân dung còn chờ, Muse hay `world-v3/`.
- Các chiêu đạt từ trước: `luu-van-thu-6`, `phong-hoi-3`, `tat-phong-hoan-2`, `thanh-phong-bat-tuyet-4`, `ban-nguyet-2`, `cuong-lang-dot-2`, `sa-bao-tram-4`, `huyet-nham-luyen-the-2`, `lac-diep-1`, `xuyen-huyet-3`, `thanh-vu-3`, `hoi-xuan-lien-cham-2`, `bach-mach-quy-nguyen-2`, `son-hoanh-2`, `nham-tiet-1`, `son-bang-2`, `that-thu-quy-nhat-3`, `linh-tien-1`, `truy-hon-tien-1`, `phong-hanh-thuat-2`, `xuyen-van-than-tien-2`, `loan-huyen-1`.
- Các việc chờ khác ở [bảng trạng thái](../../README.md#việc-và-trạng-thái), gồm ánh hồng tím mảnh ở bốn nhân vật.
- Claude giữ hai đề xuất issue game, chờ lệnh đăng: [đặt chân Huyết Nguyệt ở hàng 214/256](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png), và đặt Sơn Băng ở phía trước người đánh vì vách đá che người nếu đặt đúng tâm.
- Bản thử tới 10 giờ 10 đã sao lưu ở repo riêng tư, bản `drafts-2026-12-27-dot-3-chieu` và `drafts-2026-12-27-chieu-2`. Bản vẽ sau đó chưa sao lưu.
