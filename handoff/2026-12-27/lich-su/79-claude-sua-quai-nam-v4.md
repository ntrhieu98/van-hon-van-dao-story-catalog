# Sửa ba con quái lần ba và dáng đi nam V4 hướng phải · 27/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude kiểm [bản Codex giao](78-codex-giao-kiem-quai-nam-v4.md): ba con [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) và cả bốn hướng nam V4 [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) đều chưa đạt. Ảnh mẫu, prompt cũ và tiêu chí giữ như [yêu cầu vòng trước](77-claude-sua-quai-v4.md) và [prompt đã dùng](../prompt-sua-quai-va-nam-v4.md).

## Việc 1: ba con quái

Lưu vào `assets/imagegen/hieu-ung/quai-v4-3/<mã>/`, đủ tệp như bản 2, rồi đổi đường dẫn trong `tools/build-v4.mjs`. Giữ những tư thế đã đạt, chỉ sửa chỗ nêu dưới đây. Đây là lần sửa thứ ba cho viền hồng của sói và cỡ đầu rồng: còn lỗi thì Claude giao chủ dự án.

| Con | Lỗi | Cách sửa và kiểm |
|---|---|---|
| Cuồng Lang, `mob4-desert-2` | Chóp bờm và đuôi còn viền hồng, nâu đỏ, chấm tối ở cả sáu hình, rõ nhất `idle`. `hurt` đọc như tru. | Khử viền bằng script lúc tách nền, không vẽ lại cả sheet vì viền. `hurt`: đầu rụt và lệch ra sau, mắt nhắm, thân lùi thấy rõ so với `idle`, bốn chân vẫn gần đất. |
| Sa Hạt, `mob4-desert-0` | `attack`: ngòi chúc xuống ngay mắt nó, đọc như tự chích. `run`, `windup`, `hurt` gần trùng `idle`. Số mẩu chân xa đổi giữa các hình. | `attack`: ngòi vươn qua trước đầu càng. `windup`: hạ thân, đuôi kéo ra sau. `hurt`: thân giật lùi, càng co. `run`: chân đổi nhịp thấy được ở cỡ game. Cả sáu hình đủ bốn mũi chân phía xa hoặc che giống nhau. Góc nhìn ngang hơn, bớt thấy lưng. |
| Cổ Lôi Giao, `boss4-11` | Đầu `hurt` nhỏ hơn `idle` khoảng 14%, `down` có thể to hơn đến 7%. Viền răng cưa quanh bờm và lòng vòng cuộn ở cả sáu hình, mảng hồng tím ở `attack` (rìa bờm trái) và `windup` (lọn bờm trên cùng). | Cỡ đầu: lấy đầu `idle` xoay và ghép sang `hurt`, `down` thay vì nhờ ImageGen ước lượng, rồi vá nét nối. Khử viền bằng script. GIF đi cần thấy sóng thân lệch rõ hơn. |

Đạt khi đủ tiêu chí đợt 1 của #36 (trừ mục duyệt), đầu lệch tối đa 5%, và phóng 3 lần trên nền sáng và tối không thấy viền màu.

## Việc 2: nam V4, chỉ hướng phải

Làm sau việc 1. #54 yêu cầu hướng phải đạt rồi mới vẽ ba hướng còn lại, nên giao Claude kiểm ngay sau hướng phải. Lưu vào `ban-thu/v4-nam-di-2/right/`.

Lỗi chung của bản 1: `walk-4..7` lặp `walk-0..3`, không đổi chân trước sau. Lời nhắc bằng chữ không đủ, nên trước khi vẽ, dựng bằng script một ảnh hình que 4 × 2 cho tám pha (chân gần tô một màu, chân xa một màu) và đính kèm làm mẫu tư thế:

| Khung | Chân gần | Chân xa | Tay gần |
|---|---|---|---|
| 0 | chạm gót phía trước | đẩy mũi phía sau | phía sau |
| 1 | đặt phẳng, gối hơi chùng | rời đất | phía sau, thu về |
| 2 | trụ thẳng dưới hông | co gối đi ngang qua | sát thân |
| 3 | trụ lùi dần | vươn ra trước, thấp | phía trước |
| 4–7 | đổi vai với chân xa ở 0–3 | đổi vai với chân gần ở 0–3 | ngược lại 0–3 |

Đi bộ, gối không nhấc cao như chạy (bản 1 lỗi ở `walk-3`, `walk-7`). Chân trụ lùi đều mỗi khung, trượt tối đa 2 px. Hạt trâm, tua đai và hạt ngọc có mặt đủ ở cả 12 khung. Khung đứng và đi vẽ cùng một lượt, cùng màu tóc, áo và cùng hệ số thu nhỏ.

Ba hướng kia khi đến lượt còn các lỗi: trái mất tua đai ở `walk-2..5`; xuống đổi chân không đều và tay đứng yên ở `walk-4..7`; lên thiếu khung chân đi ngang qua, bàn tay phải khuất ở `walk-0..3`, thừa một đuôi vải trắng dưới đai xanh mà mẫu không có.

## Đã kiểm, chưa kiểm

Claude kiểm trên khung tĩnh, gồm khung tách từ GIF quái. Chưa xem GIF phát động, chưa đo chính xác độ trượt chân, chưa kiểm trong game. Cỡ đầu rồng đo tay, sai số khoảng 3%.

## Không được ghi đè

`quai-v4-1/`, `quai-v4-2/`, `nong-san-1/`, `ban-thu/v4-nam-4/`, `ban-thu/v4-nam-di-1/`, ảnh trong `assets/muse/`, bộ V3, atlas và gói đã phát hành. Không tự duyệt, commit hay phát hành. Không tạo issue game. Đợt 2 của #36 vẫn chờ chủ dự án duyệt đợt 1. Các dòng chờ duyệt ở [bảng trạng thái](../../README.md#việc-và-trạng-thái) giữ nguyên.

Xong thì giao Claude kiểm, kèm prompt đã dùng.
