# Kiểm phác áo, cánh và bảy hệ nữ · 31/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Đây là bản thử riêng, chưa có kết luận Studio hay duyệt của chủ dự án. Tiếp tục các việc chưa kiểm ở [bản 402](../lich-su/402-kiem-rong-boss.md), không bỏ qua mẫu chỉ vì đã có thêm ảnh.

## Mở gói

Lấy từ [phiên sửa](https://app.devin.ai/sessions/5e688533c9a04a06a927729017e51b24). Giải nén vào thư mục trống, ngoài bản đang dùng.

- `Claude-phac-nu.zip`: đủ để xem. Có bảng, GIF, khung ghép, lớp dùng chung, prompt và mã dựng. `handoff.patch` là **bản cộng dồn** của lượt sửa, không áp chồng lên các patch trước.
- Muốn soi thân gốc hoặc dựng lại thì giải nén cùng chỗ `Claude-nu-nguon-1.zip` (Thương, Trượng, Cung) và `Claude-nu-nguon-2.zip` (Bút, Quạt, Đao, Quyền). PNG số đi với `.txt` cùng tên. Cột `source` chọn bản dùng, không lấy cả bản cũ lẫn bản có hậu tố `b`.
- Trong thư mục thử nữ, chạy `python3 ghep.py` rồi `python3 xem.py` với Pillow và phông DejaVu Sans. `phac.py` trong thư mục phác đọc mẫu nam từ `manh/nam.png` của gói nữ.

## Chỉ phác, chưa làm đủ bộ

Xem [bảng phác](../../../assets/imagegen/sheets/characters/ban-thu/b7-phac-ao-canh-1/so.png), [yêu cầu](../../2026-12-30/viec-sau-duyet.md#việc-f-áo-có-phom-riêng-và-cánh-biết-vỗ). Kiểm trước khi hỏi chủ dự án chọn phom.

- [ ] [#152](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/152): so áo đuôi én xanh cổ vịt với áo hiện tại, nhất là vai, eo, vạt và ủng khi tô đen ở 90 px. Phải khác phom, không chỉ khác màu. Đây là hình ý tưởng, chưa phải thân thay đồ.
- [ ] [#153](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/153): cánh hạc là PNG riêng sau lưng, xoay 13° quanh (740, 801) trên khung 1450 × 1340. `gan.png` ghép với **áo hiện tại**. Cánh xa bị tóc che một phần ở hướng phải; kiểm lại độ xòe và chốt trước khi làm ba thế vỗ.

## [#55](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/55) · [Bảy hệ nữ](../../../assets/imagegen/sheets/characters/ban-thu/b7-nu-bay-he-1/)

Theo [mẫu Nữ Kiếm](../lich-su/387-sau-duyet-v4.md#3-nữ-cầm-kiếm-mẫu--55) và [thứ tự bản 396](../lich-su/396-sua-sau-kiem-395.md#6-hai-việc-hết-bị-chặn-làm-sau-năm-việc-trên). Mở `dang.png` (nam B7, Nữ Kiếm và bảy hệ trên hai nền, có bóng đen), `so-90.png`, `so-270.png` và `chay.gif`. Trong từng hệ: `so.png` xếp 13 dáng, `tay.png` phóng vùng nắm trừ Quyền. Số ghi trên bảng là **frame**, không phải số thân gốc.

Theo góp ý của chủ dự án ngày 01/01/2027, bản thử đã tăng chiều dài Thương/Trượng khoảng 5%, Cung khoảng 8%, Quạt khoảng 8%, Đao khoảng 9%; Bút giữ chiều dài 186 px (0,69 người), tăng độ dày 10%. Thương và Trượng cũng dày hơn 10%. Quyền không có vũ khí rời. Các điểm nắm và bảng khung giữ nguyên; Claude phải soi lại tay xa, dây cung và vùng va chạm ở từng khung sau thay đổi. Đây chưa phải bản được duyệt.

Đầu và tóc dùng lại `b7-nu-9/manh`; thân vẽ liền theo váy nữ và thế nam tương ứng. Bút và Đao dùng chung sáu thân chạy Nữ Kiếm 3. Dùng Thương trơn, Quạt và Cung từ `b7-vu-khi-story-2/roi`, Trượng và Bút từ `b7-vu-khi-story-3`, Đao từ `b7-dao-2/manh`. `ghep.py` tính bảng khung trên khung 600 × 440 rồi dựng theo từng dòng đó; tóc sau thân, đầu riêng, món rời, vùng ngón tay phủ lên. Góc dương theo chiều kim đồng hồ; Cung và Quạt tính từ tư thế PNG, món dài từ trục ngang nhìn phải. Hướng trái lật cả khung.

- [x] 17 khung mỗi hệ: thở 0–4, vận công 5, chạy 6–11, ra đòn 12–16. Một thân thở đổi chiều cao từ chân. Đo đáy hai nửa thân dưới ở alpha >100: mỗi bên lệch tối đa 1 px trong năm nhịp. Điểm nắm nằm trên phần có hình, **chưa chứng minh** ngón ôm cán.
- [x] Đã giải mã 42 GIF hai hướng trên nền Sương Khẩu, kiểm số khung và thời lượng từng hình ở 1× và ¼×. `tho` 1800 ms, `chay` 500 ms, `don` gồm đứng → vận công → năm thế đánh, 1230 ms (Đao 1070 ms) ở tốc độ thật. Không có bóng đất trong PNG.
- [ ] Claude xem phát liên tục cả hai tốc độ theo [Studio](../../../AGENTS.md#studio-game-review-đồ-họa), nhất là 1–4, 6–9, 11–12. Kiểm tỉ lệ 3,3–3,7 đầu từ sọ đến cằm, độ kín váy, cổ, độ đều nét, bước 11→6, thu về 16→0 và tay ở cả hai hướng. Chưa kiểm trong game, chưa kiểm đổi trang bị, trượt chân trên đường chạy thật hoặc lớp linh khí riêng.

| Hệ | Chỗ cần soi ở cả hai hướng |
|---|---|
| Thương | 6–11: góc cán khoảng −8° đến −1°, kiểm hai tay và độ ổn định của mũi. Khung 14 phải vươn xa nhất. |
| Trượng | 8→10: cán dốc từ −22° tới −32°, kiểm có vung quá và tay xa có rời cán không. |
| Cung | 0: hạ thấp. 12–13: tay kéo sát má, dây đi gần mặt. 14: mở ngón cùng lúc tên rời dây. Kiểm viền cổ, dây và ngón ở 90 px. |
| Bút | Chiều dài 186 px trên người khoảng 270 px. So nắm giữa cán, ngòi chúc ra trước lúc chạy, đổi tay nhìn thấy ở 14→15. |
| Quạt | 0, 5–11 và 16: chốt trước ngực, mép quạt còn che miệng ở một số thế; kiểm tua dưới chốt khi xoay và độ rõ gương mặt. |
| Đao | 0 vác vai; 6–11 hạ lưỡi, mũi vểnh. Kiểm đổi góc 13→14 và nhịp bổ 80/70/40/140/90 ms. |
| Quyền | 0 và 12–13: nắm tay gần dễ lẫn với tay áo ở 90 px; 6–11 kiểm tay có vung ngược chân và đủ hai tay. |

Không đạt thì ghi hệ, hướng, khung, tiêu chí và trả Codex. Chưa trình duyệt nếu còn lỗi.

## Chuyển tiếp

Kiểm lần lượt [#149](../lich-su/399-kiem-lai-tho-ren-149.md), [#146 và hai cầu #150–151](../lich-su/400-kiem-chieu-cau.md), [tám nhân vật](../lich-su/401-kiem-story-8.md), [rồng #148 và boss #144–145](../lich-su/402-kiem-rong-boss.md). Kiểm riêng Cốt Đà #137 trước khi xét hai bản thử #136 và #140; tự kiểm trục đao chưa thay được Claude. Giữ [V5 #159](../kiem-catalog-v5.md), 66 icon chờ duyệt và [việc tồn bản 396](../lich-su/396-sua-sau-kiem-395.md#giữ-lại-cho-lượt-sau).

Giữ nguyên [các nguồn được bảo vệ](../lich-su/396-sua-sau-kiem-395.md#không-được-ghi-đè), bản Nữ Kiếm 3, đầu tóc nữ 9, mọi mẫu cũ và gói thử. Không sửa `duyet.md`, `.gitignore`, catalog sinh tự động hoặc repo game. Không đóng issue mẹ, không commit ảnh, không `ship`. Chỉ chủ dự án duyệt.
