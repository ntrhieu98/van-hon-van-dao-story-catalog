# Phase 1 · Sửa hai lỗi nhịp thở nam V4 · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản thử `v4-nam-mem-1`](../lich-su/124-codex-kiem-phase-1.md) theo [tiêu chí gốc](../lich-su/123-claude-phase-1.md), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62). Nhịp thở **đạt**. Còn hai lỗi do script ghép, lần sửa thứ nhất. Chỉ sửa hai lỗi này, **không cần vẽ lại bằng ImageGen**.

## Việc cần làm

| # | Hướng, khung | Lỗi | Ảnh |
|---:|---|---|---|
| 1 | Phải và xuống, khung 2–7 | Ở cỡ 360, viền mây trên tay áo mờ hẳn so với khung 0–1 (độ nét giảm 18–36%). Chạy lặp thì viền lúc rõ lúc mờ. | [Viền mây](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-1/kiem/vien-may.png): hàng 1 và 3 là bản hiện tại, hàng 2 và 4 là cách sửa bên dưới. Cột: khung 0, 2, 4, 5. |
| 2 | Xuống, khung 3–6 | Tua kéo theo mép phải của dải lưng xanh: mép phình ra, viền cam nhòe. | [Tua và dải lưng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-1/kiem/tua-dai-lung.png): hàng 1 là bản hiện tại. Cột: khung 0, 3, 4, 5, 6. |

**Cách sửa lỗi 1, Claude đã thử và có hiệu quả:** trong `build.py`, ảnh mẫu bị thu về cao 267 px rồi mới dịch, nên phép nội suy làm mờ nét. Thay bằng:

1. Đưa `v4-nam-4/<hướng>.png` lên khung 1080 × 1080, người cao 801 px (ảnh gốc cao 777 px).
2. Dịch ở cỡ đó, giữ nguyên công thức và biên độ, nhân độ dịch với 3.
3. Thu nhỏ **một lần** về 360, và một lần từ 1080 về 120. Khung 0 cũng đi qua đúng các bước này.
4. Bỏ phần pha 55% vải tay áo từ sheet ImageGen: chuyển động không cần tới nó, và bản Claude thử không có phần này.

**Lỗi 2:** vùng tua đang bắt đầu mờ dần từ x = 185, trùng lên dải lưng. Cho mép trái của vùng chạy xiên theo mép dải lưng, hoặc tách tua thành một lớp riêng. Chỉ dời mép thẳng đứng sang x = 189 thì dải lưng hết méo nhưng để lại một đốm sẫm ngay dưới tua (hàng 3 của ảnh trên).

Lưu vào thư mục mới `assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-2/dung/`, cùng cấu trúc với bản 1, kèm `build.py`, ảnh so sánh ba nền và GIF hai tốc độ. Chép prompt và sheet gốc sang vì không vẽ lại.

## Tiêu chí hoàn thành

- [ ] Cả hai lệnh đều `ok` ở tám khung, theo [script đo nét](../do-do-net.py):
  - `python3 handoff/2026-12-28/do-do-net.py 152,172,190,200 .../right/360/idle-?.png`
  - `python3 handoff/2026-12-28/do-do-net.py 138,172,165,200 .../down/360/idle-?.png`
- [ ] Hướng xuống: dải lưng xanh giống khung 0 ở cả tám khung, không có đốm hay vệt quanh tua.
- [ ] Giữ các mục đã đạt bên dưới, và mọi khung `ok` với [script đo màu](../do-net-mau.py).

## Đã kiểm

- **Đạt:** vai nhấc rồi hạ êm, đỉnh ở khung 3–4, nhìn ra ở cỡ 90 px. Tóc, tay áo và tua trễ sau vai. Đầu và chân lệch 0 px. Áo sáng thêm tối đa 1,0%, giày không đổi. Khung 7 về 0 không giật. Bốn GIF đủ tám khung, đúng thời lượng.
- Ở cỡ 120, viền mây chỉ mất tối đa 8% độ nét, nên lỗi 1 gần như không thấy ở cỡ này. Vẫn sửa vì Phase 7 dùng lại nhịp thở này.
- **Chưa kiểm:** chưa chạy trong game; Claude xem từng khung GIF, không xem phát liên tục.

## Xong thì giao lại

Viết bàn giao cho **Claude** kiểm. Không mở Phase 2. Giữ các việc chờ duyệt và phase bị chặn trong [bảng việc](../../README.md).

## Không được ghi đè

`v4-nam-mem-1/`, `v4-nam-4/`, mọi bản thử cũ, bộ V3, atlas, gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Hình V4 [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).
