# Tiếp tục V4 sau bước nữ, ba mõm Cửu Đầu Mãng và bốn thùng gỗ · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Hạn mức gần nhất 16%. Kiểm lại trước khi chia việc, dưới 20% thì làm tuần tự. Giữ hurt-0 nam bản 3 trong [chuỗi thử](../../2026-12-27/muc/01-nhan-vat.md#kiểm-ổn-định-69-khung-nam) và [Thủ Đài lần 5](../../2026-12-27/muc/02-quai.md#thủ-đài-thạch-linh-lần-5). Chưa duyệt hình.

- A · [Nữ đi phải lần 4](../../2026-12-27/muc/01-nhan-vat.md#nữ-đi-phải-lần-4). Giữ phân biệt hai giày và khoảng hở 3 px. Thử trong `v4-nu-di-1/right/lan-5/` với hình que đánh dấu gót từng khung, sửa chân trụ lùi không đều và nối đứng. Đo ngưỡng 2 px và mặt 3% trước khi chuyển hướng.
- B · [Cửu Đầu Mãng lần 6](../../2026-12-27/muc/02-quai.md#cửu-đầu-mãng-lần-6). Xem kết quả từng đầu cuối mục 2. Tiếp [chín mõm trúng đòn](../../2026-12-27/muc/02-quai.md#chín-mõm-khi-trúng-đòn), so đầu 5 và 6 với đứng theo góc ngửa trước khi sửa trong `boss3-3/lan-7/`. Đủ chín đầu, giữ mí khép, kiểm ba mốc 5%.
- C · [Giếng](../../2026-12-27/muc/03-ban-do.md#kiểm-đá-giếng-ở-cỡ-bản-đồ), [xe lần 2](../../2026-12-27/muc/03-ban-do.md#xe-gỗ-lần-2), [bốn thùng](../../2026-12-27/muc/03-ban-do.md#bốn-thùng-gỗ-prop3-4). Tiếp `props/prop3-5/` theo muse cùng mã, đối chiếu hai vị trí làng, nông trại và region.ts. Giữ xe lần 2 để so, thử tăng tương phản gỗ trên đá biển và thu đá nhỏ bên phải giếng trong bản riêng.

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

Chưa mục nào hoàn tất. Giữ [việc chờ duyệt](../../README.md) và [toàn bộ mốc, lỗi tồn và kết quả kiểm của các lượt trước](../lich-su/117-codex-gieng-xe-v4.md#điểm-tiếp-tục). Bản thử, prompt thực tế, tiêu chí và ảnh đối chiếu nằm ở các mục liên kết bên dưới. Khi hạn mức dưới 20% làm tuần tự.

### A · Người

[#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) và [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55). Giữ bộ nam đi trong `assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/` gồm `up/lan-5/`, `left/lan-5/`, `down/lan-4/`, `right/`. [Đối chiếu đầu 48 ô và lần 6 hướng lên](../../2026-12-27/muc/01-nhan-vat.md#đo-vùng-đầu-và-thử-ghép-hướng-lên). Kiểm lại vệt ngang tóc, 10 ô nghi lệch cỡ đầu, hướng xuống lệch ngang, chân trụ khi chuyển từ đứng sang đi. Đối chiếu 3% bằng mốc mặt trước khi chốt. [Đánh lần 6](../../2026-12-27/muc/01-nhan-vat.md#mẫu-đánh-nam-lần-6) đã sửa gáy và nhịp thu đòn. Dùng `v4-nam-danh-1/lan-6/` để so.

Đã xuất [sáu ô thi pháp](../../2026-12-27/muc/01-nhan-vat.md#nam-thi-pháp-lần-1) trong `v4-nam-phep-1/`. Dùng sheet ô 128 để kiểm lề và PNG 120 để kiểm chuyển động. Đã có [ba khung trúng đòn](../../2026-12-27/muc/01-nhan-vat.md#nam-trúng-đòn-lần-1) trong `v4-nam-trung-1/`. Đã xuất [sáu khung gục](../../2026-12-27/muc/01-nhan-vat.md#nam-gục-lần-1) trong `v4-nam-guc-1/`. Đã [đo hai mốc và thử sửa tay gục 5](../../2026-12-27/muc/01-nhan-vat.md#đo-hai-mốc-mặt-và-sửa-tay-khi-gục). [Trúng 0 lần 2](../../2026-12-27/muc/01-nhan-vat.md#trúng-0-lần-2) và [nối thi pháp](../../2026-12-27/muc/01-nhan-vat.md#nối-bước-với-thi-pháp). Giữ đế gần x 58–68 y 105. Thử tư thế thu chân sau cast-5. Kiểm lại hurt-1, 2, gục 1–5 và chân khi nối đứng. Thử tiếp gục 5 trong thư mục mới, giữ tay hướng trước, má tựa tay, cằm đủ dài. Dùng prompt và ảnh tham chiếu cuối mục 1. Tiếp bộ nữ theo kết quả mục 1, NPC, tranh và Đạo Ảnh.

### B · Quái và hiệu ứng

[#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36). Dùng [Mộng Thủy Quái lần 4](../../2026-12-27/muc/02-quai.md#mộng-thủy-quái-lần-4) và `boss4-4/kiem-neo/sau/` để kiểm. Đủ mười đầu xúc tu khi lấy đà. Đã ghép thử sáu khung với lề trên 12%, đọc đủ ba GIF. Đã [đo thêm mốc và thử căn lại](../../2026-12-27/muc/02-quai.md#đo-đầu-hai-boss-và-thử-căn-lại-mộng-thủy-quái). [Đã so hai bản gục và góc mặt Thủ Đài](../../2026-12-27/muc/02-quai.md#so-góc-thủ-đài-và-mắt-mộng-thủy-quái). Giữ thân trong `sau/`, giữ [ô gục lần 6 đã kiểm nối](../../2026-12-27/muc/02-quai.md#kiểm-nối-gục-mộng-thủy-quái-lần-6). Còn sai lệch hurt và attack trong mục 2.

Đã [sửa tay lấy đà và dây leo Thủ Đài Thạch Linh](../../2026-12-27/muc/02-quai.md#thủ-đài-thạch-linh-lần-2). Dùng `boss3-12/lan-2/windup.png`. Đã kiểm bốn khung, lấy đà trong ngưỡng theo hai mốc. Đã [khép bốn mắt và đo lại](../../2026-12-27/muc/02-quai.md#thủ-đài-thạch-linh-lần-3). Giữ hurt lần 4 và down lần 5, không co cả đầu. [Cửu Đầu Mãng lần 3](../../2026-12-27/muc/02-quai.md#cửu-đầu-mãng-lần-3) có bản hurt mới, đã [kiểm GIF](../../2026-12-27/muc/02-quai.md#kiểm-nối-cửu-đầu-mãng-lần-3), đã [thử tách sừng lần 4](../../2026-12-27/muc/02-quai.md#cửu-đầu-mãng-lần-4). Đã [đo thêm ba mốc mõm](../../2026-12-27/muc/02-quai.md#ba-mốc-mõm-cửu-đầu-mãng). Kiểm tiếp cỡ đầu và nối các dáng. Giữ [các bản từng vùng](../lich-su/107-codex-buoc-dap-v4.md#điểm-tiếp-tục), gồm Sa Hạt tách lại và ghi chú sự cố tái xuất lần 3. Tiếp đuôi Thanh Xà Đầm, tay cầm châu Cổ Hồn Thủ Vực, đầu Cửu Vĩ và các lỗi tồn trước khi thêm bước 3. Tham chiếu đúng mã trong `assets/muse/reference/beasts/` và nét Sa Hạt, chọn nền theo màu từng con, lưu riêng trong `assets/imagegen/hieu-ung/quai-v4-5/<mã>/`. Sau đó [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58).

### C · Cảnh và đồ

[#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56). [Đã thử bốn hòm gỗ](../../2026-12-27/muc/03-ban-do.md#bốn-hòm-gỗ-prop2-5), so 22 ô chặn. Đã căn [bàn đá và bốn ghế](../../2026-12-27/muc/03-ban-do.md#bàn-đá-prop2-7) trên hai nền bản đồ. Kiểm [bàn cờ](../../2026-12-27/muc/03-ban-do.md#bàn-cờ-prop2-8). Đã thử [lư hương](../../2026-12-27/muc/03-ban-do.md#lư-hương-prop2-9). Đã so [trống](../../2026-12-27/muc/03-ban-do.md#trống-prop2-11), [lầu chuông](../../2026-12-27/muc/03-ban-do.md#lầu-chuông-prop2-12) và [độ sáng 12 đạo cụ](../../2026-12-27/muc/03-ban-do.md#độ-sáng-12-đạo-cụ). [Đã so đế mười đạo cụ](../../2026-12-27/muc/03-ban-do.md#so-đế-mười-đạo-cụ). Còn 20 mã từ `prop3-5`, bỏ qua `prop4-13`. Dùng `assets/imagegen/hieu-ung/ban-do-1/props/ma.tsv`, `kiem-de/mau/`, `kiem-de/kich-thuoc.tsv` và ảnh muse cùng mã. Lưu riêng dưới `props/<mã>/`. Giữ lựa chọn từng nền, guồng nước và mép hồ theo [bản 107](../lich-su/107-codex-buoc-dap-v4.md#điểm-tiếp-tục). Đã [so màu đế 18 ảnh](../../2026-12-27/muc/03-ban-do.md#so-màu-ở-đế-18-ảnh). Đã [so 12 đạo cụ chung nền](../../2026-12-27/muc/03-ban-do.md#thử-12-đạo-cụ-trên-hai-nền). Còn thử đế trên nền thật, kiểm va chạm trong game, các lớp cảnh, trang bị, vật phẩm và giao diện [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57).

## Kiểm thử

Đã kiểm ba luồng song song. Xem ảnh, số đo, prompt thực tế và các lỗi còn lại ở cuối mục 1–3. Chưa chạy game, chưa duyệt. Khi đủ mười mục giao Claude kiểm cùng art-director và technical-artist như [bản 83](../../2026-12-27/lich-su/83-claude-sua-quai-5-nam-4.md).

## Không được ghi đè

Mọi bản thử cũ, `assets/muse/`, bộ V3, atlas và gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Không tạo issue game.
