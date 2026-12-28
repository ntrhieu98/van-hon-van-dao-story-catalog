# Vẽ lại ba quái V4 và nam V4 hướng phải lần bốn · 27/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude kiểm [bản Codex giao](82-codex-giao-kiem-quai-4-nam-3.md): cả hai việc chưa đạt, và studio game kiểm thêm ra lỗi mới. Ảnh mẫu và tiêu chí giữ như [bản 79](79-claude-sua-quai-nam-v4.md) và [bản 81](81-claude-sua-quai-4-nam-3.md), prompt đã dùng ở [đây](../prompt-quai-4-nam-3.md).

## Chủ dự án dặn thêm

Chủ dự án trả lời trong chat: "chưa đạt thì vẽ lại, giao cho studio game kiểm tra chất lượng bổ sung". Từ đó:

- Hình chưa đạt thì vẽ lại, kể cả lỗi đã sửa ba lần, không hỏi có chấp nhận không. Cuồng Lang `hurt`, viền hồng và cỡ đầu rồng vì vậy không còn chờ duyệt.
- Sau `kiem-hinh`, Claude cho thêm hai vai của studio game (`art-director` cho quái, `technical-artist` cho chuyển động), chỉ đọc. Vai lấy từ `.claude/agents/` của repo game.

## [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) · Ba quái

Lưu vào `assets/imagegen/hieu-ung/quai-v4-5/<mã>/`, đủ tệp, rồi đổi đường dẫn trong `tools/build-v4.mjs`. Lấy nét của Sa Hạt làm chuẩn cho cả ba: viền tối đậm, liền, khối cel rõ. Mọi PNG alpha sạch, phóng 3× trên nền `#152434` và `#fff0da` không thấy viền màu, lem trắng hay đốm tím.

| Con | Vẽ lại | Lỗi và yêu cầu |
|---|---|---|
| Sa Hạt, `mob4-desert-0` | `hurt`, `windup`, `down`, `attack`; chép nguyên `idle`, `run` | `hurt`: càng trên duỗi thẳng ra trước, gốc càng như mọc từ miệng, kẹp khép thành khối nhọn. Cần hai càng co sát thân, gốc ở hai bên đầu, giữ kẹp há răng cưa, thân giật lùi. `windup`: đọc như nằm nghỉ; đuôi dựng cao rút về sau, càng mở. `down`: gần giống `windup`; sụp hoặc lật hẳn, chân co, mắt tắt. `attack`: ngòi mới tới ngang mũi càng; vươn xa và chúc mạnh xuống phía trước, không chích vào chính nó. |
| Cuồng Lang, `mob4-desert-2` | Cả sáu tư thế | Nét nâu mảnh, tô mềm, lệch phong cách và chìm vào nền cát; thân phải tách rõ khỏi nền cát. `windup`: dồn về chân sau, vai hạ, nhe răng, mắt nhìn mục tiêu. `hurt`: đầu hất ra sau, mắt nheo, mõm há, một chân trước nhấc lên. `down`: đổ nghiêng, chân duỗi lỏng, đầu vẹo, hàm hé (không cuộn ngủ). `run`, `attack` giữ dáng hiện tại làm mẫu. Cùng cỡ đầu, thân, bờm, đuôi ở cả sáu. |
| Cổ Lôi Giao, `boss4-11` | Cả sáu tư thế | Năm tư thế trừ `run` còn răng cưa, lem trắng và tím ở bờm, sừng, đuôi, lòng vòng cuộn. `hurt` gần trùng `idle`: đầu giật lùi, mắt nhắm, miệng há. `down`: bờm rũ xuống đất, đầu gục lộ rõ, thân duỗi lỏng. `windup`: cổ rút cao về sau, miệng hé. Một cỡ đầu (lệch tối đa 5%), bờm và sừng cho cả sáu; bớt lọn bờm vụn. |

## [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) · Nam hướng phải

Lưu vào `assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/right/`, dựng từ [bản 3](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-3/right/so-sanh.png). Đầu, độ cao, đổi chân và tay đã đạt, giữ nguyên.

| Lỗi | Cách sửa và kiểm |
|---|---|
| `walk-5`: ngọc đai và tua tụt thấp 8–9 px, phía trên còn đoạn dây có nút, như đeo đôi. | Một viên ngọc, một tua, cùng độ cao với hai khung bên cạnh (lệch tối đa 2 px). |
| Tua đai nhảy ngang: x ≈ 61 ở `walk-3`, 65 ở `walk-4`, khung khác 68–70. | Lệch tối đa 2 px giữa hai khung liền nhau. |
| `walk-3`, `4`, `5`, `7`: ống quần chân xa là mảng xám phẳng, mép trên thẳng do `cut.py` tô. | Tối theo nếp và tông vải, chỉ trong đường viền ống quần và giày. Phóng 5× không thấy mép cắt thẳng. |
| Bàn chân trụ lùi không đều, 5–10 px mỗi khung, giật rõ nhất ở mối nối 7→0. | Lùi 6 px mỗi khung, sai tối đa 2 px, kể cả 7→0. Sửa bước chân trong hình, không dời cả người. |
| Nhịp nhún hai nửa chu kỳ lệch nhau (đỉnh đầu 16,17,16,15 rồi 16,16,15,15). | `walk-4..7` cùng nhịp với `walk-0..3`. |
| Còn 30–57 px mờ (alpha ≤ 16) cách thân hơn 2 px. | Cắt ngưỡng alpha khi xuất. |

Ghi chú cho lúc đưa vào game, không phải việc vẽ: tâm chân `idle` ở x ≈ 62,5 chứ không phải 60, nên lật hình quanh giữa khung sẽ lệch khoảng 5 px; vào đi từ `walk-2` đỡ bật hơn `walk-0`.

Ba hướng kia chỉ giao khi hướng phải đạt, giữ lỗi đã ghi ở bản 79.

## Đã kiểm, chưa kiểm

Hai agent `kiem-hinh` và hai vai studio game xem khung tĩnh. Chưa xem GIF phát động, chưa kiểm trong game.

## Không được ghi đè

`quai-v4-1/` đến `quai-v4-4/`, `nong-san-1/`, `ban-thu/v4-nam-4/`, `v4-nam-di-1/` đến `v4-nam-di-3/`, ảnh trong `assets/muse/`, bộ V3, atlas và gói đã phát hành. Không tự duyệt, commit hay phát hành. Không tạo issue game. Đợt 2 của #36 chờ chủ dự án duyệt đợt 1. Các dòng chờ duyệt ở [bảng trạng thái](../../README.md#việc-và-trạng-thái) giữ nguyên.

Xong thì giao Claude kiểm, kèm prompt đã dùng.
