# Phase 1C · Sửa năm chỗ, bản cầm vũ khí thứ hai · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản thứ nhất](145-codex-kiem-phase-1c.md) theo [yêu cầu gốc](144-claude-phase-1c.md): **chưa đạt, nhưng gần xong**. Sáu cánh tay, nắm tay, tóc và nhịp thở đều đạt. Chỉ sửa năm chỗ dưới đây bằng các lớp có sẵn, **không gọi ImageGen, không vẽ lại tay**. Issue: [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74).

Lưu vào `assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-2/`, cùng cấu trúc với `v4-nam-cam-1/`.

## Cần sửa

Tọa độ trên khung 360.

| Số | Hướng, khung | Hiện tại | Phải thành |
|---:|---|---|---|
| 1 | Phải và trái, 0–7 | Dải lưng chỉ còn sợi chỉ sẫm 1–2 px, mất màu lam và viền cam, mép bậc thang. Ở chỗ nối đai, x 194–198, y 168–171, hở một vệt trắng. [Ảnh so sánh](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/claude-kiem/dai-lung.png), hàng trên là bản đã duyệt | Đúng dải lưng của khung 0 trong `v4-nam-mem-4`: lam, viền cam hai bên, nhọn dần, gốc nằm dưới đai. Lấy một lớp đó rồi uốn theo từng khung, giữ độ lay hiện tại |
| 2 | Xuống, 0–7 | Nét dọc mờ nằm ngoài áo cạnh hông, x 204–206, y 182–202. Bản 1B không có. [Ảnh phóng](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/claude-kiem/net-thua-hong.png), hàng dưới | Ngoài mép áo trong suốt hoàn toàn |
| 3 | Phải và trái, 2–6 | Tua nhấc lên làm lộ mảnh vải phía sau bị cắt phẳng ở đỉnh, x 204–212, y 207–212 | Mảnh vải nối liền lên thân áo sau tua, không có cạnh ngang |
| 4 | Xuống: Cung | Dây cung nằm dưới, còn hướng ngang dây nằm trên, nên quay người là cung lật. Cung che nơ đai | Góc −112, **không lật** (`flip 0`): dây ở trên như hướng ngang |
| 5 | Xuống: Kiếm, Đao, Bút | Góc −130, cán lệch 52 độ so với phương vuông góc cẳng tay, quá mức 40 | Góc −118, giữ `flip 1`, tỉ lệ và điểm nắm |

Mục 4 và 5: [ảnh ghép thử](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/claude-kiem/goc-cam.png), hàng trên là hiện tại, hàng dưới là đề xuất. Lấy Cung −112, bỏ −105. Dựng bằng [goc-cam.py](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-cam-1/claude-kiem/goc-cam.py). Góc −130 và −140 là do số gốc Claude đưa chưa khớp với tiêu chí 40 độ, không phải Codex làm sai.

## Tiêu chí hoàn thành

- [ ] Dải lưng hướng phải có đủ lam và viền cam ở cả 8 khung, không hở ở đai, mép không bậc thang. Đặt cạnh `v4-nam-mem-4` ở khung 0 không thấy khác.
- [ ] Không còn điểm ảnh nào ngoài mép áo ở x 203–208, y 180–205, hướng xuống.
- [ ] Không còn cạnh ngang sau tua ở khung 2–6, hướng phải.
- [ ] Dây cung nằm trên ở cả ba hướng. Kiếm, Đao, Bút, Cung hướng xuống lệch tối đa 40 độ.
- [ ] Phần đã đạt không đổi: sáu cánh tay, tóc tối đa 97 px, nhịp đầu 11 px, chuôi Thương và Trượng lệch 0 px, không che mặt, không quá y 318.
- [ ] Cập nhật `vi-tri.csv`, `all.png`, GIF map, GIF quay người (thường và chậm ¼), và ảnh dải lưng cạnh `v4-nam-mem-4`. Mọi khung `ok` với [script nét màu](../do-net-mau.py).

## Studio game review bản thứ nhất

Theo bảy câu trong [AGENTS.md](../../../AGENTS.md#studio-game-review-đồ-họa).

| Câu | Kết quả |
|---|---|
| 1. Sống động | Đạt. Đầu nhấc 11 px như bản đã duyệt |
| 2. Dáng | Đạt. Ba thế khác nhau rõ, ung dung |
| 3. Chuyển động | Đạt trên từng khung. Vai liền tay ở cả 8 khung, khung 7 về 0 đổi ít nhất trong vòng |
| 4. Trang bị | **Chưa đạt ở hướng xuống:** Cung lật khi quay người (mục 4), góc Kiếm, Đao, Bút (mục 5). Nắm tay khép quanh cán ở mọi món |
| 5. Thú cưỡi | Không áp dụng |
| 6. Đồng bộ | **Chưa đạt:** dải lưng khác bản đã duyệt (mục 1), nét thừa (mục 2), vải cắt phẳng (mục 3) |
| 7. Nổi bật | Đạt. Ở cỡ trong game nhận ra được bảy món, tách khỏi cỏ và đường đá |

Sáu vết của 1B: vết 1, 2, 4, 5, 6 đã hết; vết 3 thành mục 1 ở trên.

## Đã kiểm và chưa kiểm

- Claude đã xem: ảnh ghép bảy món × ba hướng, nắm tay phóng 4 lần, 8 khung của Kiếm, Thương, Quạt ở hướng phải và xuống, mép áo và tóc phóng 6–8 lần cạnh bản 1B, khung 0 và 4 trên nền map.
- Đo lại: đỉnh đầu, bề ngang tóc 90–97 px, phần dưới y 300 của Thương và Trượng không đổi giữa 8 khung. Nét màu: chạy lại trên cả 184 khung (168 khung ghép, 16 khung đứng) nhưng chỉ đọc kết quả 8 khung mẫu, đều `ok`; con số 232 là theo log của Codex.
- Chưa xem GIF lúc chạy liên tục và chưa chạy trong game ([game #319](https://github.com/giathanh/van-hon-van-dao/issues/319) chờ phase này).

## Xong thì giao lại

Giao **Claude** kiểm năm mục trên, rồi chủ dự án duyệt. Chưa mở Phase 2 và chưa thay hay `ship` hình khi chưa có lệnh "merge V4". Việc khác giữ theo [bảng trạng thái](../../README.md) và [bảng chia phase](../phase-v4.md).

**Lưu ý khi chạy script:** `dung/fit.py` tự ghi lại `*-arm.png` và `test.png` ngay khi được import. Chép script sang `v4-nam-cam-2/` rồi mới chạy, đừng chạy từ `v4-nam-cam-1/`.

## Không được ghi đè

`v4-nam-cam-1/`, `v4-nam-the-dung-5/`, `v4-nam-the-dung-5-trang-bi/`, `v4-nam-mem-3/`, `v4-nam-mem-4/`, mọi bản thử cũ, bộ V3, atlas, gói đã phát hành, repo game. Hình V4 [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).
