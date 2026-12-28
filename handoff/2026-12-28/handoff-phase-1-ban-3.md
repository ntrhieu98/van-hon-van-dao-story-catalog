# Phase 1B · Nam đứng yên phải thấy rõ đang thở · bản 3 · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Bị chặn.** Chờ chủ dự án duyệt thế đứng ở [Phase 1A](handoff-phase-1a.md). Thế được duyệt thay `v4-nam-4/` làm khung nghỉ và ảnh gốc.

Chủ dự án xem bản 2 và **chưa duyệt**: "Phải có nhịp thở của nhân vật, chứ trong nhân vật cứng đơ như tượng quá".

Nguyên nhân là yêu cầu cũ của Claude, không phải Codex làm sai: đầu, hông, chân bắt đứng yên tuyệt đối và vai chỉ nhấc 2 px. Bỏ các giới hạn đó, dùng số dưới đây. Chỉ làm phase này, theo [luật chia phase](phase-v4.md), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) bước 1.

## Mẫu nhịp phải theo

[Trang so ba mức](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/mau-nhip/chon-nhip.html), dựng bằng [script](../../assets/imagegen/sheets/characters/ban-thu/v4-nam-mem-3/mau-nhip/mau.py). Lấy cột **"Rõ"** làm mức **tối thiểu**. Mẫu chỉ kéo giãn cả hàng điểm ảnh, dùng để thấy độ mạnh, không chép làm hình.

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
2. Vẽ bằng ImageGen **ba dáng chính** mỗi hướng: nghỉ, đỉnh hít vào, giữa lúc thở ra. Ngực, vai, nếp áo, tay áo và tóc phải vẽ khác nhau thật, không chỉ dịch ảnh. Ảnh gốc `v4-nam-4/`, prompt **Người** cộng câu đứng yên mới trong **Chuyển động mềm** của [prompt chuẩn](../../docs/prompt-imagegen.md).
3. Các khung giữa dựng bằng script, chia lớp: đầu, thân, tay trái, tay phải, tóc, dải lưng, tua. Mỗi lớp có độ trễ riêng. Xử lý ở 1080 px rồi thu một lần, như bản 2.
4. Mặt giữ đúng người: dịch cả khối đầu, không vẽ lại mặt.

Tay trái chắp sau lưng thì chỉ khuỷu nhích theo vai; dòng "Cánh tay, bàn tay" áp cho tay phải. Dựng trên khung vuông 1080 px để tay áo và tóc lay không bị cắt.

Làm hướng phải trước, tự kiểm đạt rồi mới làm hướng xuống. Lưu `ban-thu/v4-nam-mem-3/dung/`, cùng cấu trúc bản 2.

## Tiêu chí hoàn thành

- [ ] **Nhìn GIF ở cỡ 90 px, không phóng to, thấy ngay người đang thở.** Không thấy thì chưa giao.
- [ ] Đỉnh đầu ở khung cao nhất nhấc 10–13 px so với khung thấp nhất, cả hai hướng.
- [ ] Đặt cạnh cột "Rõ" của mẫu, bản vẽ không yếu hơn; tay, tóc và áo lay lệch nhịp nhau, không nhấc cùng một khối.
- [ ] Bàn chân lệch 0 px. Khung 7 về 0 không giật.
- [ ] Đầu lệch cỡ tối đa 3%, áo và giày lệch độ sáng tối đa 3%, mọi khung `ok` với [script đo màu](do-net-mau.py).
- [ ] Viền mây và nét mặt không mờ hơn khung 0. [Script đo nét](do-do-net.py) dùng ô cố định nên phải dời ô theo thân.
- [ ] Có hình que, prompt, GIF tốc độ thật và chậm ¼, ảnh so với bản 2.

## Xong thì giao lại

Giao **Claude** kiểm. Không mở Phase 2. Bản này là lần sửa thứ hai; lần ba vẫn chưa đạt thì giao chủ dự án.

Chưa kiểm: mẫu nhịp chưa chạy trong game.

## Không được ghi đè

`v4-nam-mem-1/`, `v4-nam-mem-2/`, `v4-nam-4/`, `v4-nam-mem-3/mau-nhip/`, mọi bản thử cũ, bộ V3, atlas, gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Hình V4 [chưa vào `main`](phase-v4.md#v4-tách-riêng-cho-tới-khi-đạt-chuẩn).
