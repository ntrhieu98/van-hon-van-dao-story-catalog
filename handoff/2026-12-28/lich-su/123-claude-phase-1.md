# Phase 1 · Nam đứng yên cho ra nhịp thở · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chỉ làm phase này, theo [luật chia phase](../phase-v4.md). Không mở ba luồng, không chia subagent, không làm tiếp việc trong các bàn giao cũ.

## Việc cần làm

Vẽ lại dáng đứng yên của nam V4, [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) bước 1:

1. Hướng phải, 8 khung. Tự kiểm đạt hết tiêu chí rồi mới sang việc 2.
2. Hướng xuống, 8 khung.

**Lỗi của bộ cũ** (`v4-nam-di-4/`): chỉ tóc và tà áo đổi nét, vai và ngực gần như không nhấc, nên nhìn thành nhấp nháy. Hướng xuống lắc ngang tới 3 px.

| Khung | Ngực và vai | Tóc, tay áo, tua |
|---|---|---|
| 0 | Mức nghỉ, đúng ảnh mẫu | Buông |
| 1–2 | Nhấc dần 1 px | Chưa đổi, rồi bắt đầu lay |
| 3–4 | Cao nhất, 2 px | Lay theo, trễ một khung |
| 5–6 | Hạ dần | Còn trôi thêm một khung |
| 7 | Gần mức nghỉ, nối liền về 0 | Về gần chỗ cũ |

Số px tính trên khung 120. Mỗi khung 300 ms, một lượt 2.400 ms.

## Cách vẽ

- Ảnh mẫu đã duyệt: `assets/imagegen/sheets/characters/ban-thu/v4-nam-4/right.png` và `down.png`.
- Prompt: khối chung + **Người** + câu đứng yên trong **Chuyển động mềm** của [prompt chuẩn](../../../docs/prompt-imagegen.md). Đính kèm hình que 8 ô dựng bằng script, có mốc ngực, vai và chân.
- Để khỏi nhấp nháy: mặt, chân và phần không chuyển động chép từ khung 0 bằng script. Chỉ lấy ngực, vai, tay áo, tóc và tua từ hình ImageGen.
- Xuất 360 × 360, người cao khoảng 267 px, thêm bản 120 × 120. Lưu `assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-1/dung/<right|down>/`.
- Tối đa hai lượt vẽ mỗi hướng. Còn lỗi thì ghi vị trí lỗi và giao Claude.

## Tiêu chí hoàn thành

- [ ] 16 khung ở hai cỡ, kèm hình que, prompt và GIF tốc độ thường, ¼.
- [ ] Nhìn GIF ở cỡ 90 px thấy người thở; không thấy nét nhấp nháy hay giật ở chỗ nối vòng.
- [ ] Chân lệch 0 px, đầu lắc ngang tối đa 1 px, cỡ đầu lệch tối đa 3% (đo ở khung 120).
- [ ] Áo và giày lệch độ sáng tối đa 3% so với khung 0.
- [ ] Mọi khung `ok` khi chạy [script đo](../do-net-mau.py).
- [ ] Một ảnh so bộ cũ và bộ mới cạnh nhau, trên nền sáng, tối và nền bản đồ.

## Xong thì giao lại

Viết bàn giao cho **Claude** kiểm, dẫn link ảnh so sánh và hai GIF, ghi prompt đã dùng. Không tự mở Phase 2.

Chưa kiểm: chưa có khung nào của bộ mới, và nhịp thở chưa xem trong game.

## Không được ghi đè

Mọi bản thử cũ, `v4-nam-4/`, bộ V3, atlas, gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Kể cả khi được duyệt, hình V4 [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).
