# Phase 1B · Nam đứng yên phải thấy rõ đang thở · bản 3 · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án đã duyệt thế đứng [Phase 1A](../lich-su/138-claude-xin-duyet-phase-1a.md): "Duyệt, kiểm chứng thêm lúc mang trang bị". Khung nghỉ và ảnh gốc từ giờ là `ban-thu/v4-nam-the-dung-5/dung/` ([xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-5/dung/down.png), [phải](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-5/dung/right.png)), thay `v4-nam-4/`. **Giữ đúng thế này**, chỉ thêm nhịp thở.

Chủ dự án xem bản 2 và **chưa duyệt**: "Phải có nhịp thở của nhân vật, chứ trong nhân vật cứng đơ như tượng quá".

Nguyên nhân là yêu cầu cũ của Claude, không phải Codex làm sai: đầu, hông, chân bắt đứng yên tuyệt đối và vai chỉ nhấc 2 px. Bỏ các giới hạn đó, dùng số dưới đây. Chỉ làm phase này, theo [luật chia phase](../phase-v4.md), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) bước 1.

## Mẫu nhịp phải theo

[Trang so ba mức](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/mau-nhip/chon-nhip.html), dựng bằng [script](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/mau-nhip/mau.py). Lấy cột **"Rõ"** làm mức **tối thiểu**. Mẫu chỉ kéo giãn cả hàng điểm ảnh, dùng để thấy độ mạnh, không chép làm hình.

## Chuyển động cần có

Số px tính trên khung 360, người cao 265 px. Tám khung, mỗi khung 280 ms, một nhịp khoảng 2,2 giây: hít vào khung 0–3, thở ra khung 4–7.

| Phần | Khi hít vào | Trễ sau ngực |
|---|---|---|
| Ngực | Nở ngang 5–6%, nếp áo và cổ áo mở theo | 0 |
| Vai | Nhấc 11 px, hơi mở ra ngoài | 0 |
| Đầu | Nhấc 11 px cùng vai, ngẩng nhẹ ở đỉnh. Không đứng yên | 0 |
| Hông, đai | Nhấc 4 px, gối duỗi nhẹ | 0 |
| Cánh tay, bàn tay | Đưa ra ngoài 5–6 px rồi buông về | 1 khung |
| Tay áo, vạt áo | Lay 8–10 px ở mép | 1 khung |
| Đuôi tóc, dải lưng, tua | Lay 10–14 px ở ngọn, gốc gần như đứng | 2 khung |
| Mắt, chỉ hướng xuống | Chớp một lần: khép ở một khung lúc thở ra | |
| Bàn chân | Không trượt, không rời đất | |

Thở ra hạ sâu hơn mức nghỉ 1–2 px rồi mới về, để có cảm giác thả lỏng.

## Cách vẽ

1. Dựng hình que tám ô theo bảng trên bằng script.
2. Vẽ bằng ImageGen **ba dáng chính** mỗi hướng: nghỉ, đỉnh hít vào, giữa lúc thở ra. Ngực, vai, nếp áo, tay áo và tóc phải vẽ khác nhau thật, không chỉ dịch ảnh. Ảnh gốc `v4-nam-the-dung-5/dung/`, prompt **Người** cộng câu đứng yên mới trong **Chuyển động mềm** của [prompt chuẩn](../../../docs/prompt-imagegen.md).
3. Các khung giữa dựng bằng script, chia lớp: đầu, thân, tay trái, tay phải, tóc, dải lưng, tua. Mỗi lớp có độ trễ riêng. Xử lý ở 1080 px rồi thu một lần, như bản 2.
4. Mặt giữ đúng người: dịch cả khối đầu, không vẽ lại mặt.

Tay trái chắp sau lưng thì chỉ khuỷu nhích theo vai; dòng "Cánh tay, bàn tay" áp cho tay phải. Dựng trên khung vuông 1080 px để tay áo và tóc lay không bị cắt.

Làm hướng phải trước, tự kiểm đạt rồi mới làm hướng xuống. Lưu `ban-thu/v4-nam-mem-3/dung/`, cùng cấu trúc bản 2.

## Trang bị khi đang thở

