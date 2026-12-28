# Tiếp tục V4 sau bước đáp và đối chiếu đạo cụ · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án dặn: studio gom một loạt để Codex vẽ một lượt rồi kiểm; "thiết lập prompt chuẩn để cho codex imagegen nó vẽ mà không mắc những lỗi nữa", "phân cho handoff xử lý từng mục". Các mốc chờ duyệt giữa chừng không chặn việc vẽ bản thử. Đưa hình vào dùng vẫn cần chủ dự án duyệt.

Đọc [prompt chuẩn](../../../docs/prompt-imagegen.md) trước, rồi chạy ba luồng dưới đây. Mở mục nào chỉ đọc mục đó.

| Thứ tự | Mục | Xong |
|---|---|---|
| 1 | [Người chơi](../../2026-12-27/muc/01-nhan-vat.md) | [ ] |
| 2 | [Quái, boss, linh thú](../../2026-12-27/muc/02-quai.md) | [ ] |
| 3 | [Bản đồ, đạo cụ](../../2026-12-27/muc/03-ban-do.md) | [ ] |
| 4 | [Trang bị, vũ khí, trang sức](../../2026-12-27/muc/04-trang-bi.md) | [ ] |
| 5 | [Vật phẩm](../../2026-12-27/muc/05-vat-pham.md) | [ ] |
| 6 | [Giao diện](../../2026-12-27/muc/06-giao-dien.md) | [ ] |
| 7 | [Hiệu ứng](../../2026-12-27/muc/07-hieu-ung.md) | [ ] |
| 8 | [NPC, dân làng](../../2026-12-27/muc/08-npc.md) | [ ] |
| 9 | [Chân dung, tranh](../../2026-12-27/muc/09-tranh.md) | [ ] |
| 10 | [12 Đạo Ảnh](../../2026-12-27/muc/10-dao-anh.md) | [ ] |

Mục đang dở thì làm tiếp trong thư mục đã có, không vẽ lại từ đầu.

## Chạy song song

Chủ dự án dặn: "codex tạo subagent xử lý song song nhiều luồng cùng lúc". Phiên chính mở ba `ve_hinh` cùng lúc (mức tối đa trong `.codex/config.toml`), mỗi agent một luồng, xong phần nào giao ngay phần kế trong luồng đó.

| Luồng | Mục, theo thứ tự |
|---|---|
| A · Người | 1 → 8 → 9 → 10 |
| B · Quái và hiệu ứng | 2 → 7 |
| C · Cảnh và đồ | 3 → 4 → 5 → 6 |

- Mỗi lượt giao một con, một nhân vật, một bản đồ hoặc một nhóm icon, với thư mục riêng. Lời giao gồm dòng việc, prompt của mục, ảnh tham chiếu, bảng kiểm.
- Luồng nào xong trước thì nhận phần cuối của luồng còn nhiều việc nhất.
- Chân dung HUD (Mục 6) chờ Mục 1.
- Chỉ phiên chính sửa `handoff/`.
- Tài khoản còn dưới 20% thì làm lần lượt.

## Cách giao

- Loại hình mới: trong mỗi luồng, làm một mẫu đạt bảng kiểm rồi mới làm tiếp cùng loại.
- Hết lượt mà còn việc: đánh dấu mục đã xong ở bảng trên, ghi dở tới đâu vào cuối tệp mục đó, rồi viết bản bàn giao mới cho Codex. Không kết thúc lượt mà không giao tiếp.
- Xong cả mười mục mới giao Claude kiểm.
- File game nêu trong các mục chỉ để đọc. Gặp số lượng khác mô tả thì ghi lại, không sửa mò.


## Điểm tiếp tục

Chưa xong mục nào trong mười mục. Giữ các việc chờ duyệt trong [bảng trạng thái](../../README.md). Nếu khi nhận việc hạn mức vẫn dưới 20% thì xử lý từng phần. Đọc cuối từng tệp mục để lấy bản gần nhất, số đo và prompt thực tế.

