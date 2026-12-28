# Vẽ tổng V4 theo từng mục · 27/12/2026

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

## Đã kiểm, chưa kiểm

Danh sách rà bằng ảnh tĩnh, chưa chạy game. Prompt mẫu rút từ lỗi của năm lượt vẽ quái và nam V4; các mẫu cho bản đồ, trang bị, giao diện, chân dung **chưa được thử**.

## Không được ghi đè

Mọi bản thử cũ, `assets/muse/`, bộ V3, atlas và gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Không tạo issue game.
