# Chia phase V4

**Đã đóng ngày 30/12/2026.** Chủ dự án đồng ý không làm tiếp phase 4 đến 12. Phần còn cần đã chuyển sang [danh sách đồ họa còn thiếu](../2026-12-30/do-hoa-con-thieu.md). Luật "chưa merge V4" bên dưới vẫn giữ.

**VFX · 29/12/2026** · [Phong cách đã chốt và demo đối chiếu](../2026-12-29/chot-phong-cach-vfx.md). Việc duyệt từng tệp vẫn theo quy trình hiện hành.


Chủ dự án chốt 28/12/2026: "chia phase đi sâu fix từng phần một, tránh tổng hợp không kiểm soát được". Bảng này thay cách chạy ba luồng song song.

## Luật

1. Mỗi lúc chỉ **một phase** mở. Một phase là một đối tượng, một loại việc, tối đa 16 hình. **Ngoại lệ chủ dự án đồng ý 28/12/2026:** Phase 5 chạy song song với Phase 3, tối đa hai luồng, mỗi luồng một thư mục và được duyệt riêng. Muốn mở cặp khác thì hỏi chủ dự án.
2. Thứ tự trong phase: Codex vẽ → Claude kiểm → Codex sửa → chủ dự án duyệt. Được duyệt mới mở phase sau.
3. Không vẽ trước, không sửa kèm việc của phase khác. Thấy lỗi ngoài phase thì ghi một dòng vào "Ghi lại để sau".
4. Cùng một lỗi sửa ba lần chưa được thì dừng, giao chủ dự án.
5. Mỗi phase kết thúc bằng một ảnh so sánh và một GIF để chủ dự án xem.
6. Phase chưa mở thì để `Bị chặn` trong [bảng việc](../README.md), không để `Sẵn sàng`.

## V4 tách riêng cho tới khi đạt chuẩn

