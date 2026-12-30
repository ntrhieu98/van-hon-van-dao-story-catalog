# Ảnh mẫu để vẽ nhanh

Mở trang này trước khi vẽ hoặc viết prompt. Tìm dòng của việc cần vẽ, đính kèm đúng ba ảnh, rồi ghép [khối chung](../../../docs/prompt-imagegen.md#khối-chung) với khối của mục đó.

Dựng hoặc cập nhật ảnh, cần Python 3 và Pillow:

```sh
python3 tools/build-mau.py
```

Ảnh khung xương que trong `khung-xuong/` có trên Git. Các ảnh còn lại được chép từ nơi khác và không đưa lên Git. [nguon.csv](nguon.csv) ghi ảnh lấy từ đâu và đã duyệt chưa. Có bản mới đạt thì sửa đường dẫn ở đó rồi chạy lại, tên ảnh ở đây giữ nguyên.

## Cần vẽ gì, đính kèm ảnh nào

> **Từ 30/12/2026, vẽ người và trang bị theo mẫu B7 vừa duyệt.** Lấy ảnh đính kèm và prompt trong [việc sau duyệt](../../../handoff/2026-12-30/viec-sau-duyet.md), không dùng các ảnh `nhan-vat/` và `vu-khi/` ở bảng dưới vì theo tỉ lệ cũ. Khung xương vẫn dùng để xem nhịp và hướng tay.

| Cần vẽ | Ảnh 1: giữ đúng hình này | Ảnh 2: nét và màu | Ảnh 3: dáng hoặc bố cục | Khối prompt |
|---|---|---|---|---|
| Nam đi, đứng, đánh, thi pháp | Hình đứng của áo cần vẽ trong `nhan-vat/` | `nhan-vat/nam-dung-phai.png` hoặc `nam-dung-xuong.png` | Khung xương cùng động tác trong `khung-xuong/` | [Người](../../../docs/prompt-imagegen.md#người-người-chơi-đạo-ảnh-npc-dân-làng), [Chuyển động mềm](../../../docs/prompt-imagegen.md#chuyển-động-mềm) |
| Áo mới | `nhan-vat/ao-vai.png` | Áo gần phom nhất: `bach-van-bao.png`, `tu-van-bao.png` | Khung xương `dung-phai.png` | [Trang bị](../../../docs/prompt-imagegen.md#trang-bị-vũ-khí-trang-sức) |
| Vũ khí mới | Món cùng loại trong `vu-khi/bay-mon.png` | `nhan-vat/nam-dung-phai.png` | `khung-xuong/cam-*.png` của vũ khí đó, xem [Thế cầm](#thế-cầm-vũ-khí) | [Trang bị](../../../docs/prompt-imagegen.md#trang-bị-vũ-khí-trang-sức) |
| Bàn tay nắm | `vu-khi/ban-tay.png` | `nhan-vat/nam-dung-phai.png` | `vu-khi/the-cam.png` | [Sửa chỗ lỗi](../../../docs/prompt-imagegen.md#sửa-chỉ-vẽ-lại-chỗ-lỗi) |
| Chiêu | Hàng cùng hệ trong `vfx/he-*.png` | `vfx/phong-cach.jpg` | Chiêu cùng hình ở [bảng dưới](#chọn-mẫu-chiêu-theo-hình) | [Hiệu ứng](../../../docs/prompt-imagegen.md#hiệu-ứng) |
| Quái, thú | Hình đang dùng của con đó | `nhan-vat/nam-dung-phai.png`, thêm `quai/long-mem.png` nếu có lông | `quai/linh-tho.png` cho thứ tự sáu tư thế | [Thú, quái, boss](../../../docs/prompt-imagegen.md#thú-quái-boss) |
| Map, đạo cụ | `map/dao-cu.png` | `map/nen-va-dao-cu.png` | Phác bố cục nếu có | [Bản đồ](../../../docs/prompt-imagegen.md#bản-đồ-lớp-cảnh-đạo-cụ) |
| Icon | Khung 4 của chiêu trong `vfx/he-*.png` | `ui/icon-chieu.png` | | [Giao diện](../../../docs/prompt-imagegen.md#giao-diện) |

Ảnh `chờ duyệt` trong `nguon.csv` chỉ dùng để xem dáng và bố cục. Nét và màu theo ảnh `đã duyệt`.

## Khung xương

Mỗi động tác có một bảng khớp `.csv` và một ảnh `.png` dựng từ bảng đó. Ô 444 × 444, chân chạm vạch y = 430. **Cam là tay chân phải của nhân vật, xanh là bên trái**, giữ nguyên ở mọi hướng; hướng ngang phải thì cam ở gần. Vạch xanh lá là vũ khí, từ chỗ nắm tới mũi. Hướng trái thì lật gương.

| Ảnh | Khung | Nguồn | Độ tin |
|---|---:|---|---|
| `di-phai` | 8 | Nam B5 đi phải, đã duyệt | Đã chồng lên hình thật, khớp |
| `di-xuong`, `di-len` | 8 | Nam B5, chờ duyệt | Đã chồng lên hình thật, khớp |
| `chem-kiem` | 8 | Bản thử chém Kiếm, chờ kiểm | Đã chồng lên hình thật, khớp |
| `thi-phap` | 10 | Bản thử thi pháp, chờ kiểm | Đã chồng lên hình thật, khớp. Khung 0, 6, 9 thiếu tay trái vì bị thân che |
| `dung-phai`, `dung-xuong` | 8 | Nhịp thở của nam đã duyệt | Dựng lại từ số đo cũ, chưa chồng lên hình |
| `danh-tay`, `trung-don`, `guc` | 6, 3, 6 | Hình que V4 cũ | Đổi cỡ từ bản cũ, chưa chồng lên hình. `guc` chỉ có một bên tay chân |
| `ngoi-thien` | 4 | Ảnh ngồi thiền đã duyệt | Ước lượng bằng mắt |
| `don-*` | 3 hướng × 6 | [Ra đòn](#ra-đòn-và-vận-công) | Script tính, chưa có hình thật để so. `.gif` cùng tên chạy đúng nhịp |
| `van-cong` | 8 vũ khí × 3 hướng | [Vận công](#ra-đòn-và-vận-công) | Script tính, chưa có hình thật để so |
| `cam-*` | 6 góc | [Thế cầm vũ khí](#thế-cầm-vũ-khí) | Sáu món đã chồng lên sheet. Bút đã đối chiếu tay, hướng, chỗ nắm với ảnh mẫu. Quyền và góc sau chưa có hình thật để so |

Sai một khớp thì sửa số trong `.csv` rồi chạy lại. Kiểm bảng với bộ khung vừa vẽ. Khung đi, đứng cỡ 444 × 444; khung đánh dùng ô rộng hơn thì bảng phải ghi theo tọa độ của ô rộng đó:

```sh
python3 tools/build-mau.py overlay assets/imagegen/mau/khung-xuong/di-phai.csv kiem.png KHUNG_0.png KHUNG_1.png ...
```

Động tác mới: chép một bảng gần giống, sửa số, chạy lại, xem ảnh rồi mới giao vẽ.

## Thế cầm vũ khí

Chủ dự án chốt ngày 29/12/2026 theo đề xuất. Chín ảnh `khung-xuong/cam-*.png`, tám vũ khí và thêm thế Đao hạ thấp, mỗi ảnh sáu góc nhìn: trái, chéo trái, trước, chéo phải, phải, sau. Xem cả tám trong `the-cam/tam-he.png`.

Mỗi vũ khí chỉ có **một dáng 3D** trong [the-cam-3d.csv](the-cam-3d.csv), script chiếu ra sáu góc. Nhờ vậy tay cầm, chỗ nắm và độ dài không đổi khi quay người, và phần ở xa tự nằm dưới phần ở gần. Muốn đổi thế thì sửa một dòng ở đó rồi chạy lại; không sửa `cam-*.csv` vì sẽ bị ghi đè. Trục tính bằng px trong ô 444: `r` sang phải nhân vật, `f` ra trước mặt, `u` lên cao từ mặt đất. Người cao khoảng 400.

| Vũ khí | Tay cầm | Chỗ nắm | Hướng vũ khí | Dài, theo chiều cao người | Nguồn |
|---|---|---|---|---:|---|
| `kiem` | Phải, buông thấp | Chuôi | Mũi chúc xuống, ra trước, hơi ra ngoài | 0,69 | Sheet chủ dự án |
| `dao`: đứng nghỉ | Phải, ngang vai | Chuôi | Sống đao tựa vai phải, lưỡi vểnh ra sau lưng | 0,68 | Sheet chủ dự án |
| `dao-ha`: đi và đánh | Phải, buông thấp | Chuôi | Mũi chúc ra trước, cạnh sắc quay xuống đất | 0,68 | Đã đối chiếu với Đao của Áo vải B6 |
| `thuong` | Phải, ngang eo | 55% tính từ chuôi | Dựng gần thẳng đứng, chuôi chạm đất | 1,12 | Sheet chủ dự án |
| `truong` | Phải, ngang eo; tay trái bắt kiếm chỉ trước ngực | 58% tính từ chuôi | Dựng gần thẳng đứng, chuôi chạm đất | 1,08 | Sheet chủ dự án |
| `cung` | **Trái**, buông thấp; tay phải để trống rút tên | Đúng giữa | Chéo trước đùi, đầu trên ra trước | 0,6 | Dáng theo sheet, độ dài theo B6 |
| `quat` | Phải, trước ngực | Ngay chốt | Mặt quạt xòe lên, gần trục giữa thân | Nan 0,18 | Sheet chủ dự án |
| `but` | Phải, buông thấp | Giữa cán | Ngòi chúc xuống ra trước, đuôi vểnh sau tay | 0,69 | Claude bổ sung theo ảnh mẫu Bút đã chốt |
| `quyen` | Hai tay không | | Thủ thế: tay trái trước ngực, tay phải ở hông, chân trái bước lên, gối chùng | | Claude bổ sung |

Góc sau lưng của cả chín thế do script tính, sheet không có.

**Thứ tự lớp nhìn ngang phải:** tay phải ở gần, ta thấy mu bàn tay, nên chuôi nằm sau cẳng tay: thân → vũ khí → bàn tay nắm → cánh tay. Vòng bạc nằm trên cổ tay. Khi đi, tay ra trước thì mũi Kiếm chúc thêm theo sức nặng (47° lên 58°), không vểnh lên.

**Vẽ góc nào:** game dùng `truoc`, `phai`, `sau`; hướng trái lật gương từ `phai`. Góc chéo chỉ dùng cho màn chọn nhân vật và bảng trang bị. Vẽ góc chéo thì chọn bên thấy rõ vũ khí: `34-trai` cho Kiếm, Đao, Thương, Trượng; `34-phai` cho Cung, Quạt, Bút. Bên còn lại vũ khí bị ngắn đi hoặc che mặt.

**Lỗi trong sheet gốc, không vẽ theo:**

- Góc chéo chỉ quay đầu, ngực vẫn thẳng ra trước. Ngực, hông và chân phải quay cùng đầu.
- Cung, góc trái: tay gần để trống còn cung nằm sau người. Tay gần là tay trái nên phải đang cầm cung.
- Kiếm, góc trước: giáp vai và đai khác bốn góc kia, mất ngọc bội.
- Cung, góc trước và chéo trái: tà áo khác các góc còn lại.

Dáng đánh, đứng nghỉ và các lỗi cần tránh: [review gói tư thế và animation](../../../handoff/2026-12-29/review-goi-tu-the-animation.md).

Chỉ lấy dáng từ sheet. Mặt, áo, nét và hình vũ khí theo bộ của dự án. Sheet nằm trong `the-cam/*.jpg` trên máy chủ dự án, không đưa lên Git; thiếu thì dùng `cam-*.png` là đủ.

## Ra đòn và vận công

Mỗi vũ khí có `khung-xuong/don-*.png`: ba hàng là phải, trước, sau; sáu cột là sáu khung. Tệp `.gif` cùng tên chạy hướng phải đúng nhịp. `van-cong.png` có một dáng vận công cho mỗi vũ khí, đọc được khi chưa có hiệu ứng.

| Khung | Pha | Phải thấy |
|---:|---|---|
| 0, 1 | Lấy đà | Hông lùi, người xoay, vũ khí kéo ra sau |
| 2 | Ra đòn, trúng ở khung này | Chân trước bước lên, hông dồn tới, vũ khí vươn hết tầm |
| 3, 4 | Thu | Hai chân giữ nguyên chỗ, người kéo về |
| 5 | Về thế cầm | Chân trước rút về. Khung sau là hình đứng cầm vũ khí |

Tổng 420 ms, để vừa hồi chiêu đòn thường 450 ms của game. Thời lượng từng khung ở cột `ms` của `don-*.csv`.

| Vũ khí | Lấy đà / ra đòn / thu, ms | Đòn | Vận công |
|---|---|---|---|
| `kiem` | 100 / 85 / 235 | Từ sau vai chém tới trước, bước chân phải | Kiếm dựng trước ngực, tay trái kiếm chỉ |
| `dao` | 150 / 75 / 195 | Nâng quá đầu, bổ xuống bằng hai tay | Hai tay chống đao trước mặt, tấn rộng |
| `thuong` | 105 / 85 / 230 | Đâm thẳng hai tay: tay phải đẩy ở chuôi, tay trái dẫn ở giữa cán | Thương chếch sau lưng, tay trái đẩy ra trước |
| `truong` | 170 / 85 / 165 | Kéo ra sau hông rồi quật tới bằng hai tay | Trượng cắm trước người, tay trái giơ ngang |
| `cung` | 170 / 40 / 210 | Kéo tới tai rồi thả, hai chân không rời chỗ | Ngả người, cung chĩa lên trời |
| `quat` | 85 / 125 / 210 | Từ ngang tai quạt tới trước | Quạt giơ trên đầu |
| `but` | 110 / 85 / 225 | Từ sau hông hất ngòi lên trước | Ngòi chúc ra trước, tay trái kết ấn |
| `quyen` | 100 / 85 / 235 | Đấm thẳng tay phải, tay trái kéo về hông | Trung bình tấn, hai tay ở hông |

Nhịp của Bút và Quyền do Claude thêm, vì gói tham khảo không có. Cả bảng chưa thử trong game.

- **Chân trụ đứng yên từ khung 1 đến 4.** Chân trụ là chân trái; riêng Thương là chân phải, Cung cả hai chân.
- **Chiều dài vũ khí không đổi.** Tay phải của Thương trượt từ giữa cán về chuôi trong lúc lấy đà, rồi giữ nguyên ở đó tới khi thu xong. Đây là chỗ duy nhất điểm nắm được đổi.
- **Ô rộng hơn 444** để mũi vũ khí không bị cắt. Tâm người vẫn ở giữa ô, mặt đất vẫn ở y = 430 tính từ đỉnh ô gốc.
- Hướng trước và sau, vũ khí ngắn lại vì chĩa về phía mắt nhìn. Vẽ theo đúng độ ngắn đó.
- `chem-kiem` là bản thử chém tám khung cũ. Đòn thường mới theo `don-kiem`.

Muốn đổi dáng thì sửa một dòng trong [don-danh-3d.csv](don-danh-3d.csv) rồi chạy lại. Chỉ cần ghi hông, độ cúi, độ xoay, hai lòng bàn tay, hai bàn chân và hướng vũ khí; [dang3d.py](../../../tools/dang3d.py) tự tính gối, khuỷu và các khung giữa. Đặt tay hoặc chân quá tầm với thì script dừng và báo đúng chỗ. Nhịp sửa ở `TIMING` trong tệp đó.

## Chọn mẫu chiêu theo hình

Mỗi ảnh `vfx/he-*.png` có năm hàng là năm chiêu theo thứ tự trong bảng, tám cột là tám khung: tụ 0–1, ra đòn 2–3, chạm 4–5, tan 6–7.

| Hệ | Hàng 1 | Hàng 2 | Hàng 3 | Hàng 4 | Hàng 5 |
|---|---|---|---|---|---|
| `kiem` | Lưu Vân Thứ | Phong Hồi | Tật Phong Hoàn | Thanh Phong Bất Tuyệt | Thập Tam Kiếm Ảnh |
| `dao` | Bán Nguyệt | Cuồng Lang Đột | Sa Bạo Trảm | Huyết Nham Luyện Thể | Huyết Nguyệt Đương Không |
| `truong` | Lạc Diệp | Xuyên Huyệt | Thanh Vụ | Hồi Xuân Liên Châm | Bách Mạch Quy Nguyên |
| `quyen` | Sơn Hoành | Nham Tiết | Sơn Băng | Định Căn | Thất Thủ Quy Nhất |
| `cung` | Linh Tiễn | Truy Hồn Tiễn | Vạn Tiễn Tề Phát | Phong Hành Thuật | Xuyên Vân Thần Tiễn |
| `quat` | Loạn Huyền | Đoạn Huyền | Khấp Huyết Điệu | Lưu Thủy | Vọng Nguyệt |
| `thuong` | Phá Giáp Thứ | Hồi Mã Thương | Tuyết Lạc Liên Thứ | Thiết Bích Trận | Phá Quân Nhất Kích |
| `but` | Tinh La | Thiên La Võng | Tử Môn | Hưu Môn | Bát Môn Kim Tỏa |

| Hình cần vẽ | Xem mẫu |
|---|---|
| Đạn, đâm thẳng | `cung` 1, `thuong` 1, `kiem` 2 |
| Vệt chém cong | `dao` 1, `quat` 2, `thuong` 2 |
| Đầu thú lao tới | `dao` 2, `thuong` 5 |
| Vòng quanh người, rỗng giữa | `kiem` 3, `kiem` 5, `dao` 3, `truong` 4 |
| Trồi lên từ đất | `quyen` 2, `quyen` 3 |
| Khiên, tường hai bên | `dao` 4, `thuong` 4, `quyen` 5 |
| Mưa đạn từ trên | `cung` 3 |
| Trói, trận pháp | `but` 2, `but` 5 |
| Mặt nước, vòng sát đất | `quat` 5, `cung` 4 |

Các hình này đã duyệt về dáng và nhịp. Đốm sao trắng trên đó là kiểu cũ: chiêu mới theo [phong cách VFX đã chốt](../../../handoff/2026-12-29/chot-phong-cach-vfx.md), không thêm sao trắng.

## Màu

Theo [bảng màu tông lạnh](bang-mau.md#đã-chốt), chủ dự án chốt ngày 29/12/2026, cùng [bảng màu V4](../../../docs/nhan-vat-v4.md#tạo-hình-và-màu).
