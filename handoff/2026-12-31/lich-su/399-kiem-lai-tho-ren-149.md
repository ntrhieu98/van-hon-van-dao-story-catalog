# Kiểm lại nền và đáy gỗ của thợ rèn · 31/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Kiểm riêng mẫu thợ rèn [#149](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/149) thuộc [#106](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/106) theo [yêu cầu 398](398-sua-tho-ren-149.md). Chưa thay bộ đang dùng, chưa mở rộng sang NPC khác.

## Bản thử và cách kiểm

Ảnh không nằm trong Git. Lấy `Claude-149-v3.zip` từ [phiên sửa](https://app.devin.ai/sessions/5e688533c9a04a06a927729017e51b24), giải nén `unzip -n Claude-149-v3.zip 'assets/*'` từ gốc repo. Gói có cả [bản 2](../../../assets/imagegen/sheets/characters/ban-thu/chibi-31-106-2/) và [bản 3](../../../assets/imagegen/sheets/characters/ban-thu/chibi-31-106-3/). Chỉ dùng `cleanup.py`, không vẽ lại; [lời vẽ gốc](397-kiem-tho-ren-149.md#lời-vẽ-đã-dùng).

- [ ] Đối chiếu `roi/npc-tho-ren.png` hai bản. Kiểm `nen-10x.png` trên nền sáng và hồng: sạch vệt, không lẹm tóc, búa hay nút khăn. `go-10x.png`: không còn bậc 4 px quanh x = 679.
- [ ] Kiểm `diff.png` (trắng là điểm đổi), đếm mảnh ở alpha > 100, kiểm mốc `khung.csv`. Xem `so-90.png`, `so-240.png`, `chi-tiet.png` theo câu 2, 4, 6–8, 11–12 của [Studio](../../../AGENTS.md#studio-game-review-đồ-họa). Giữ nét dày và tỉ lệ đã chốt.
- [ ] Ghi phần chưa đạt hoặc chưa xem được. Chỉ khi mẫu qua kiểm mới chuyển sang NPC trưởng thành đứng thẳng. Giữ cả hai issue mở, không tự duyệt phát hành.

## Kết quả trước khi giao

PNG 881 × 1300, tọa độ từ góc trái trên. Chỉ đổi 727 điểm: 542 điểm về alpha 0 ở vùng vệt xám và 185 điểm nối đáy gỗ trong x = 664–690, y = 1277–1288. Ở alpha > 100, liên thông 8 hướng, bỏ được mảnh 454 điểm, còn một mảnh 677.208 điểm. Đế giày xa và gỗ vẫn y = 1288, giày gần y = 1298 ở alpha > 60. Không đổi bảng khung. Ở 10× không còn vệt hay bậc; ở 90 px vẫn đọc được búa, đe và giày trên hai nền. Chưa kiểm trong game, bóng và lớp che thật.

## Việc tiếp nối

- Codex tiếp tục [phần 2 bản 398](398-sua-tho-ren-149.md#2-việc-còn-lại-của-bản-396) theo [thứ tự và tiêu chí 396](396-sua-sau-kiem-395.md#codex-làm). Giữ lưu ý nhịp GIF #146 và lan can #151. Giữ tỉ lệ riêng của 202.
- Claude còn [kiểm V5 #159](../kiem-catalog-v5.md). Chủ dự án còn duyệt [66 icon](396-sua-sau-kiem-395.md#kết-quả). Giữ [việc tồn và đề xuất game](396-sua-sau-kiem-395.md#giữ-lại-cho-lượt-sau).
- Không ghi đè `chibi-31-106-3/` hoặc [các nguồn cũ](398-sua-tho-ren-149.md#giữ-lại-và-không-được-ghi-đè). Không sửa `duyet.md`, `.gitignore` hay game, không commit ảnh thử, không `ship`.
