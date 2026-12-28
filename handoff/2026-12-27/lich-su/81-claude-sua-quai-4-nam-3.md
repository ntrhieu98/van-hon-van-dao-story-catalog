# Sửa Sa Hạt, Cổ Lôi Giao, Cuồng Lang và dáng đi nam V4 hướng phải · 27/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude kiểm [bản Codex giao](80-codex-giao-kiem-quai-3-nam-2.md): cả ba con [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) và nam V4 hướng phải [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) chưa đạt. Ảnh mẫu và tiêu chí giữ như [bản giao trước](79-claude-sua-quai-nam-v4.md) và [prompt đã dùng](../prompt-quai-3-nam-2.md).

## Việc 1: ba con quái

Lưu vào `assets/imagegen/hieu-ung/quai-v4-4/<mã>/`, đủ tệp như bản 3, chép nguyên các tư thế không nêu dưới đây, rồi đổi đường dẫn trong `tools/build-v4.mjs`.

| Con | Lỗi | Cách sửa và kiểm |
|---|---|---|
| Sa Hạt, `mob4-desert-0` | `hurt` mất càng phía xa, chỉ còn một càng. Thấy rõ ở cỡ game. | Vẽ lại riêng `hurt`: đủ hai càng như năm tư thế kia, thân giật lùi, càng co. |
| Cổ Lôi Giao, `boss4-11` | Viền răng cưa, lem trắng và đốm tím ở bờm và lòng vòng cuộn (`windup`, `attack`, `hurt`, `down`, nhẹ hơn ở `idle`). Đáy `windup` bị cắt phẳng ngang. Chấm rời 1–39 px. `move.gif` hai khung gần cùng một dáng. | Khử viền và chấm rời bằng script, mọi khung nét sạch như `run`. Sửa đáy `windup`. Khung đi thứ hai uốn thân lệch rõ. Không đổi cỡ đầu. |
| Cuồng Lang, `mob4-desert-2` | `hurt` đầu vẫn ngang và vươn trước, đọc như đang bước mà nhắm mắt. Nét viền đậm và màu ấm hơn năm hình kia. | Chỉ vẽ lại `hurt`: đầu gập xuống và giật ra sau, vai nhô, thân lùi. Cùng độ dày nét và màu với `idle`. |

Không sửa viền của Cuồng Lang và cỡ đầu rồng: đã sửa ba lần, đang chờ chủ dự án.

## Việc 2: nam V4, chỉ hướng phải

Lưu vào `assets/imagegen/sheets/characters/ban-thu/v4-nam-di-3/right/`.

| Lỗi của bản 2 | Cách sửa và kiểm |
|---|---|
| Đầu giật ngang: mép mặt ở x = 66, 69, 67, 75, 73, 73, 69, 75 qua `walk-0..7` (nhảy tới 9 px khi nối 7→0). Nguyên nhân: `cut.py` đặt từng khung theo một tọa độ gót nhập tay (`heel`, `target`) nên cả người bị đẩy theo bàn chân. | Đặt khung theo đầu hoặc hông, đầu lệch ngang tối đa 2 px. Sau đó mới đo chân trụ: còn trượt quá 2 px thì bước chân trong hình sai, vẽ lại khung đó, không bù bằng cách dời người. |
| Đi cao hơn đứng 3–4 px (đỉnh đầu y = 15–16 khi đứng, 12–14 khi đi). | Đứng và đi cùng chiều cao, nhấp nhô khi đi tối đa 2 px. |
| Tay gần chỉ vung ra trước ở `walk-3..5`, không khung nào vung ra sau rõ. | Theo hình que: `walk-0`, `walk-1` tay gần ở sau lưng thấy được, đối xứng với phía trước. |
| Hai chân cùng màu, không phân biệt được chân gần và chân xa nên chưa xác nhận được đổi chân ở `walk-4..7`. | Tô ống chân và giày phía xa tối hơn một bậc ở mọi khung đi. |

Ba hướng còn lại chỉ giao khi hướng phải đạt, giữ các lỗi đã ghi ở [bản 79](79-claude-sua-quai-nam-v4.md).

## Đã kiểm, chưa kiểm

Đã xem khung tĩnh và khung tách từ GIF, đo mép mặt và đỉnh đầu của nam. Chưa xem GIF phát động, chưa đo trượt chân, chưa kiểm trong game.

## Không được ghi đè

`quai-v4-1/` đến `quai-v4-3/`, `nong-san-1/`, `ban-thu/v4-nam-4/`, `v4-nam-di-1/`, `v4-nam-di-2/`, ảnh trong `assets/muse/`, bộ V3, atlas và gói đã phát hành. Không tự duyệt, commit hay phát hành. Không tạo issue game. Đợt 2 của #36 chờ chủ dự án duyệt đợt 1. Các dòng chờ duyệt ở [bảng trạng thái](../../README.md#việc-và-trạng-thái) giữ nguyên.

Xong thì giao Claude kiểm, kèm prompt đã dùng.
