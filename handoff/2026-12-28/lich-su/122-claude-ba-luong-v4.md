# Tiếp tục V4 sau ghép mặt nữ, so hai cặp đầu ngửa và thử lư hương · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Hạn mức gần nhất 7%. Kiểm lại trước khi chia việc. Dưới 20% làm tuần tự. Giữ các lựa chọn của [bản 118](118-codex-thung-go-v4.md), gồm hurt-0 nam lần 3 và Thủ Đài lần 5. Chưa duyệt hình.

- A · **Nam đứng yên và thi pháp mềm hơn trước**, [#62](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/62), bước 1 và 2. Mẫu này là chuẩn chuyển động cho nữ, Đạo Ảnh và NPC, nên tạm dừng bộ nữ. Các lỗi màu, tay, đầu của nam đi trong bảng dưới vẫn sửa. Việc nữ lần 6 ghi ở [bản 121](121-claude-dong-bo-mau-v4.md).
- B · **Đổi nét và màu trước**, theo [bảng trong mục 2](../../2026-12-27/muc/02-quai.md#đổi-nét-và-màu--làm-trước-mọi-việc-khác-của-mục-này). Bắt đầu bằng Cuồng Lang `mob4-desert-2`. Mọi việc sửa dáng, mõm, đầu của Cửu Đầu Mãng và các con quá ngưỡng dời đến sau khi đổi nét; chi tiết cũ ở [bản 120](120-codex-lu-huong-v4.md).
- C · **Rồng cưỡi trước**, [#63](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/63): 12 khung di chuyển, thân duỗi dài, uốn lượn từ đầu về đuôi. Đạt rồi mới làm ba con còn lại, sau đó quay lại đạo cụ và lư hương theo [bản 121](121-claude-dong-bo-mau-v4.md).

Chủ dự án dặn: studio gom một loạt để Codex vẽ một lượt rồi kiểm; "thiết lập prompt chuẩn để cho codex imagegen nó vẽ mà không mắc những lỗi nữa", "phân cho handoff xử lý từng mục". Các mốc chờ duyệt giữa chừng không chặn việc vẽ bản thử. Đưa hình vào dùng vẫn cần chủ dự án duyệt.

**Chủ dự án chốt 28/12/2026:** quái vẽ mềm, nét mảnh theo nhân vật nam, "cần đồng bộ nhất quán màu vẽ". Áp dụng cho cả ba luồng theo [luật đồng bộ nét và màu](../../../docs/nhan-vat-v4.md#đồng-bộ-nét-và-màu-toàn-bộ-v4). Khối chung của prompt đã đổi, đừng dùng lại prompt cũ. Hình người và quái mới phải qua [script đo](../do-net-mau.py). Luồng C đặt đạo cụ đã vẽ cạnh nam, ghi mã nào viền đen dày hoặc quá rực rồi sửa cùng kiểu.

**Chủ dự án nhắc thêm 28/12/2026:** "animation với nhân vật chưa nhất quán còn thô cứng lúc afk và tung chiêu", tọa kỵ rồng "phải duỗi ra dài và uốn lượn". Hai việc này đi trước việc vẽ mới khác của luồng A và C. Prompt mới: "Chuyển động mềm" và "Tọa kỵ".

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


## Claude kiểm để thử trong game · làm trước khi vẽ tiếp

Claude kiểm khung tĩnh nam đi bốn hướng và ba quái đợt 1 cho [chế độ xem thử V4](https://github.com/giathanh/van-hon-van-dao/issues/287). Đủ để thử phong cách, chưa đạt để chốt. Khi hạn mức hồi, sửa theo thứ tự sau (prompt **Sửa** hoặc script), lưu bản mới:

| Việc | Lỗi |
|---|---|
| Nam hướng trái | Tóc tím ở walk-0, 1 rồi đen từ walk-2; áo walk-3..7 xám tối hơn; đầu to 4–5% ở walk-3, 4, 5, 7; tay áo hẹp hơn mẫu |
| Nam hướng lên (lan-6) | walk-2, 3, 6, 7: hai mảng tóc ngoài tím sẫm, lộ đai đỏ nâu |
| Nam hướng phải | walk-0, 1, 7 chỉ thấy một tay; đầu nhỏ 4–5% ở walk-1, 2, 5; giày tím hơn mẫu |
| Nam hướng xuống | Đế giày walk-0, 4 thành đĩa tím; giày nhấc walk-3, 7 tím hồng; đầu lắc ngang 2,6 px |
| Sa Hạt | PNG lẻ lệch cỡ (xuất cùng một tỉ lệ); windup, attack, down nét dày hơn idle, run; mẩu chân nâu sót dưới bụng |
| Cổ Lôi Giao | windup đọc như gầm, cần thu cổ lấy đà rõ hơn |

Cuồng Lang đạt về dáng, chưa đạt về nét và màu. Cả ba con đổi sang nét mềm theo luật đã chốt ở trên, rồi mới sửa các lỗi dáng trong bảng.

## Điểm tiếp tục

Chưa mục nào hoàn tất. Giữ [việc chờ duyệt](../../README.md) và [toàn bộ mốc, lỗi tồn và kết quả kiểm của các lượt trước](119-codex-kien-go-v4.md#điểm-tiếp-tục). Bản thử, prompt thực tế, tiêu chí và ảnh đối chiếu nằm ở các mục liên kết bên dưới. Khi hạn mức dưới 20% làm tuần tự.

### A · Người

[#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) và [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55). Giữ bộ nam đi trong `assets/imagegen/sheets/characters/ban-thu/v4-nam-di-4/` gồm `up/lan-5/`, `left/lan-5/`, `down/lan-4/`, `right/`. [Đối chiếu đầu 48 ô và lần 6 hướng lên](../../2026-12-27/muc/01-nhan-vat.md#đo-vùng-đầu-và-thử-ghép-hướng-lên). Kiểm lại vệt ngang tóc, 10 ô nghi lệch cỡ đầu, hướng xuống lệch ngang, chân trụ khi chuyển từ đứng sang đi. Đối chiếu 3% bằng mốc mặt trước khi chốt. [Đánh lần 6](../../2026-12-27/muc/01-nhan-vat.md#mẫu-đánh-nam-lần-6) đã sửa gáy và nhịp thu đòn. Dùng `v4-nam-danh-1/lan-6/` để so.

Đã xuất [sáu ô thi pháp](../../2026-12-27/muc/01-nhan-vat.md#nam-thi-pháp-lần-1) trong `v4-nam-phep-1/`. Dùng sheet ô 128 để kiểm lề và PNG 120 để kiểm chuyển động. Đã có [ba khung trúng đòn](../../2026-12-27/muc/01-nhan-vat.md#nam-trúng-đòn-lần-1) trong `v4-nam-trung-1/`. Đã xuất [sáu khung gục](../../2026-12-27/muc/01-nhan-vat.md#nam-gục-lần-1) trong `v4-nam-guc-1/`. Đã [đo hai mốc và thử sửa tay gục 5](../../2026-12-27/muc/01-nhan-vat.md#đo-hai-mốc-mặt-và-sửa-tay-khi-gục). [Trúng 0 lần 2](../../2026-12-27/muc/01-nhan-vat.md#trúng-0-lần-2) và [nối thi pháp](../../2026-12-27/muc/01-nhan-vat.md#nối-bước-với-thi-pháp). Giữ đế gần x 58–68 y 105. Thử tư thế thu chân sau cast-5. Kiểm lại hurt-1, 2, gục 1–5 và chân khi nối đứng. Thử tiếp gục 5 trong thư mục mới, giữ tay hướng trước, má tựa tay, cằm đủ dài. Dùng prompt và ảnh tham chiếu cuối mục 1. Tiếp bộ nữ theo kết quả mục 1, NPC, tranh và Đạo Ảnh.

### B · Quái và hiệu ứng

[#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36). Dùng [Mộng Thủy Quái lần 4](../../2026-12-27/muc/02-quai.md#mộng-thủy-quái-lần-4) và `boss4-4/kiem-neo/sau/` để kiểm. Đủ mười đầu xúc tu khi lấy đà. Đã ghép thử sáu khung với lề trên 12%, đọc đủ ba GIF. Đã [đo thêm mốc và thử căn lại](../../2026-12-27/muc/02-quai.md#đo-đầu-hai-boss-và-thử-căn-lại-mộng-thủy-quái). [Đã so hai bản gục và góc mặt Thủ Đài](../../2026-12-27/muc/02-quai.md#so-góc-thủ-đài-và-mắt-mộng-thủy-quái). Giữ thân trong `sau/`, giữ [ô gục lần 6 đã kiểm nối](../../2026-12-27/muc/02-quai.md#kiểm-nối-gục-mộng-thủy-quái-lần-6). Còn sai lệch hurt và attack trong mục 2.

Đã [sửa tay lấy đà và dây leo Thủ Đài Thạch Linh](../../2026-12-27/muc/02-quai.md#thủ-đài-thạch-linh-lần-2). Dùng `boss3-12/lan-2/windup.png`. Đã kiểm bốn khung, lấy đà trong ngưỡng theo hai mốc. Đã [khép bốn mắt và đo lại](../../2026-12-27/muc/02-quai.md#thủ-đài-thạch-linh-lần-3). Giữ hurt lần 4 và down lần 5, không co cả đầu. [Cửu Đầu Mãng lần 3](../../2026-12-27/muc/02-quai.md#cửu-đầu-mãng-lần-3) có bản hurt mới, đã [kiểm GIF](../../2026-12-27/muc/02-quai.md#kiểm-nối-cửu-đầu-mãng-lần-3), đã [thử tách sừng lần 4](../../2026-12-27/muc/02-quai.md#cửu-đầu-mãng-lần-4). Đã [đo thêm ba mốc mõm](../../2026-12-27/muc/02-quai.md#ba-mốc-mõm-cửu-đầu-mãng). Kiểm tiếp cỡ đầu và nối các dáng. Giữ [các bản từng vùng](107-codex-buoc-dap-v4.md#điểm-tiếp-tục), gồm Sa Hạt tách lại và ghi chú sự cố tái xuất lần 3. Tiếp đuôi Thanh Xà Đầm, tay cầm châu Cổ Hồn Thủ Vực, đầu Cửu Vĩ và các lỗi tồn trước khi thêm bước 3. Tham chiếu đúng mã trong `assets/muse/reference/beasts/` và nét nam đã duyệt, chọn nền theo màu từng con, lưu riêng trong `assets/imagegen/hieu-ung/quai-v4-5/<mã>/`. Sau đó [#58](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/58).

### C · Cảnh và đồ

[#56](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/56). [Đã thử bốn hòm gỗ](../../2026-12-27/muc/03-ban-do.md#bốn-hòm-gỗ-prop2-5), so 22 ô chặn. Đã căn [bàn đá và bốn ghế](../../2026-12-27/muc/03-ban-do.md#bàn-đá-prop2-7) trên hai nền bản đồ. Kiểm [bàn cờ](../../2026-12-27/muc/03-ban-do.md#bàn-cờ-prop2-8). Đã thử [lư hương](../../2026-12-27/muc/03-ban-do.md#lư-hương-prop2-9). Đã so [trống](../../2026-12-27/muc/03-ban-do.md#trống-prop2-11), [lầu chuông](../../2026-12-27/muc/03-ban-do.md#lầu-chuông-prop2-12) và [độ sáng 12 đạo cụ](../../2026-12-27/muc/03-ban-do.md#độ-sáng-12-đạo-cụ). [Đã so đế mười đạo cụ](../../2026-12-27/muc/03-ban-do.md#so-đế-mười-đạo-cụ). Còn 18 mã từ `prop3-7`, bỏ qua `prop4-13`. Dùng `assets/imagegen/hieu-ung/ban-do-1/props/ma.tsv`, `kiem-de/mau/`, `kiem-de/kich-thuoc.tsv` và ảnh muse cùng mã. Lưu riêng dưới `props/<mã>/`. Giữ lựa chọn từng nền, guồng nước và mép hồ theo [bản 107](107-codex-buoc-dap-v4.md#điểm-tiếp-tục). Đã [so màu đế 18 ảnh](../../2026-12-27/muc/03-ban-do.md#so-màu-ở-đế-18-ảnh). Đã [so 12 đạo cụ chung nền](../../2026-12-27/muc/03-ban-do.md#thử-12-đạo-cụ-trên-hai-nền). Còn thử đế trên nền thật, kiểm va chạm trong game, các lớp cảnh, trang bị, vật phẩm và giao diện [#57](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/57).

## Kiểm thử

Đã kiểm ba luồng tuần tự. Xem ảnh, số đo, prompt thực tế và các lỗi còn lại ở cuối mục 1–3. Chưa chạy game, chưa duyệt. Khi đủ mười mục giao Claude kiểm cùng art-director và technical-artist như [bản 83](../../2026-12-27/lich-su/83-claude-sua-quai-5-nam-4.md).

## Không được ghi đè

Mọi bản thử cũ, `assets/muse/`, bộ V3, atlas và gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Không tạo issue game.
