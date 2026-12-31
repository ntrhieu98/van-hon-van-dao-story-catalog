# Kiểm các bản sửa lần hai · 01/01/2027

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Đối chiếu [bản 404](404-sua-sau-kiem-doc-lap.md) và [tiêu chí Studio](../../../AGENTS.md#studio-game-review-đồ-họa). Lấy riêng gói cần kiểm tại [phiên làm hình](https://app.devin.ai/sessions/5e688533c9a04a06a927729017e51b24), giải nén ở thư mục trống. Bảng, GIF và CSV xem được ngay; để dựng lại cần các nguồn cũ tương ứng. Các thư mục dưới đây đều thuộc `assets/imagegen/`, không nằm trong Git. Không thay bản đã duyệt.

| Gói | Nguồn, prompt đã dùng và phần cần kiểm |
|---|---|
| `Claude-146-v5.zip` | `hieu-ung/ban-thu/01-chieu-kiem-5/`, `thu.txt`, hai tư thế từ cuối đâm đến đứng; xem `luu-van-thu/cham.png` và tám GIF. So đuôi 250–450 ms và thu 490–750 ms với [bản 4](../../2026-12-31/lich-su/400-kiem-chieu-cau.md). |
| `Claude-story-9.zip` | `sheets/characters/ban-thu/b7-story-9/`, so [bản 8](../../2026-12-31/lich-su/401-kiem-story-8.md) trong `so-90.png`, `so-270.png`, `can.png`. Prompt `404/source.txt`, `602/prompt.txt`, `308/prompt.txt`, `310/prompt.txt`; `so.py` sửa kim 504 và sẹo 204 từ ảnh cũ, `204/khung.csv` đổi vị trí lớp đao. Đã so `dao.png` trùng từng byte với `b7-vu-khi-story-2/roi/xich-nham-ma-dao.png`. Không sửa 402, 302. |
| `Claude-rong-boss-01.zip` | `quai/ban-thu/toa-ky-rong-5/stand.txt` và `sheets/characters/ban-thu/boss-noi-01-3/{loi-giao,thach-linh}/new.txt`. Nguồn trước ở [402](../../2026-12-31/lich-su/402-kiem-rong-boss.md). Kiểm tám khung rồng 2.400 ms với `yen.csv`: tọa độ yên 346–351 px, đuôi 493–496 px; một dáng mới thay đổi chiều cao, không phải tám dáng vẽ riêng. Hai boss có 13 khung mỗi con; đối chiếu `bong.png`, `khung.csv` và GIF. |
| `Claude-nu-canh-2.zip` | Trong `sheets/characters/ban-thu/`, `b7-phac-ao-canh-2/canh.txt` là phác tĩnh, `b7-nu-bay-he-2/` chứa bảng, ảnh ghép và GIF. Giữ cỡ vũ khí của [403](../../2026-12-31/lich-su/403-kiem-phac-va-nu.md). Xem tay ở `tay.png`, đối chiếu 17 khung mỗi hệ và 42 GIF. Kiểm bóng theo đế giày, cả lúc rời đất. |
| `Nu-2-nguon-A.zip`, `Nu-2-nguon-B.zip` | Chỉ cần khi dựng lại bộ nữ. Giải nén cùng gói xem rồi chạy `python3 ghep.py`, `python3 xem.py` trong `b7-nu-bay-he-2/`. Lấy thân theo cột `source` và prompt `.txt` cùng tên, riêng thân chạy dùng chung theo 403. Thân mới: `quyen/*c.png`, `but/mid.png`. Các phần còn lại chỉnh góc, lớp ghép và nhịp bằng bảng và mã dựng. |

Đã giải mã 21 cặp GIF nữ: ảnh cùng khung trùng nhau, thời lượng bản chậm gấp bốn. Trên thân gốc sau đổi cỡ, mọi điểm nắm khai báo đều có alpha trên 100. Đáy thân chạy ở y = 347–348, khung 8 và 11 ở y = 338 trên khung 600 × 440. Đây không phải chứng cứ tay ôm cán hay chân không trượt ngang.

Kiểm hai hướng, nền sáng/tối, cỡ 90/270 px, GIF ở 1× và ¼×; nêu câu Studio, khung và hướng lỗi. Giữ các việc chờ quyết định, việc chưa kiểm trong game và nguồn được bảo vệ theo [404](404-sua-sau-kiem-doc-lap.md#việc-chưa-làm-và-giới-hạn). Chưa duyệt, không phát hành hay đóng issue mẹ.
