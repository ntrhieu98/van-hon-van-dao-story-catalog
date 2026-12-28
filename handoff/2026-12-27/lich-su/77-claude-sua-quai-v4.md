# Vẽ lại ba con quái V4, rồi khung đứng và đi của nam V4 · 27/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude kiểm đợt 1: ba con [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) chưa đạt, tám icon [#10](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/10) đạt và chờ duyệt, không vẽ lại. Điểm và lỗi ở [bản chấm](../cham-v4.md). Prompt cũ ở [đây](../prompt-dot-1-v4.md), ảnh mẫu và cách lưu ở [đầu bài](75-claude-icon-quai.md).

## Việc 1: vẽ lại ba con

Lưu vào `assets/imagegen/hieu-ung/quai-v4-2/<mã>/`, đủ tệp như đợt 1. Đổi đường dẫn trong `tools/build-v4.mjs` sang `quai-v4-2`. Đính kèm sheet cũ để giữ tạo hình.

| Con | Sửa | Thêm vào prompt |
|---|---|---|
| Cuồng Lang, `mob4-desert-2` | Không còn mảnh hồng ở bờm. `hurt` giật lùi trên bốn chân. `run` là một nhịp chạy rõ, đỡ nhảy so với `idle`. | `Four-legged animal in every pose. Hurt: recoil backwards with all paws near the ground, never standing upright. No pink or red marks in the mane.` |
| Sa Hạt, `mob4-desert-0` | Góc 3/4 ngang giống hình gốc và sói, đầu quay phải. Đuôi giữ cùng số đốt và chiều dài ở cả sáu hình. Chân bám cùng một mốc đất. | `Three-quarter side view like image 1, not top-down. Same tail length and segment count in all 6 poses; the attack only curls the tail forward over the head.` Chân phía xa được che một phần theo phối cảnh, miễn đếm được là con vật tám chân. |
| Cổ Lôi Giao, `boss4-11` | Đầu cùng cỡ ở cả sáu hình (lệch tối đa 5%). Bỏ sét, lửa rời. `run` giữ dáng cuộn gần `idle`, chỉ đổi nhịp uốn. | `Identical head size in all 6 poses. No fire, no lightning. The move pose keeps the idle coil and only shifts the wave of the body.` |

Đạt khi đủ tiêu chí đợt 1 của #36 (trừ mục duyệt), tách nền không còn viền màu khi phóng 3 lần, và GIF không nhảy mốc chân.

## Việc 2: nam V4 đứng và đi

Làm sau việc 1, theo [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), [mẫu đã duyệt #48](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/48) và [quy cách V4](../../../docs/nhan-vat-v4.md). Prompt và tiêu chí nằm trong issue.

## Đã kiểm, chưa kiểm

Đã xem sheet, ảnh so sánh và GIF. Chưa kiểm trong game. Số đo cỡ đầu rồng là đo tay.

## Không được ghi đè

`quai-v4-1/`, `nong-san-1/`, mẫu nam trong `ban-thu/`, ảnh trong `assets/muse/`, bộ V3, atlas và gói đã phát hành. Không tự duyệt, commit hay phát hành. Các dòng chờ duyệt ở [bảng trạng thái](../../README.md#việc-và-trạng-thái) giữ nguyên.

Xong thì giao Claude kiểm, kèm prompt đã dùng.