Claude đã ghép thử bảy vũ khí, vũ khí đeo lưng, ngọc quan, cánh, pháp trận và linh châu của game lên bốn dáng đã duyệt: [vũ khí cầm tay](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-5-trang-bi/vu-khi.png), [thời trang](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-the-dung-5-trang-bi/thoi-trang.png). Góc và tay ở hai ảnh này chỉ là tạm: thế cầm thật làm ở [Phase 1C](168-claude-xin-duyet-tay-cung.md), **không làm ở đây**. Phase này chỉ thử vũ khí có đi theo tay không. Lưu riêng lớp tay phải và lớp thân không có tay phải để Phase 1C dùng lại. Khi thở, tay nhích 5–6 px và đầu nhấc 11 px, nên vũ khí và ngọc quan phải đi theo từng khung:

1. **Bàn tay phải giữ nguyên hình** ở cả tám khung: chỉ dịch cả bàn tay, không đổi ngón, không xoay quá 3 độ. Khe giữa ngón cái và ngón trỏ là chỗ vũ khí nằm.
2. Khi dựng khung, script ghi luôn `dung/vi-tri.csv`, một dòng mỗi khung 360, cột `file,x,y,side,lean,head`: đường dẫn khung tính từ `dung/`, tâm lòng bàn tay phải, `side,lean` là `-1,0` cho hướng xuống và `1,-19` cho hướng phải, `head` là số px đầu thấp hơn khung nghỉ (đầu cao hơn thì số âm). Khung nghỉ: xuống (145, 206), phải (147, 203).
3. Chạy `python3 handoff/2026-12-28/thu-trang-bi.py THƯ_MỤC_DUNG REPO_GAME THƯ_MỤC_DUNG-trang-bi`, rồi ghép GIF hai hướng cầm Kiếm và Thương ở cỡ trong game. Lưu trong `ban-thu/v4-nam-mem-3/dung-trang-bi/`.

Chỉ đọc hình của repo game, không sửa gì ở đó. Vũ khí hiện còn là hình cũ; vẽ lại ở Phase 10, không làm ở đây.

## Tiêu chí hoàn thành

- [ ] **Nhìn GIF ở cỡ 90 px, không phóng to, thấy ngay người đang thở.** Không thấy thì chưa giao.
- [ ] Đỉnh đầu ở khung cao nhất nhấc 10–13 px so với khung thấp nhất, cả hai hướng.
- [ ] Đặt cạnh cột "Rõ" của mẫu, bản vẽ không yếu hơn; tay, tóc và áo lay lệch nhịp nhau, không nhấc cùng một khối.
- [ ] Bàn chân lệch 0 px. Khung 7 về 0 không giật.
- [ ] Đầu lệch cỡ tối đa 3%, áo và giày lệch độ sáng tối đa 3%, mọi khung `ok` với [script đo màu](../do-net-mau.py).
- [ ] Viền mây và nét mặt không mờ hơn khung 0. [Script đo nét](../do-do-net.py) dùng ô cố định nên phải dời ô theo thân.
- [ ] **Mang trang bị:** đủ `vi-tri.csv` cho 16 khung. Trong GIF cầm Kiếm và Thương, vũ khí nằm yên trong tay, lệch tối đa 1 px so với bàn tay, không che mặt, ngọc quan không trượt khỏi búi tóc.
- [ ] Có hình que, prompt, GIF tốc độ thật và chậm ¼, ảnh so với bản 2.

## Xong thì giao lại

Giao **Claude** kiểm. Không mở Phase 2. Bản này là lần sửa thứ hai; lần ba vẫn chưa đạt thì giao chủ dự án.

Chưa kiểm: mẫu nhịp và trang bị chưa chạy trong game. Bản xem thử `?art=v4` chưa vẽ trang bị lên nam V4.

## Không được ghi đè

`v4-nam-the-dung-1/` đến `v4-nam-the-dung-5/`, `v4-nam-the-dung-5-trang-bi/`, `v4-nam-mem-1/`, `v4-nam-mem-2/`, `v4-nam-4/`, `v4-nam-mem-3/mau-nhip/`, mọi bản thử cũ, bộ V3, atlas, gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Hình V4 [chưa vào `main`](../phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).