- A · [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54), [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55). [Mục 1](../../2026-12-27/muc/01-nhan-vat.md) dùng `up/lan-5/`, `left/lan-5/`, `down/lan-4/`, `right/` của nam. [Đã soát 48 khung](../../2026-12-27/muc/01-nhan-vat.md#soát-bốn-hướng-nam). [Đã chỉnh chiều cao đứng xuống và vệt y 94](../../2026-12-27/muc/01-nhan-vat.md#hướng-xuống-lần-4). Đã [sửa màu quần ô 5](../../2026-12-27/muc/01-nhan-vat.md#chân-xa-hướng-trái-lần-5). Đã [sửa vải sát đai](../../2026-12-27/muc/01-nhan-vat.md#hướng-lên-lần-4). Đã [khử viền trâm và so nhịp](../../2026-12-27/muc/01-nhan-vat.md#trâm-hướng-lên-lần-5). Đã [đo chân trụ phải và ghép nền bản đồ](../../2026-12-27/muc/01-nhan-vat.md#chân-trụ-phải-trên-nền-bản-đồ). Đã [so gót 0→1→2 và ba hướng còn lại](../../2026-12-27/muc/01-nhan-vat.md#gót-chân-phải-và-ba-hướng-còn-lại). Còn xác nhận ngưỡng đầu 3% và kiểm trong game. Xem [lỗi gốc](../../2026-12-27/lich-su/79-claude-sua-quai-nam-v4.md). Xem [mẫu đánh nam](../../2026-12-27/muc/01-nhan-vat.md#mẫu-đánh-nam). Đã [sửa ô 2 và 4](../../2026-12-27/muc/01-nhan-vat.md#mẫu-đánh-nam-lần-2). Đã [thử hai cách sửa ô 2](../../2026-12-27/muc/01-nhan-vat.md#mẫu-đánh-nam-lần-3), cả hai chưa đạt. Đã [ghép ủng B vào ô 2](../../2026-12-27/muc/01-nhan-vat.md#mẫu-đánh-nam-lần-4), giữ chân `v4-nam-danh-1/lan-4/`. [Lần 5 ghép đầu đứng](../../2026-12-27/muc/01-nhan-vat.md#mẫu-đánh-nam-lần-5) đã giữ cỡ đầu, tiếp kiểm góc tối gáy ô 4 và nhịp lùi mắt 9 px từ 4 sang 5. Lưu riêng ở `lan-6/`. Sau đó thi pháp, trúng đòn, gục, nữ, NPC, tranh và Đạo Ảnh.
- B · [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36). [Mục 2](../../2026-12-27/muc/02-quai.md) đã có Huyễn Điệp và Tàn Binh Cổ Thành. Đã xuất hai bộ Bí Cảnh, xem [prompt, ảnh và lỗi tay đánh](../../2026-12-27/muc/02-quai.md#bí-cảnh-hồn-thú--mob4-ghost-8). Đã xuất [ba bộ Huyết Nham Hiệp, prompt và lỗi cần soát](../../2026-12-27/muc/02-quai.md#huyết-nham-hiệp).  Đã xuất [ba bộ Thiên Công Thành và ghi chú cần kiểm](../../2026-12-27/muc/02-quai.md#thiên-công-thành). Đã xuất [ba bộ Bắc Cương, prompt và điểm cần kiểm](../../2026-12-27/muc/02-quai.md#bắc-cương). Đã xuất [Vạn Tượng Thành](../../2026-12-27/muc/02-quai.md#vạn-tượng-thành). [Diêu Quang Mộng Cảnh](../../2026-12-27/muc/02-quai.md#diêu-quang-mộng-cảnh) đã xuất ba bộ. Mộng Thủy Quái có [sơ đồ và mẫu đứng mới](../../2026-12-27/muc/02-quai.md#mười-xúc-tu). [Bốn dáng lần 3](../../2026-12-27/muc/02-quai.md#mộng-thủy-quái-bốn-dáng-lần-3) đã có ảnh riêng. Tiếp sửa móc xanh trên cung 4 của windup trong `boss4-4/lan-4/`, giữ idle và ba dáng còn lại lần 3, attack gốc. Kiểm lề trái run trước khi ghép. Khi kiểm Sa Hạt dùng [sheet tách lại](../../2026-12-27/muc/02-quai.md#tách-lại-sheet-sa-hạt). Đã xuất [Thái Hằng Di Chỉ, prompt và lỗi cần soát](../../2026-12-27/muc/02-quai.md#thái-hằng-di-chỉ). Đã đếm chín đầu Cửu Đầu Mãng ở cả sáu ô. Đã xuất [Vạn Linh Cốc, prompt và lỗi cần soát](../../2026-12-27/muc/02-quai.md#vạn-linh-cốc). Đã xuất [Vực Khởi Nguyên](../../2026-12-27/muc/02-quai.md#vực-khởi-nguyên). Đã [sửa hai khung đánh và tách lại răng](../../2026-12-27/muc/02-quai.md#sửa-hai-khung-đánh-bí-cảnh). Dùng `lan-2/` của `mob4-ghost-6` và `mob4-ghost-8`. Đã [sửa hurt và run của Xích Nham Giải](../../2026-12-27/muc/02-quai.md#sửa-xích-nham-giải). Đã [sửa lấy đà và đánh lần 3](../../2026-12-27/muc/02-quai.md#xích-nham-giải-lần-3). Dùng `mob4-volcano-13/lan-3/`. Đã [đối chiếu gai mai và sửa chân trước xa của Nham Giáp Quy](../../2026-12-27/muc/02-quai.md#nham-giáp-quy-lần-2-và-đối-chiếu-mai-giải). Dùng `mob4-volcano-11/lan-2/`. Đã [sửa móng Huyết Nham Tích](../../2026-12-27/muc/02-quai.md#huyết-nham-tích-lần-2), dùng `mob4-desert-12/lan-2/`. Đã [soát Thiên Công Thành](../../2026-12-27/muc/02-quai.md#soát-thiên-công-thành). Đã [soát Bắc Cương](../../2026-12-27/muc/02-quai.md#soát-bắc-cương) và [sửa móng Sương Ưng](../../2026-12-27/muc/02-quai.md#sương-ưng-lần-2), dùng `mob3-snow-7/lan-2/`. Đã [sửa Tuyết Lang](../../2026-12-27/muc/02-quai.md#tuyết-lang-lần-2), dùng `mob3-snow-0/lan-2/`. Đã [soát Vạn Tượng Thành](../../2026-12-27/muc/02-quai.md#soát-vạn-tượng-thành). Đã [sửa chân Thiên Cơ Khôi Lỗi](../../2026-12-27/muc/02-quai.md#thiên-cơ-khôi-lỗi-lần-2), dùng `mob3-snow-3/lan-2/`. Đã [soát hai boss Diêu Quang](../../2026-12-27/muc/02-quai.md#soát-hai-boss-diêu-quang) và [Thái Hằng](../../2026-12-27/muc/02-quai.md#soát-thái-hằng-ở-cỡ-gif). Sau Mộng Thủy Quái sửa tay lấy đà Thủ Đài Thạch Linh và mắt hai boss. Đã [soát Vạn Linh Cốc và Vực Khởi Nguyên](../../2026-12-27/muc/02-quai.md#soát-vạn-linh-cốc-và-vực-khởi-nguyên). Tiếp sửa đuôi Thanh Xà Đầm, tay cầm châu và kiểm đầu Cửu Vĩ. Xử lý lỗi của các nhóm trước khi bổ sung khung bước 3. Chọn nền theo màu từng con, không dùng nguyên bước ép xanh lá xuống bằng đỏ của nhóm lửa cho quái tông lạnh. Lấy mẫu đúng mã trong `assets/muse/reference/beasts/` và nét Sa Hạt. Lưu riêng từng mã trong `assets/imagegen/hieu-ung/quai-v4-5/`. Giữ ghi chú các lỗi cần kiểm lại của từng con và sự cố tái xuất bản 3. Sau quái đến [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58).
- C · [#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56). [Mục 3](../../2026-12-27/muc/03-ban-do.md) đã [ghép mép chutuoc và battlefield](../../2026-12-27/muc/03-ban-do.md#ghép-mép-chutuoc-và-battlefield), [tuyetvuc dùng bản ghép lần 2](../../2026-12-27/muc/03-ban-do.md#nền-tuyetvuc). Soát va chạm và đạo cụ trong game khi có thể. Đã [ghép thienvan](../../2026-12-27/muc/03-ban-do.md#nền-thienvan). Đã ghép [lathien](../../2026-12-27/muc/03-ban-do.md#nền-lathien) và [dongphugioi](../../2026-12-27/muc/03-ban-do.md#nền-dongphugioi). Đã ghép [tiencuong](../../2026-12-27/muc/03-ban-do.md#nền-tiencuong). Đã xuất [làng và hang](../../2026-12-27/muc/03-ban-do.md#làng-và-hang-lần-1). Đã [đối chiếu 37 mã](../../2026-12-27/muc/03-ban-do.md#đạo-cụ-đang-dùng) và [thử guồng nước hai lượt](../../2026-12-27/muc/03-ban-do.md#guồng-nước). Đã [căn đế guồng và mép hồ](../../2026-12-27/muc/03-ban-do.md#guồng-nước-và-mép-hồ). Dùng `prop4-13/lan-3/thu-2/` và `village/lan-2/ground-east-b.png`. Đã thử [đèn đá](../../2026-12-27/muc/03-ban-do.md#đèn-đá-prop2-0) và [giếng](../../2026-12-27/muc/03-ban-do.md#giếng-prop2-2). Đã [thử xe](../../2026-12-27/muc/03-ban-do.md#xe-prop2-3) và [đối chiếu vùng va chạm](../../2026-12-27/muc/03-ban-do.md#đối-chiếu-khung-game-và-va-chạm). Đã [thử thùng gỗ](../../2026-12-27/muc/03-ban-do.md#thùng-gỗ-prop2-4). Tiếp 32 mã từ prop2-5 theo ma.tsv, bỏ qua prop4-13. Dùng thêm 37 mẫu đúng khung game ở `props/kiem-de/mau/`, xem `props/kiem-de/kich-thuoc.tsv` trước khi căn đáy. Dùng ảnh gốc và prompt đạo cụ V4, lưu riêng dưới `assets/imagegen/hieu-ung/ban-do-1/props/<mã>/`. Sau đó làm các lớp cảnh. Vực Khởi Nguyên đã ghép ba lớp, sect lấy lượt 2. Đã xuất [sea](../../2026-12-27/muc/03-ban-do.md#nền-sea), [đã kiểm tâm ô nước và mép đông](../../2026-12-27/muc/03-ban-do.md#đối-chiếu-sea-với-lưới-nước). Đã [soát đế 18 ảnh](../../2026-12-27/muc/03-ban-do.md#soát-đế-18-ảnh), còn so màu vật liệu. Sau cảnh đến trang bị, vật phẩm và giao diện [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57).

## Kiểm thử

Đã so hai bản đánh nam, mỗi bản sáu PNG và hai GIF nối. Đã đếm xúc tu trên bốn PNG thử, kiểm 30 PNG và 15 GIF của năm quái, đối chiếu bốn đạo cụ tại bảy vị trí theo lưới va chạm. Chưa chạy game, chưa duyệt. Xem prompt thực tế và ảnh kiểm ở cuối ba mục.

### Các lượt trước

Đã xem ba phương án bước đáp, giải mã sáu GIF nối của nam. Đã kiểm 36 PNG và 18 GIF của Thiên Cơ Khôi Lỗi và năm boss. Đã đối chiếu đèn trên ba nền bản đồ, giếng trên nền sáng và tối. Prompt và số đo ở cuối mục 1–3. Chưa thử trong game, chưa duyệt.

Đã kiểm sáu PNG và bốn GIF nối của nam, đếm đúng mười đầu xúc tu ở mẫu đứng mới. Đã kiểm 24 PNG và 12 GIF của Tuyết Lang cùng ba quái Vạn Tượng Thành. Đã so hai lượt sửa guồng và ghép lên ba nền làng ở cùng vị trí. Chưa thử trong game. Các mục 1–3 có link prompt, ảnh đối chiếu và lỗi còn lại.

Đã kiểm 48 PNG và tám GIF nam, hai GIF ghép nền, 18 PNG và chín GIF Bắc Cương bản đầu, sáu PNG và ba GIF Sương Ưng lần 2. Đã xem hai bản guồng nước trên nền sáng, tối và nền làng. Chưa thử trong game. Xem prompt thực tế và các điểm chưa đạt ở cuối mục 1, 2, 3.

Đã xem trâm và 32 khung đi, ba quái Thiên Công Thành, hai nửa làng ghép và nền hang. Kiểm 30 PNG và 11 GIF. Chưa thử trong game. Đã reset sau khi chủ dự án yêu cầu tiếp tục. Lượt 24 đã kiểm sáu PNG, sheet và ba GIF Huyết Nham Tích lần 2.

Lượt trước kiểm 12 PNG, hai sheet và sáu GIF của Giải lần 3 và Quy lần 2. Năm PNG giữ nguyên của Quy trùng từng byte với lần đầu. Chưa thử trong game. Số liệu toàn bộ dưới đây từ lượt trước.

Đối chiếu #36 đủ 33 mã. Kiểm 198 PNG quái và 48 PNG nam không có điểm rời. Giải mã đủ 99 GIF quái và 8 GIF nam. Kiểm 33 sheet quái, mỗi sheet có sáu cụm, không chạm mép ô. Dùng `mob-element-4/lan-2` và sheet `mob4-desert-0/tach-lai` với sáu PNG và GIF ở thư mục cha. Chưa xác nhận ngưỡng cỡ đầu, cỡ thân hay nhịp trong game. Dùng `uv run handoff/2026-12-27/kiem-thu-v4.py THƯ_MỤC...` với [script kiểm](../../2026-12-27/kiem-thu-v4.py). Đã xem ảnh tĩnh, chưa thử trong game. Số đo trên PNG chưa xác nhận độ trượt khi chơi. Khi đủ mười mục, Claude kiểm thêm với art-director và technical-artist như [bản 83](../../2026-12-27/lich-su/83-claude-sua-quai-5-nam-4.md).

## Không được ghi đè

Mọi bản thử cũ, `assets/muse/`, bộ V3, atlas và gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Không tạo issue game.