> **Thay đổi ngày 30/12/2026.** Chủ dự án nhắn: "Tôi muốn fix xong và merge vào main luôn, sau đó phần nào thiếu thì bổ sung từ từ không chờ nữa á". Code V4 xong phần nào merge vào `main` của repo game phần đó, vẫn mở bằng `?art=v4`. Hình chưa có V4 thì dùng hình V3. Hình vẫn phải được duyệt từng bộ mới đưa lên repo công khai. Các luật bên dưới về PR #294 và điều kiện merge chỉ còn để tra cứu.
>
> Cùng ngày, chủ dự án nhắn tiếp: "Tôi muốn thay V3 luôn để các issues sau fix theo V4 luôn". V4 là đồ họa chính thức: game mở bình thường là V4, thiếu hình nào thì tạm dùng V3. `?art=v4` xem bản nháp trên máy, `?art=v3` xem lại bản cũ. Xem [PR #415](https://github.com/giathanh/van-hon-van-dao/pull/415).

Chủ dự án chốt 28/12/2026: "phần fix V4 là tách rời cho đến khi đạt tiêu chuẩn mới merge vào main".

- **Duyệt một phase chỉ mở phase sau**, không phải lệnh merge. Hình V4 đã duyệt vẫn nằm trong thư mục bản thử, không thay bộ đang dùng, không thêm ngoại lệ `.gitignore`, không `ship`, không phát hành.
- **Repo game:** mọi code V4 nằm trên nhánh của [PR #294](https://github.com/giathanh/van-hon-van-dao/pull/294), giữ dạng nháp. Sửa thêm thì làm trên nhánh đó, không mở PR V4 khác vào `main`. Chơi thử bằng cách chạy nhánh này trên máy.
- **Trên `main` của repo này** chỉ có tài liệu điều phối (bàn giao, luật, prompt, script đo) vì bot đọc từ đó. Bốn ảnh `v4-nam-4/` đã duyệt từ trước thì giữ nguyên.
- **Chỉ merge khi** đủ cả ba: mọi phase chủ dự án chọn cho bản đầu đã duyệt, đã chơi thử trong game đạt, và chủ dự án nói rõ "merge V4".

## Các phase

Chủ dự án dặn 28/12/2026: làm sáu task đã ghim (#36, #54, #55, #56, #57, #58) trước, rồi tới yêu cầu mới (#62, #63); "cái nào common thì sắp xếp làm luôn". Việc cùng một đối tượng được gộp vào một phase để mỗi hình chỉ sửa một lần. Mỗi task ghim có mẫu được duyệt rồi mới vẽ hàng loạt.

| Phase | Làm gì | Số hình | Duyệt điều gì | Issue |
|---:|---|---:|---|---|
| 1A · đã duyệt | Nam: một thế đứng tiên hiệp đơn giản hướng phải và xuống, kèm dáng hạ người và ngồi thiền | 4 | Đứng ung dung, không khép nép; đứng, afk và ngồi thiền là một bộ | [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) |
| 1B · đã duyệt | Nhịp thở trên thế đứng đã duyệt, hai hướng | 16 | Nhìn ở cỡ trong game thấy rõ đang thở, vũ khí đi theo tay | [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) |
| 1C · đã duyệt | Dọn mép và tóc của 1B, rồi [tay cầm vũ khí tự nhiên](lich-su/158-claude-xin-duyet-1c-ban-6.md): bàn tay nắm đúng cán, hướng phải và xuống, trái lật gương | 10 | Quay phải, trái nhìn đúng là đang cầm | [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74) |
| 1D · đã duyệt | [Đổi ba tư thế chủ dự án chọn, vẽ lại bảy vũ khí theo nét V4](lich-su/168-claude-xin-duyet-tay-cung.md). Bộ dùng từ đây là `v4-vu-khi-4` | 8 | Vũ khí và người như cùng một người vẽ | [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74), [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) |
| 2 · đã duyệt | [Nam đi hướng phải và xuống](lich-su/190-claude-xin-duyet-nam-di-ban-13.md), bản `v4-nam-di-13`: giữ đầu và thân của thế đứng đã duyệt, vẽ mới chân, vạt áo và hai tay vung. Đứng thì tay trái chắp sau lưng, đi thì thả ra | 16 | Đứng sang đi không nhảy hình, không đổi màu | [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) |
| 3 · [đã dừng 30/12/2026](../2026-12-30/viec-sau-duyet.md#đã-dừng) | [Nam đi hướng trái và lên](nam-di-ban-15.md): trái lật gương từ hướng phải, lên vẽ mới theo mẫu nhìn từ sau | 16 | Bốn hướng là cùng một người | [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) |
| 4 | Nam thi pháp hướng phải 10 khung, ngồi thiền 4 khung | 14 | Có lấy đà, ra lực, thu về; afk lâu ngồi thở êm; màu không đổi | [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) |
| **5 · đang mở** | [Cuồng Lang: đổi nét và màu cả sáu tư thế](cuong-lang.md), vẽ lại trúng đòn cho khỏi giống tru | 6 | Quái và nam nhìn như một người vẽ | [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) |
| 6 | Sa Hạt, Cổ Lôi Giao: đổi nét, màu, rồi sửa luôn lỗi dáng và cỡ | 12 | Mẫu quái dùng được cho cả nhóm | [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) |
| 7 | Nữ đứng yên hướng phải và xuống, theo nhịp thở đã duyệt ở Phase 1 | 16 | Nữ và nam cùng một bộ | [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55) |
| 8 | Vực Khởi Nguyên: nền, lớp mây đảo, tiền cảnh; đá giếng, xe gỗ, lư hương và tối đa 10 đạo cụ từ `prop3-7` | 16 | Người, quái, cảnh đặt chung thấy hợp màu | [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56) |
| 9 | 16 icon chiêu đầu tiên, khớp hiệu ứng đã duyệt | 16 | Nhận ra chiêu ở cỡ trong game | [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57) |
| 10 | Nam đánh kiếm 8 khung | 8 | Vũ khí nằm đúng tay, đòn có lực | [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) |
| 11 | Rồng cưỡi: 12 khung bay và 4 khung nam ngồi | 16 | Thân duỗi dài, uốn lượn, người ngồi đúng lưng | [#63](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/63) |

Lỗi cụ thể của Phase 2, 3, 6 nằm ở bảng "Claude kiểm để thử trong game" trong [bản 122](lich-su/122-claude-ba-luong-v4.md). Phase 2 không vá khung đi cũ nữa mà dựng trên các lớp đã duyệt ở Phase 1, vì khung cũ khác thế đứng ở màu, tay áo và tay trái. Phase 3 làm theo cách này nếu Phase 2 đạt.

Chủ dự án chốt 28/12/2026: dáng đứng đơn giản, đúng chất tiên hiệp, nhất quán với afk và ngồi thiền. Khung ngồi ở Phase 4 làm từ hình ngồi thiền đã duyệt ở Phase 1A.

Thế đứng duyệt ở Phase 1A là dáng nghỉ của nam từ đó về sau: khung đi, thi pháp, đánh đều bắt đầu và kết thúc ở thế này. Nữ, Đạo Ảnh và NPC cũng tránh đứng khép chân, buông tay thẳng.

**Phase 12 trở đi** áp mẫu đã duyệt cho phần còn lại, vẫn chia tối đa 16 hình mỗi phase. Claude viết chi tiết khi tới lượt.

| Thứ tự | Phần còn lại | Issue |
|---:|---|---|
| 1 | Nam: đứng và thi pháp các hướng khác, đánh theo vũ khí, sửa mặt lúc gục, cử chỉ khi afk | [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62) |
| 2 | 14 quái quá ngưỡng nét, linh thú | [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) |
| 3 | Nữ đủ bộ, NPC, dân làng | [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55) |
| 4 | Bản đồ và đạo cụ còn lại, icon, giao diện, vật phẩm, trang bị, hiệu ứng | [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56), [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57), [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58) |
| 5 | Rồng đứng yên, phượng, hạc, hồ ly | [#63](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/63) |
| 6 | Chân dung, tranh, 12 Đạo Ảnh (làm cuối vì nhiều nhất, 937 hình) | [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55), [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56) |

## Kiểm trong game 28/12/2026

Claude chơi thử trên server test (nhánh PR #294, `?art=v4`), nam cầm kiếm. Ảnh nằm ở `ban-thu/v4-nam-mem-2/kiem-trong-game/` trên máy chủ dự án.

| Thấy gì | Xử lý ở |
|---|---|
| Tung chiêu: từ đứng nghiêm bật thẳng sang dang chân, hai chân y nguyên suốt chiêu, khoảng 0,3 giây rồi bật về. Áo tối hẳn đi | Phase 4 |
| Quay mặt xuống mà tung chiêu thì người bật sang phải | Phase 12, thi pháp hướng xuống và lên |
| Hiệu ứng bay ra khoảng 0,1 giây sau khi bấm. Lấy đà quá dài thì chiêu bay trước khi tay đẩy | Phase 4: năm khung đầu tối đa 200 ms |
| Đứng yên 12 giây thì game cho ngồi thiền, nhưng nam V4 chưa có hình ngồi nên vẫn đứng | Phase 4, thêm 4 khung ngồi |
| Cuồng Lang gục lơ lửng trên không, cách bóng dưới đất gần bằng nửa thân | Code, nhánh PR #294, trước Phase 5 |
| Rồng cưỡi: cuộn tròn một ảnh, đi sang phải mà đầu quay trái, người đứng sau lưng rồng | Phase 11 và code |
| Ngồi thiền thì rồng biến mất ngay, không có động tác chuyển | Chủ dự án chọn ở Phase 11: giữ, hoặc cho rồng nằm cạnh |

## Kiểm mang trang bị 28/12/2026

Chủ dự án dặn khi duyệt Phase 1A: "kiểm chứng thêm lúc mang trang bị". Claude ghép trang bị của game lên bốn dáng đã duyệt bằng [script](thu-trang-bi.py), theo đúng cách đặt của game. Từ đây mỗi phase vẽ nam đều kèm `vi-tri.csv` và ảnh ghép này.

| Thấy gì | Xử lý ở |
|---|---|
| Đứng hướng xuống: không che mặt, nhưng vũ khí cũng chạy dọc cẳng tay | Phase 1C |
| Đứng hướng phải: góc nghiêng cũ của game (`lean: 14`) làm Kiếm, Đao, Trượng che mặt. Đổi thành −19 thì tránh được mặt, nhưng chủ dự án thấy cầm chưa tự nhiên: tay mở, cán chạy dọc cẳng tay | [Phase 1C](lich-su/168-claude-xin-duyet-tay-cung.md), phải vẽ tay cầm |
| Ngồi thiền và hạ người: cầm vũ khí dựng đứng, Thương, Trượng và Cung chọc xuống dưới mặt đất | Phase 4. Đề xuất: cất vũ khí khi ngồi |
| Ngân Nguyệt Ngọc Quan chồng lên quan hoa sen, thành hai mũ | Phase 10: vẽ ngọc quan ôm búi tóc, hoặc bản tóc không có hoa sen |
| Vũ khí đeo lưng, cánh, pháp trận, linh châu: đúng chỗ, không che mặt | Đạt |
| Vũ khí còn là nét pixel cũ, lệch với người V4 | [Phase 1D](lich-su/168-claude-xin-duyet-tay-cung.md). Cán giữ độ dày, độ dài và điểm nắm của Phase 1C để bàn tay vẫn khớp |
| Phụ kiện còn là nét pixel cũ | Phase 12 trở đi, phần trang bị |
| Đổi màu tóc, y phục, đai, giày: chưa thử được, vì cần bản đồ lớp riêng cho từng khung V4 | Code và script tách lớp, sau Phase 2 |

## Bài học đồ họa áp dụng từ Phase 3

Rút từ nghiên cứu game tiên hiệp khác, chủ dự án đồng ý hướng này ngày 28/12/2026. Không đổi hình đã duyệt, không làm trước khi phase tương ứng mở.

| Làm ở | Việc | Kiểm thế nào |
|---|---|---|
| Phase 3 | **Lệch nhịp phần mềm.** Ở `v4-nam-di-8`, tóc, dải lưng và tua cùng lệch nhiều nhất ở khung 2 và 6 nên trông như một khối. Cho tóc trễ 1 khung sau thân, dải lưng và tua trễ 2 khung. Sửa góc xoay trong `build.py`, không vẽ lại, không tăng biên độ. Làm cho hai hướng mới, kèm một bản thử cho hai hướng của Phase 2 để bốn hướng cùng nhịp | Tóc và tua không cùng lên đỉnh ở một khung; khung 7 nối 0 không giật. Chủ dự án xem bản thử cạnh bản đã duyệt rồi chọn |
| Phase 3 trở đi | **Vẽ đủ phần bị che.** Áo dưới tóc, thân dưới tay, tóc sau tay đều vẽ liền rồi mới chồng lớp. Không khoét lớp dưới theo lớp trên, vì đó là nguyên nhân đường hở ở vai bản 7 | Ẩn từng lớp trên: lớp dưới không có lỗ. `do-manh.py` báo `ok` |
| Phase 4 | **Không kéo dài chiêu.** Giữ thi pháp tối đa 720 ms và giới hạn 200 ms cho năm khung đầu. Muốn mạnh hơn thì làm rõ tư thế, không thêm thời gian | Cộng thời lượng khung |
| Trước Phase 9, để icon theo màu cuối | **Thử một chiêu Đao, một tuyệt kỹ.** Chiêu Đao ngả cam vàng, để đỏ đậm cho vùng cảnh báo của boss. Tuyệt kỹ tách hai lớp: sau lưng và trước ngực | Đặt cạnh vùng cảnh báo vẫn phân biệt ngay. Mặt và tay không bị che. Chủ dự án duyệt mẫu rồi mới làm chiêu khác |
| Phase 12, nhóm hiệu ứng | **Sửa sáu chiêu chìm trên nền cỏ:** `bach-mach-quy-nguyen`, `hoi-xuan-lien-cham`, `xuyen-huyet`, `thanh-vu`, `lac-diep`, `linh-tien`. Nét dày hơn, lõi sáng hơn, giữ hình và màu hệ | Ghép lên cỏ và đá thật ở cỡ trong game, nhận ra hệ ngay |

## Ghi lại để sau

- Tiến độ, bản thử và lỗi tồn của ba luồng cũ: [bản 122](lich-su/122-claude-ba-luong-v4.md). Mười danh sách trong `2026-12-27/muc/` giữ làm tra cứu, không phải lệnh vẽ.
- [PR game #294](https://github.com/giathanh/van-hon-van-dao/pull/294): quái lệch mặt đất khi đổi tư thế vì ảnh cắt sát; script chép hình bỏ qua thư mục `lan-*` và `net-mem/`. Xử lý trước khi thử Phase 5 trong game.
- Lớp thân hướng xuống `v4-nam-cam-7/dung/lop/down-body-*.png` có răng cưa ở ống quần, khác khung đứng đã duyệt của `v4-nam-mem-4`. Bảy vũ khí ghép trên lớp này nên kiểm lại và thay quần trước khi "merge V4".
- Nam đi `v4-nam-di-8`, ảnh gốc 1080: đuôi tóc hướng phải khung 2–6 có nét viền rỗng; vai hướng xuống cả 8 khung có đường đen trắng đứt đoạn 1 px; khe tóc hướng xuống khung 0, 1, 3, 7 có đốm xanh sẫm. Gần như không thấy ở ảnh 360 và 120. Dọn trước khi "merge V4", và Phase 3 không lặp lại ba lỗi này.
- Nam đi `v4-nam-di-11`, chỉ thấy khi phóng to: ngọn tóc sau vai phải 3–6 nhòe, phải 4–5 có vệt tóc sát tay áo; phải 0 có chấm đen dưới đai; xuống 0–1 nếp ngón nhạt và mép đai có nấc; cả hai hướng có vạch trắng 1 px dưới đai. Dọn trước khi "merge V4".
- Nam đi `v4-nam-di-13`, chỉ thấy khi phóng to: phải 5 có đốm xám giữa các ngón tay trái; xuống 4–5 mép sau của đai thành góc nhọn, cả 8 khung hướng xuống có vệt nhòe ngắn dưới góc đó và vệt ngang nhạt trên bắp tay áo trái. Dọn trước khi "merge V4".
- Nam đi hướng lên `v4-nam-di-14`, chỉ thấy khi ẩn lớp tóc: góc vai áo nhô ra vuông ở mép trên tay áo. Dọn trước khi dùng kiểu tóc khác cho hướng lên.
- Nam đi hướng lên `v4-nam-di-15`, chỉ thấy khi phóng to: mảng kem hồng ở gấu tay áo, da cổ tay ngả vàng, ngọn tóc và đốm lẻ. Nguyên nhân và cách sửa ở [kết quả kiểm](../2026-12-29/kiem-nam-di-15.md#lỗi-nhỏ-chỉ-ở-hướng-lên-chỉ-thấy-khi-phóng-to). Dọn trước khi "merge V4".
- Đứng sang đi: nam V4 nên bắt đầu vòng đi từ khung 2, lúc hai tay gần hông, để tay trái không nhảy từ sau lưng ra. Phase 2 đã duyệt; đề xuất issue code sau khi Phase 3 được duyệt, để đưa đủ bốn hướng vào nhánh V4 trong một lần. Bốn hướng cùng nhịp: khung 0 là chân phải ở phía trước.
- Bản xem thử `?art=v4` vẽ nam V4 không có trang bị nào, nên chưa kiểm trang bị trong game được. Đã giao [game #319](https://github.com/giathanh/van-hon-van-dao/issues/319), chờ [#74](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/74) đóng.
- Repo game cần hai issue để chạy khung đứng, thi pháp và tọa kỵ mới. Làm trên nhánh V4 sau khi mẫu của phase tương ứng được duyệt, không vào `main`.
