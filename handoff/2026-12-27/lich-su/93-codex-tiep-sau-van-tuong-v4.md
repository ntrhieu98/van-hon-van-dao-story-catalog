# Tiếp tục V4 sau nhóm Vạn Tượng Thành · 27/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án dặn: studio gom một loạt để Codex vẽ một lượt rồi kiểm; "thiết lập prompt chuẩn để cho codex imagegen nó vẽ mà không mắc những lỗi nữa", "phân cho handoff xử lý từng mục". Các mốc chờ duyệt giữa chừng không chặn việc vẽ bản thử. Đưa hình vào dùng vẫn cần chủ dự án duyệt.

Đọc [prompt chuẩn](../../docs/prompt-imagegen.md) trước, rồi chạy ba luồng dưới đây. Mở mục nào chỉ đọc mục đó.

| Thứ tự | Mục | Xong |
|---|---|---|
| 1 | [Người chơi](muc/01-nhan-vat.md) | [ ] |
| 2 | [Quái, boss, linh thú](muc/02-quai.md) | [ ] |
| 3 | [Bản đồ, đạo cụ](muc/03-ban-do.md) | [ ] |
| 4 | [Trang bị, vũ khí, trang sức](muc/04-trang-bi.md) | [ ] |
| 5 | [Vật phẩm](muc/05-vat-pham.md) | [ ] |
| 6 | [Giao diện](muc/06-giao-dien.md) | [ ] |
| 7 | [Hiệu ứng](muc/07-hieu-ung.md) | [ ] |
| 8 | [NPC, dân làng](muc/08-npc.md) | [ ] |
| 9 | [Chân dung, tranh](muc/09-tranh.md) | [ ] |
| 10 | [12 Đạo Ảnh](muc/10-dao-anh.md) | [ ] |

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

Chưa xong mục nào trong mười mục. Giữ các việc chờ duyệt trong [bảng trạng thái](../README.md). Nếu khi nhận việc hạn mức vẫn dưới 20% thì xử lý từng phần. Đọc cuối từng tệp mục để lấy bản gần nhất, số đo và prompt thực tế.

- A · [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55). [Mục 1](muc/01-nhan-vat.md) dùng `up/lan-3/`, `left/lan-4/`, `down/lan-3/`, `right/` của nam. Đã đổi chân trụ ở [hai nhịp nối](muc/01-nhan-vat.md#hướng-xuống-lần-3). Soát nét nối ống chân ô 7. Kiểm bề ngang đầu hướng lên, mép vải sát đai và quần xa bên trái 4→5. Phải đã kiểm lại ở 5×. Cần soát độ trượt, cỡ đầu và nhịp nối cả bốn hướng. Xem [lỗi gốc](lich-su/79-claude-sua-quai-nam-v4.md). Sau đó còn hành động nam, nữ, NPC, tranh và Đạo Ảnh.
- B · [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36). [Mục 2](muc/02-quai.md) đã có Huyễn Điệp và Tàn Binh Cổ Thành. Ghi lại để sửa riêng kiếm và khiên lúc attack của Tàn Binh. Đã xuất hai bộ Bí Cảnh, xem [prompt, ảnh và lỗi tay đánh](muc/02-quai.md#bí-cảnh-hồn-thú--mob4-ghost-8). Đã xuất [ba bộ Huyết Nham Hiệp, prompt và lỗi cần soát](muc/02-quai.md#huyết-nham-hiệp). Cần sửa càng nhỏ của Xích Nham Giải ở hurt. Đã xuất [ba bộ Thiên Công Thành và ghi chú cần kiểm](muc/02-quai.md#thiên-công-thành). Đã xuất [ba bộ Bắc Cương, prompt và điểm cần kiểm](muc/02-quai.md#bắc-cương). Đã xuất [Vạn Tượng Thành](muc/02-quai.md#vạn-tượng-thành). Tiếp Diêu Quang Mộng Cảnh với boss Mộng Giao `boss3-14`, Mộng Cốt Vương `boss3-7`, Mộng Thủy Quái `boss4-4`. Chọn nền theo màu từng con, không dùng nguyên bước ép xanh lá xuống bằng đỏ của nhóm lửa cho quái tông lạnh. Lấy mẫu đúng mã trong `assets/muse/reference/beasts/` và nét Sa Hạt. Lưu riêng từng mã trong `assets/imagegen/hieu-ung/quai-v4-5/`. Giữ ghi chú các lỗi cần kiểm lại của từng con và sự cố tái xuất bản 3. Sau quái đến [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58).
- C · [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56). [Mục 3](muc/03-ban-do.md) tiếp nền chutuoc rồi tuyetvuc từ main game. Vực Khởi Nguyên đã ghép ba lớp, sect lấy lượt 2, battlefield giữ lượt 1 để sửa hình học. Đã xuất [sea](muc/03-ban-do.md#nền-sea), cần kiểm mép đường phía đông. Đã [soát đế 18 ảnh](muc/03-ban-do.md#soát-đế-18-ảnh), còn so màu vật liệu. Sau cảnh đến trang bị, vật phẩm và giao diện [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57).

## Kiểm thử

Vạn Tượng Thành, Bắc Cương, Thiên Công Thành và Huyết Nham Hiệp mỗi nhóm đã kiểm 18 PNG không điểm rời, ba sheet không chạm biên ô và giải mã chín GIF. Lượt Bí Cảnh kiểm 12 PNG không điểm rời, hai sheet không chạm biên ô và giải mã sáu GIF. Chưa kiểm nhịp thật. Lượt trước đã kiểm 96 PNG không điểm rời và giải mã 32 GIF của bốn hướng nam cùng tám bộ quái, trong đó Khôi Lỗi dùng lan-2. Dùng `uv run handoff/2026-12-27/kiem-thu-v4.py THƯ_MỤC...` với [script kiểm](kiem-thu-v4.py). Đã xem ảnh tĩnh, chưa thử trong game. Số đo trên PNG chưa xác nhận độ trượt khi chơi. Khi đủ mười mục, Claude kiểm thêm với art-director và technical-artist như [bản 83](lich-su/83-claude-sua-quai-5-nam-4.md).

## Không được ghi đè

Mọi bản thử cũ, `assets/muse/`, bộ V3, atlas và gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Không tạo issue game.
