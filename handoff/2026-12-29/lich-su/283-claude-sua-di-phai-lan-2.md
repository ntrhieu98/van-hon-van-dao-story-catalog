# Sửa Áo vải đi phải lần 2 · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản 282](282-codex-kiem-di-phai-lan-2.md) cho [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54). Hết đuôi áo, khung 6 liền, màu và cỡ đầu đạt, chuôi nằm đúng sau bọc tay, cẳng tay đúng dáng. **Còn bốn lỗi, đều do bước ghép. Ảnh ImageGen đã đủ, không vẽ thêm.**

Claude đã viết sẵn script sửa ba lỗi đầu. Phiên chính của Codex tự làm, không chia subagent. Lưu vào `assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/`.

## Kết quả kiểm

Xem [trước và sau](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/mau/truoc-sau.png): hàng 1 là bản 29-2, hàng 2 và 3 là bản Claude dựng thử.

| # | Lỗi | Khung | Nguyên nhân | Sửa |
|---|---|---|---|---|
| 1 | Ống quần xa bị cắt cụt, mép nhòe như khói. Vạt áo và vòng ủng nghiêng, người vặn | 2 | Nối ống quần của `walk03` với giày của `boot`, rồi khớp cong theo bảng | Script: lấy cả người từ `boot.png`, thu nhỏ đều. Xoay giày xa 20° quanh gối, đặt dưới chân gần |
| 2 | Vạt áo lên xuống: y 245 ở khung 2, 277 ở khung 4. Lệch 32 px, tức 7 px khi người cao 90 px, nên áo như co giãn | 0–7 | Hai sheet vẽ vạt dài khác nhau | Script: kéo dọc từng đoạn, đưa vạt về y 256, giữ yên đai và đế giày |
| 3 | Tay xa còn ở phía trước người rồi nhảy hẳn ra sau trong một khung, khoảng 90 px | 2, 6 | Tay xa dính vào thân, không khớp theo bảng | Script: xoay tay xa về dưới thân, 7° ở khung 2 và 14° ở khung 6 |
| 4 | Gai nhọn nhỏ chìa ra trước ngực, quanh x 268, y 163 | 3 | Mẩu tay áo còn sót trong hình đã xóa tay | **Chưa sửa.** Xóa trong lớp `than-3` |

Cho qua: tóc gần như giữ một dáng; núm chuôi vàng ló nhẹ sau tay áo ở khung 3 và 5, vì chuôi nằm sau cẳng tay là đúng.

## Cách làm

1. Chép `parts.py`, `walk03.png`, `walk47.png`, `clean03.png`, `clean47.png`, `boot.png`, `grip.png`, `ao-vai.png`, `goc-kiem.csv`, `prompt.txt` từ `b6-ao-vai-di-29-2`, và [mau/build.py](../../../assets/imagegen/sheets/characters/ban-thu/b6-ao-vai-di-29-3/mau/build.py) sang `b6-ao-vai-di-29-3`. Chạy `python3 build.py`. Không chạy `make.py`, nó ghi đè script mới.
2. Sửa lỗi 4 trong `build.py`.
3. Dọn vụn viền ở khung 2, chỗ cổ tay xa giáp dải đai. Phóng 6 lần để thấy.
4. **Sửa `khop.csv` cho đúng hình.** Script còn ghi tọa độ đích, chưa tính bước kéo dọc và phần thân khung 2 thu đều. Tay xa ở mọi khung cũng chưa phải số đo thật. Đo trên hình rồi ghi, dựng lại `overlay.png`.
5. Dựng lại `map.png`, viết `check.txt` từ lần chạy cuối.

## Tiêu chí hoàn thành

- [ ] Mép vạt áo ở giữa thân, cả tám khung, nằm trong khoảng y 250–262. Vạt khung 6 được phép xéo.
- [ ] Khung 2: ống quần xa liền, có viền, không vệt nhòe. Giày trụ phẳng đất, giày xa nhấc gót và thấy ít nhất nửa giày.
- [ ] Tay xa đi dần từ trước ra sau và ngược lại, cổ tay xa không nhảy quá 80 px giữa hai khung.
- [ ] Không còn gai trước ngực khung 3, không vụn viền ở khung 2 và 6.
- [ ] `python3 handoff/2026-12-29/do-mau-di.py right-0.png ... right-7.png` in `DAT`.
- [ ] Khớp lệch bảng mẫu tối đa 8 px. Riêng cổ tay gần tối đa 10 px, để cẳng tay không ngắn lại. Khung 2: đo và ghi số lệch của chân và tay xa, Claude chốt bằng mắt.
- [ ] Giày trụ ở y 427, mũi Kiếm cao hơn đất, 16 hình ghép lại đúng từng điểm ảnh bằng một lệnh.

**Nộp:** như [bản 281](281-claude-sua-ao-vai-di-phai.md#tiêu-chí-hoàn-thành). Chỉ sửa `handoff/README.md` khi mọi tệp hình đã xong: lần trước bàn giao ghi 20:22 nhưng hình còn dựng lại tới 20:25, nên Claude kiểm nhầm bản dở ở nửa đầu lượt.

## Claude đã kiểm và chưa kiểm

- **Đã kiểm bản cuối 29-2:** tám khung tay không và cầm Kiếm, lớp thân, khung 2 và 3 phóng to; dựng lại ra đúng 16 hình; `do-mau-di.py` in `DAT`, đầu lệch 1,3%.
- **Đã kiểm script mới:** chạy từ thư mục sạch không lỗi, `DAT`, đầu lệch 2,6%, cổ tay gần lệch tối đa 10 px, vạt áo cách nhau khoảng 10 px, mũi Kiếm thấp nhất y 421. Xem từng khung ở cỡ 90 px trên Đạp Thiên.
- **Chưa kiểm:** GIF phát liên tục, chạy trong game, thay áo khác, lỗi 4.

## Còn chờ

- **Chủ dự án:** [ba áo và ba chiêu](../moi-duyet-ba-ao-va-ba-chieu.md), ba hướng đi mới của nam B5, Đao vác vai hay hạ thấp. Chưa có câu trả lời, đừng coi là đã duyệt.
- **Khi mẫu này đạt:** mở [đòn Kiếm và Thương](../ra-don-kiem-thuong.md), Claude viết yêu cầu thử rig 2D.
- Các việc khác: [bản 279](279-claude-ao-vai-di-phai.md#còn-chờ) và [bảng trạng thái](../../README.md#việc-và-trạng-thái).

## Không được ghi đè

`b6-ao-vai-di-29-2`, `b6-ao-vai-di-29-3/mau` và [danh sách bản 281](281-claude-sua-ao-vai-di-phai.md#không-được-ghi-đè). Không tự duyệt. Không commit hay `ship` hình.
