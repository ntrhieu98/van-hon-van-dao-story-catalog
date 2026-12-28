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

| Phase | Làm gì | Số hình | Duyệt điều gì | Issue |
|---:|---|---:|---|---|
| **1 · đang mở** | Nam đứng yên: hướng phải, rồi hướng xuống | 16 | Nhịp thở mềm, không nhấp nháy | [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) bước 1 |
| 2 | Nam thi pháp hướng phải | 10 | Có lấy đà, ra lực, thu về; màu không đổi | [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) bước 2 |
| 3 | Rồng cưỡi: 12 khung bay và 4 khung nam ngồi | 16 | Thân duỗi dài, uốn lượn, người ngồi đúng lưng | [#63](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/63) |
| 4 | Cuồng Lang đổi nét và màu | 6 | Quái và nam nhìn như một người vẽ | [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) |

Bốn phase này chốt bốn mẫu: chuyển động nhẹ, chuyển động có lực, tọa kỵ, quái. Phase 5 trở đi áp mẫu đã duyệt cho phần còn lại, theo thứ tự dưới. Claude chỉ viết chi tiết khi tới lượt.

| Phase | Nhóm việc, chia tiếp thành phần tối đa 16 hình | Issue |
|---:|---|---|
| 5 | Nam: đứng trái và lên, sửa bốn hướng đi | [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) bước 3, [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) |
| 6 | Nam: thi pháp xuống và lên, đánh theo vũ khí, cử chỉ khi afk | [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) bước 4–6 |
| 7 | Rồng đứng yên, rồi phượng, hạc, hồ ly, mỗi con một phần | [#63](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/63) |
| 8 | 16 quái quá ngưỡng nét, hai con một phần | [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) |
| 9 | Nữ, rồi Đạo Ảnh, NPC | [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55) |
| 10 | Bản đồ và đạo cụ, chân dung và tranh | [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56) |
| 11 | Icon và giao diện | [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57) |
| 12 | Hiệu ứng, vũ khí cầm tay | [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) |

## Ghi lại để sau

- Tiến độ, bản thử và lỗi tồn của ba luồng cũ: [bản 122](lich-su/122-claude-ba-luong-v4.md). Mười danh sách trong `2026-12-27/muc/` giữ làm tra cứu, không phải lệnh vẽ.
- [PR game #294](https://github.com/giathanh/van-hon-van-dao/pull/294): quái lệch mặt đất khi đổi tư thế vì ảnh cắt sát; script chép hình bỏ qua thư mục `lan-*` và `net-mem/`. Xử lý trước khi thử Phase 4 trong game.
- Repo game cần hai issue để chạy khung đứng, thi pháp và tọa kỵ mới. Làm trên nhánh V4 sau khi mẫu của phase tương ứng được duyệt, không vào `main`.
