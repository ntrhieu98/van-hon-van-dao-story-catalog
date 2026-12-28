# Phase 1A bản 4 · Sửa bốn chỗ nhỏ · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 3](133-codex-kiem-phase-1a-ban-3.md) của [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62). Dáng cả bốn hình đạt, khe tay hướng phải đã xong. Chỉ còn sửa cục bộ, **không vẽ lại dáng nào**.

## Kết quả kiểm bản 3

| Hình | Kết quả | Lý do |
|---|---|---|
| `dung/down` | **Đạt, giữ nguyên** | Trùng từng byte với bản 2 |
| `thien/down` | **Đạt, giữ nguyên** | Lông mày đã dịu, ngoài vùng lông mày không đổi |
| `dung/right` | Dáng đạt, xóa một đốm | Khe hẹp nhất 11 px, mép tay áo và tà áo mịn, đủ ngón, hai giày cùng hướng, đế phẳng. Còn đốm xám trên cánh sen |
| `ha-nguoi/down` | Dáng đạt, sửa ba chỗ | Đọc ra đang hạ xuống, tay không chạm gối. Còn lỗi ngón tay, dải lưng, lông mày |

[Ảnh phóng ba lỗi](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-3/loi-kiem.png).

## Việc cần làm

Chép cả bộ bản 3 sang `ban-thu/v4-nam-the-dung-4/` rồi sửa trong đó, cùng cấu trúc. Tọa độ dưới tính trên hình cao 800 px.

| # | Hình | Lỗi | Sửa bằng |
|---:|---|---|---|
| 1 | `dung/right` | Đốm xám rời cạnh cánh sen, khoảng x 187–196, y 33–42 | Script: cho trong suốt đốm này, không đụng viền cánh sen |
| 2 | `ha-nguoi/down` | Tay trái (bên phải ảnh) chỉ thấy ngón cái và hai ngón, vùng x 385–465, y 430–520 | ImageGen, prompt A |
| 3 | `ha-nguoi/down` | Có dải lưng thứ ba màu đen bay sau tua vàng, khoảng x 350–440, y 535–585. Hình đứng và hình thiền chỉ có hai dải | ImageGen, prompt B |
| 4 | `ha-nguoi/down` | Lông mày còn chéo xuống giữa như đang giận | Script, cách đã dùng cho `thien/down` ở bản 3 |

Lỗi 2 và 3 làm hai lượt riêng, mỗi lượt một lỗi, tối đa hai lần thử mỗi lỗi. Sửa xong **chỉ ghép vùng đã sửa** vào hình bản 3, mép ghép không lộ. Ảnh 1 là `ha-nguoi/down` đặt trên nền `#FF00FF`, ảnh 2 là [dung/down](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-3/dung/down.png).

### A. Bàn tay

```text
Image 1 = the single frame to fix. Image 2 = an approved frame of the same man (locked model for hand size, line weight, colors).
Edit image 1. Change ONLY the open hand on the viewer's right: it currently shows a thumb and only two fingers; make it a relaxed open hand with one thumb and FOUR clearly separate fingers, gently curved, slightly fanned, back of the hand toward the viewer. Same wrist position, same hand size, same direction, touching nothing.
Keep everything else identical: pose, silhouette, sleeve, head size, proportions, colors, line weight, canvas size, position of the feet baseline.
Uniform solid #FF00FF background. No new effects, particles, shadows, text or loose fragments.
```

### B. Dải lưng

```text
Image 1 = the single frame to fix. Image 2 = an approved frame of the same man (locked model for the belt).
Edit image 1. Change ONLY this: a third dark ribbon tail flies out to the viewer's right from behind the gold tassel; remove it completely. Where it crossed the robe, continue the cream robe folds and the robe outline. Where it was outside the body, show plain background. Exactly TWO belt ribbons remain, both hanging in the center, plus one jade bead and one gold tassel, unchanged.
Keep everything else identical: pose, silhouette, head size, proportions, colors, line weight, canvas size, position of the feet baseline.
Uniform solid #FF00FF background. No new effects, particles, shadows, text or loose fragments.
```

## Tiêu chí hoàn thành

- [ ] `ha-nguoi/down`: tay trái đếm được một ngón cái và bốn ngón, cỡ bàn tay khớp tay phải.
- [ ] `ha-nguoi/down`: đúng hai dải lưng, một ngọc, một tua. Nếp áo và viền áo chỗ vừa xóa liền mạch.
- [ ] `ha-nguoi/down`: lông mày gần nằm ngang, thả lỏng như `thien/down`.
- [ ] `dung/right`: hết đốm xám ở mọi mức alpha, cánh sen còn đủ viền.
- [ ] So từng điểm ảnh với bản 3: chỉ bốn vùng trên thay đổi. `dung/down` và `thien/down` trùng từng byte.
- [ ] Qua [script nét màu](../do-net-mau.py) 4/4. Độ sáng áo và cỡ đầu lệch tối đa 3%, tóc đỏ trừ lục từ −3 đến +2.
- [ ] Dựng lại bản 360, `so-sanh.png` và `afk.gif`. Thêm ảnh phóng 5 lần bàn tay trái và chỗ xóa dải lưng.

## Xong thì giao lại

Giao **Claude** kiểm, kèm prompt đã dùng. Đạt thì Claude xin chủ dự án duyệt cả bộ, rồi mới mở [Phase 1B](139-claude-phase-1b-ban-3.md). Đây là lần đầu giao sửa lỗi ngón tay và dải lưng này. Các việc khác giữ nguyên theo [bảng trạng thái](../../README.md) và [luật chia phase](../phase-v4.md).

**Ghi lại cho phase sau:** tâm lòng bàn tay phải của `dung/right` khoảng (95, 470), trên bản 360 là (147, 202), dùng khi ghép vũ khí.

**Chưa kiểm:** chưa ghép vũ khí, chưa chạy trong game. Ở cỡ 90 px, `dung/down` khác nam gốc ít; để chủ dự án quyết khi duyệt. Code chuyển thế để Phase 4.

## Không được ghi đè

`v4-nam-the-dung-1/` đến `v4-nam-the-dung-3/`, `v4-nam-4/`, `v4-nam-mem-1/` đến `v4-nam-mem-3/`, mọi bản thử cũ, bộ V3, atlas, gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Hình V4 [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).
