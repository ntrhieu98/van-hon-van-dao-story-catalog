# Kiểm và tiếp tục ba luồng V4 · 27/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án dặn: studio gom một loạt để Codex vẽ một lượt rồi kiểm; "thiết lập prompt chuẩn để cho codex imagegen nó vẽ mà không mắc những lỗi nữa", "phân cho handoff xử lý từng mục". Các mốc chờ duyệt giữa chừng không chặn việc vẽ bản thử. Đưa hình vào dùng vẫn cần chủ dự án duyệt.

Đọc [prompt chuẩn](../../../docs/prompt-imagegen.md) trước, rồi chạy ba luồng dưới đây. Mở mục nào chỉ đọc mục đó.

| Thứ tự | Mục | Xong |
|---|---|---|
| 1 | [Người chơi](../muc/01-nhan-vat.md) | [ ] |
| 2 | [Quái, boss, linh thú](../muc/02-quai.md) | [ ] |
| 3 | [Bản đồ, đạo cụ](../muc/03-ban-do.md) | [ ] |
| 4 | [Trang bị, vũ khí, trang sức](../muc/04-trang-bi.md) | [ ] |
| 5 | [Vật phẩm](../muc/05-vat-pham.md) | [ ] |
| 6 | [Giao diện](../muc/06-giao-dien.md) | [ ] |
| 7 | [Hiệu ứng](../muc/07-hieu-ung.md) | [ ] |
| 8 | [NPC, dân làng](../muc/08-npc.md) | [ ] |
| 9 | [Chân dung, tranh](../muc/09-tranh.md) | [ ] |
| 10 | [12 Đạo Ảnh](../muc/10-dao-anh.md) | [ ] |

Mục đang dở thì làm tiếp trong thư mục đã có, không vẽ lại từ đầu.

## Chạy song song

Chủ dự án dặn: "codex tạo subagent xử lý song song nhiều luồng cùng lúc". Phiên chính mở ba `ve_hinh` cùng lúc (mức tối đa trong `.codex/config.toml`), mỗi agent một luồng, xong phần nào giao ngay phần kế trong luồng đó.

| Luồng | Mục, theo thứ tự |
|---|---|
| A · Người | 1 → 8 → 9 → 10 |
| B · Quái và hiệu ứng | 2 → 7 |
| C · Cảnh và đồ | 3 → 4 → 5 → 6 |

- Mỗi lượt giao một con, một nhân vật, một bản đồ hoặc một nhóm icon, với thư mục riêng. Lời giao gồm dòng việc, prompt của mục, ảnh tham chiếu, bảng kiểm.
- Luồng nào xong trước thì nhận phần cuối của luồng còn nhiều việc nhất.
- Chân dung HUD (Mục 6) chờ Mục 1.
- Chỉ phiên chính sửa `handoff/`.
- Tài khoản còn dưới 20% thì làm lần lượt.

## Cách giao

- Loại hình mới: trong mỗi luồng, làm một mẫu đạt bảng kiểm rồi mới làm tiếp cùng loại.
- Hết lượt mà còn việc: đánh dấu mục đã xong ở bảng trên, ghi dở tới đâu vào cuối tệp mục đó, rồi viết bản bàn giao mới cho Codex. Không kết thúc lượt mà không giao tiếp.
- Xong cả mười mục mới giao Claude kiểm.
- File game nêu trong các mục chỉ để đọc. Gặp số lượng khác mô tả thì ghi lại, không sửa mò.


## Điểm tiếp tục

Ba mục đầu còn dở. Đọc tiến độ ở cuối từng mục rồi giao ngay ba luồng. Mỗi lần giao một phần, xong thì chuyển tiếp trong cùng luồng. Chưa chuyển Claude kiểm. Giữ các việc chờ duyệt ở [bảng trạng thái](../../README.md).

- A · [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55). Ưu tiên pha chuyển chân nam hướng lên 2/6 và 3/7, sau đó các ô chưa đạt trái, xuống và kiểm hướng phải theo [mục 1](../muc/01-nhan-vat.md), dùng đúng hình que và mẫu từng hướng. Đối chiếu lỗi gốc ở [bản 79](../lich-su/79-claude-sua-quai-nam-v4.md). Sau người chơi đến NPC, tranh và Đạo Ảnh.
- B · [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36). Tiếp [mục 2](../muc/02-quai.md) với Huyễn Điệp (mob-butterfly), rồi Tàn Binh Cổ Thành theo bảng đợt 2. Đã sửa tay Khôi Lỗi và vẽ Phong Điêu. Lấy mẫu trong `assets/muse/reference/beasts/` nếu có đúng mã và nét Sa Hạt. Lưu riêng từng mã trong `assets/imagegen/hieu-ung/quai-v4-5/`. Sau quái đến [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58).
- C · [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56). Đã ghép ba lớp Vực Khởi Nguyên. Đã thử hai nền sect, lấy lần 2 để đối chiếu. Tiếp battlefield theo [mục 3](../muc/03-ban-do.md). Giữ nguyên thứ tự trang bị, vật phẩm và giao diện [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57).

## Kiểm thử

Đã kiểm 84 PNG không có điểm rời và giải mã 26 GIF của bốn hướng nam và sáu quái. Dùng `up/`, `right/`, `left/lan-2/`, `down/lan-2/`, Khôi Lỗi `mob-element-4/lan-2/` và năm thư mục quái còn lại. Các mục 1–3 có liên kết tới prompt thực tế cạnh từng bộ, [prompt cũ](../prompt-ba-luong-v4.md) dùng cho lượt trước. Đã xuất 18 ảnh làm sạch riêng ở mục 3. Dùng [script kiểm](../kiem-thu-v4.py) với `uv run handoff/2026-12-27/kiem-thu-v4.py THƯ_MỤC...` cho các bộ quái sáu tư thế và người bốn đứng tám đi. Script kiểm alpha, số vùng và đọc các khung GIF, không đánh giá được dáng hay độ trượt. Đã xem ảnh tĩnh, chưa xem GIF phát động trong game. Xem ghi chú sự cố tái xuất bản 3 trong mục 2. Khi đủ mười mục, Claude cần kiểm thêm với art-director và technical-artist như [bản 83](../lich-su/83-claude-sua-quai-5-nam-4.md).

## Không được ghi đè

Mọi bản thử cũ, `assets/muse/`, bộ V3, atlas và gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Không tạo issue game.
