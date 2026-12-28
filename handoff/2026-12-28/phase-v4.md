# Chia phase V4

Chủ dự án chốt 28/12/2026: "chia phase đi sâu fix từng phần một, tránh tổng hợp không kiểm soát được". Bảng này thay cách chạy ba luồng song song.

## Luật

1. Mỗi lúc chỉ **một phase** mở. Một phase là một đối tượng, một loại việc, tối đa 16 hình.
2. Thứ tự trong phase: Codex vẽ → Claude kiểm → Codex sửa → chủ dự án duyệt. Được duyệt mới mở phase sau.
3. Không vẽ trước, không sửa kèm việc của phase khác. Thấy lỗi ngoài phase thì ghi một dòng vào "Ghi lại để sau".
4. Cùng một lỗi sửa ba lần chưa được thì dừng, giao chủ dự án.
5. Mỗi phase kết thúc bằng một ảnh so sánh và một GIF để chủ dự án xem.
6. Phase chưa mở thì để `Bị chặn` trong [bảng việc](../README.md), không để `Sẵn sàng`.

## V4 tách riêng cho tới khi đạt chuẩn

Chủ dự án chốt 28/12/2026: "phần fix V4 là tách rời cho đến khi đạt tiêu chuẩn mới merge vào main".

- **Duyệt một phase chỉ mở phase sau**, không phải lệnh merge. Hình V4 đã duyệt vẫn nằm trong thư mục bản thử, không thay bộ đang dùng, không thêm ngoại lệ `.gitignore`, không `ship`, không phát hành.
- **Repo game:** mọi code V4 nằm trên nhánh của [PR #294](https://github.com/giathanh/van-hon-van-dao/pull/294), giữ dạng nháp. Sửa thêm thì làm trên nhánh đó, không mở PR V4 khác vào `main`. Chơi thử bằng cách chạy nhánh này trên máy.
- **Trên `main` của repo này** chỉ có tài liệu điều phối (bàn giao, luật, prompt, script đo) vì bot đọc từ đó. Bốn ảnh `v4-nam-4/` đã duyệt từ trước thì giữ nguyên.
- **Chỉ merge khi** đủ cả ba: mọi phase chủ dự án chọn cho bản đầu đã duyệt, đã chơi thử trong game đạt, và chủ dự án nói rõ "merge V4".

## Các phase

Chủ dự án dặn 28/12/2026: làm sáu task đã ghim (#36, #54, #55, #56, #57, #58) trước, rồi tới yêu cầu mới (#62, #63); "cái nào common thì sắp xếp làm luôn". Việc cùng một đối tượng được gộp vào một phase để mỗi hình chỉ sửa một lần. Mỗi task ghim có mẫu được duyệt rồi mới vẽ hàng loạt.

| Phase | Làm gì | Số hình | Duyệt điều gì | Issue |
|---:|---|---:|---|---|
| **1 · đang mở** | Nam đứng yên: hướng phải, rồi hướng xuống | 16 | Nhịp thở mềm, không nhấp nháy | [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) |
| 2 | Nam đi hướng phải và xuống: sửa màu giày, tay thiếu, cỡ đầu; nối êm với khung đứng mới | 16 | Đứng sang đi không nhảy hình, không đổi màu | [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) |
| 3 | Nam đi hướng trái và lên: sửa tóc tím, áo xám, cỡ đầu | 16 | Bốn hướng là cùng một người | [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) |
| 4 | Nam thi pháp hướng phải 10 khung, sửa mặt lúc gục 6 khung | 16 | Có lấy đà, ra lực, thu về; màu không đổi | [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) |
| 5 | Cuồng Lang: đổi nét và màu cả sáu tư thế | 6 | Quái và nam nhìn như một người vẽ | [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) |
| 6 | Sa Hạt, Cổ Lôi Giao: đổi nét, màu, rồi sửa luôn lỗi dáng và cỡ | 12 | Mẫu quái dùng được cho cả nhóm | [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) |
| 7 | Nữ đứng yên hướng phải và xuống, theo nhịp thở đã duyệt ở Phase 1 | 16 | Nữ và nam cùng một bộ | [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55) |
| 8 | Vực Khởi Nguyên: nền, lớp mây đảo, tiền cảnh; đá giếng, xe gỗ, lư hương và tối đa 10 đạo cụ từ `prop3-7` | 16 | Người, quái, cảnh đặt chung thấy hợp màu | [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56) |
| 9 | 16 icon chiêu đầu tiên, khớp hiệu ứng đã duyệt | 16 | Nhận ra chiêu ở cỡ trong game | [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57) |
| 10 | 7 vũ khí cầm tay và nam đánh kiếm 8 khung | 15 | Vũ khí nằm đúng tay, đòn có lực | [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) |
| 11 | Rồng cưỡi: 12 khung bay và 4 khung nam ngồi | 16 | Thân duỗi dài, uốn lượn, người ngồi đúng lưng | [#63](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/63) |

Lỗi cụ thể của Phase 2, 3, 6 nằm ở bảng "Claude kiểm để thử trong game" trong [bản 122](lich-su/122-claude-ba-luong-v4.md). Phase 2 và 3 giữ khung đang đạt, chỉ sửa khung lỗi.

**Phase 12 trở đi** áp mẫu đã duyệt cho phần còn lại, vẫn chia tối đa 16 hình mỗi phase. Claude viết chi tiết khi tới lượt.

| Thứ tự | Phần còn lại | Issue |
|---:|---|---|
| 1 | Nam: đứng và thi pháp các hướng khác, đánh theo vũ khí, cử chỉ khi afk | [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) |
| 2 | 14 quái quá ngưỡng nét, linh thú | [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) |
| 3 | Nữ đủ bộ, NPC, dân làng | [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55) |
| 4 | Bản đồ và đạo cụ còn lại, icon, giao diện, vật phẩm, trang bị, hiệu ứng | [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56), [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57), [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) |
| 5 | Rồng đứng yên, phượng, hạc, hồ ly | [#63](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/63) |
| 6 | Chân dung, tranh, 12 Đạo Ảnh (làm cuối vì nhiều nhất, 937 hình) | [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55), [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56) |

## Ghi lại để sau

- Tiến độ, bản thử và lỗi tồn của ba luồng cũ: [bản 122](lich-su/122-claude-ba-luong-v4.md). Mười danh sách trong `2026-12-27/muc/` giữ làm tra cứu, không phải lệnh vẽ.
- [PR game #294](https://github.com/giathanh/van-hon-van-dao/pull/294): quái lệch mặt đất khi đổi tư thế vì ảnh cắt sát; script chép hình bỏ qua thư mục `lan-*` và `net-mem/`. Xử lý trước khi thử Phase 5 trong game.
- Repo game cần hai issue để chạy khung đứng, thi pháp và tọa kỵ mới. Làm trên nhánh V4 sau khi mẫu của phase tương ứng được duyệt, không vào `main`.
