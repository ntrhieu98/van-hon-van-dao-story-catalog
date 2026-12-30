# Sửa đợt 1, rồi vẽ ba làng và sáu hệ vũ khí · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao trước](347-kiem-ria-va-dot-1.md). Hình tĩnh gần xong. Phần còn yếu là chuyển động của ba tuyệt kỹ.

| Phần | Kết quả |
|---|---|
| Làng Sương Khẩu | **Đạt.** Hết khung nhòe, mái lò rèn và cành đào liền nét. Ba làng còn lại được vẽ tiếp |
| Map Cầu đá | Ba món cũ **đạt**. Còn một cọc giữa nhánh đường phía bắc, xem [việc 1](#1-sửa-nhỏ-bằng-script) |
| Nữ khi chạy | **Đạt** ở cỡ trong game và ở 180 px. Phóng 6 lần còn một gợn nhỏ ở `chay-0`, không sửa nữa |
| Chibi | Thợ rèn, Ách, Vệ Tuyết, Mạnh Kình **đạt**. Còn chỗ nhỏ ở ngư phủ, thương nhân, Sa Hạt |
| N2 nhịp thở | **Đạt**, chờ chủ dự án chọn |
| Màn dọc | Quyền, Cung **đạt**. Kiếm **chưa** |
| Bách Mạch, ảnh tĩnh | Ba người, vòng, hướng kim **đạt**. Rễ nối **chưa** |
| Đao, chuyển động | Gần đạt, còn ba chỗ |
| Quyền, chuyển động | **Chưa đạt** cú đấm |
| Thương, chuyển động | **Chưa đạt**, dựng lại phần rồng và nền |

## Thứ tự

| Nhóm | Việc | Ai làm | Nơi lưu |
|---:|---|---|---|
| 1 | [Sửa nhỏ](#1-sửa-nhỏ-bằng-script), [Kiếm dọc](#2-kiếm-màn-dọc-110), [rễ Bách Mạch](#3-rễ-bách-mạch-110) | Phiên chính | Ghi ở từng mục |
| 2 | [Chuyển động Đao, Quyền, Thương](#4-chuyển-động-ba-chiêu-110) | Ba `ve_hinh`, mỗi agent một chiêu | `assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-9/` |
| 3 | [D: Chiêu Kinh, Thiên Phong Sơn, Huyết Nham Hiệp](../viec-sau-duyet.md#việc-d-vẽ-nét-phần-ngoài-của-bốn-làng-56), ghép theo cách đã sửa ở Sương Khẩu | Phiên chính, từng làng một | `assets/imagegen/hieu-ung/ban-thu/30-lang-net-2/<làng>/` |
| 3 | [A2 thân sáu hệ](../viec-sau-duyet.md#a2-sáu-hệ-còn-lại), rồi [L](../do-hoa-con-thieu.md#l-hiệu-ứng-trúng-đòn-và-lên-cấp-58) và [M](../do-hoa-con-thieu.md#m-icon-còn-thiếu-57-10) | `ve_hinh` | `b7-<hệ>-1/`. L và M theo mục của nó |

Xong nhóm 1 và 2 thì giao Claude kiểm. Nhóm 3 còn sức mới làm, làm được phần nào giao phần đó. Chưa làm chuyển động Cung, Quạt, Bút: chờ đợt 1 đạt. Trượng chờ rễ Bách Mạch đạt.

## 1. Sửa nhỏ, bằng script

**Map, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111).** Lưu `30-map-mau-5/`, chép từ `30-map-mau-4/`. Cọc `vat3` ở (2140, 455) đứng trên mặt đường lên cổng bắc. Phép đo cũ chỉ tính đường chạy của GIF nên bỏ sót nhánh này. Dời sang tuyết mép trái, quanh (2050, 455).

- [ ] Script đo khoảng cách tới **mọi nhánh đường đã vẽ**, không chỉ đường chạy của GIF. Không cọc nào có chân trên mặt đường. Nộp lại `toan.jpg` và ảnh cắt 400 px quanh cọc.

**Chibi, [#106](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/106).** Lưu `chibi-30-7/roi/`, hình khác chép nguyên từ `chibi-30-6/roi/`.

| Hình | Còn sai | Sửa |
|---|---|---|
| `npc-ngu-phu` | Vệt xám dọc rời cạnh mũi giày trái (x 73–79, y 510–535), do bước nở viền cá ăn sang giày | Chỉ nở viền trong ô của cá, trả vùng giày về như `chibi-30-5`. Viền cá mỏng lại còn bằng viền ống quần, mép gọn |
| `npc-thuong-nhan` | Mép phải nắm tay (x 85–93, y 226–236) còn ba bậc thang, chỗ nối với ngón dưới bị gãy | Vẽ ở cỡ 8 lần: tô da kín tới giữa nét, rồi một nét cong liền từ gốc ngón cái tới ngón áp út, thu nhỏ một lần |
| `quai-sa-hat` | Chấm đen dẹt dưới đầu chân sau (1003, 497) | Xóa như bốn đầu chân đã sửa |

Đây là lần sửa thứ ba của nắm tay thương nhân. Vẫn hỏng thì ghi rõ để giao chủ dự án quyết.

- [ ] Ảnh trước và sau, phóng 6 lần, nền sáng và tối. Ngoài ba vùng trên, hiệu ảnh bằng 0.

## 2. Kiếm, màn dọc, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Lưu `30-tuyet-ky-9/`. [Ảnh hiện tại](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-8/co/kiem2-390-0.jpg) · [ảnh ngang đã duyệt hướng](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-8/dinh-kiem.jpg).

Câu 7, 10: mũi kiếm dừng lơ lửng cạnh vai người chơi, chưa chạm đất. Vết nứt lam và cột sáng của bản ngang cũng mất, nên kiếm nhìn như treo trên nền trống. Sửa bằng script: dời kiếm sang phải, vào khoảng giữa người và boss, mũi cắm xuống đất ngay sát mép trước vòng đỏ. Thiếu chỗ thì dời boss cùng vòng đỏ sang phải tối đa 50 px. Thêm lại lớp nứt lam tỏa từ mũi kiếm và cột sáng mờ sau kiếm, nằm dưới chân người.

- [ ] Hai hướng. Mũi kiếm, tâm vết nứt và mặt đất trùng nhau. Không che mặt người, mặt boss. Không thêm lại 12 kiếm nhỏ.

## 3. Rễ Bách Mạch, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Lưu `30-tuyet-ky-9/truong/`. Câu 6: rễ bị script uốn nên kéo giãn thành vệt trắng răng cưa, nặng nhất ở [màn dọc](../../../assets/imagegen/hieu-ung/ban-thu/30-tuyet-ky-8/truong/an-390-0.png), ngay dưới vòng của nam áo đỏ. Bỏ cách uốn. Dùng ImageGen vẽ hai nhánh riêng, sau đó chỉ xoay, lật và đổi cỡ đều hai chiều. Ảnh 1 là `30-tuyet-ky-8/truong/sen.png`:

```text
Image 1 = material, color and line reference only: translucent jade with thin bright gold-green veins. Do not redraw the lotus.
Draw exactly 2 separate jade root branches on one canvas, wide empty gap between them, each lying horizontally, thick end at the LEFT, tapering smoothly to a fine tip at the RIGHT.
Branch 1: long, one gentle S-curve, two or three small side rootlets. Branch 2: about half as long, one simple arc, one small side rootlet.
Same material as image 1, one continuous bright vein running through the whole length of each branch, smooth clean edges. Isolated objects, fully transparent background, nothing cropped. No people, circle, ground, needles, sparkles, shadow or text.
```

Gốc rễ giấu dưới cánh sen, ngọn chạm mép vòng của từng người. Trên màn dọc, kim đang lẫn vào cánh sen: thêm viền sáng mảnh màu ngọc nhạt để thấy mũi kim.

- [ ] Phóng 3 lần chỗ nối ở cả hai màn hình: không răng cưa, không vệt kéo giãn, không đầu cụt. Giữ nguyên người, sen, vòng và số hồi máu.

## 4. Chuyển động ba chiêu, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Chép từ `30-tuyet-ky-8/<chiêu>/` sang `30-tuyet-ky-9/<chiêu>/`. Đều sửa bằng script với lớp hình sẵn có. Giữ mốc thời gian đang có: nín 1.250–1.400 ms, đứng hình 90 ms, tổng 2.600 ms. [Tiêu chí P2](../viec-sau-duyet.md#p2-chuyển-động) và [luật dàn dựng](332-tuyet-ky-wow.md#luật-dàn-dựng-chung) vẫn áp dụng. Số khung dưới đây đếm từ 0.

| Chiêu | Câu | Còn sai | Sửa |
|---|---|---|---|
| Đao | 3, 8 | Khung 10–17: đáy trăng bị cắt bằng một đường ngang thẳng, thấy rõ ở cả hai màn hình | Che đường cắt bằng dải lửa máu lượn sóng, lấy từ `trang-goc.png`, đứng yên ở chân trời khi trăng dâng qua |
| Đao | 10 | Khung 30–38: không thấy máu chảy ngược về lưỡi đao | Ba đến năm dải máu thuôn, đi từ khe trăng tới lưỡi đao trong 1.900–2.300 ms. Lưỡi đao sáng dần khi máu tới |
| Đao | 11 | Lúc chạm mất lưỡi sáng trong khe trăng của ảnh đã duyệt hướng | Hiện lại lưỡi sáng ở khung 22 và 23, tắt trong 150 ms |
| Quyền | 3 | Khung 25: thần tướng đã duỗi thẳng tay và nắm đấm đã chạm boss **trước** nhịp nín. Tới 1.400 ms cả cánh tay chỉ trượt thêm một đoạn, không có lực | Trong 1.050–1.250 ms, kéo nắm đấm và cẳng tay phải về sát vai, hở boss ít nhất 80 px ở khung 640. Giữ thế đó khi nín. Từ 1.400 ms đấm ra hết tầm trong hai khung, chạm cùng lúc với tay người |
| Quyền | 8 | Khung 12–18: đáy các mảnh đá bị cắt ngang thẳng | Đặt lớp đất nứt, dùng `ho-lom.png`, che chỗ đá trồi lên |
| Quyền | 11 | Màn dọc: lúc đánh nền xám, ảnh đã duyệt hướng ngả nâu hổ phách | Dùng cùng lớp màu với `co/quyen-390-0.jpg` |
| Thương | 11 | Nền không tối đi ở mọi khung, nên chiêu chìm và nhạt | Tối còn 30–40% trong 0–450 ms, ngả tím, sáng lại ở 1.900–2.600 ms như Đao và Quyền. Trả lại viền sáng tím quanh người |
| Thương | 3, 7 | Khung 10–25: rồng nhỏ xíu trườn từ mép trái, rồi phình to gấp mấy lần trong đúng một khung lúc chạm | Rồng giữ cỡ đỉnh ngay từ đầu, đổi cỡ tối đa 15%. Bay theo đường cong: vào từ góc dưới trái, vòng lên sát mép trên, dừng trên đầu người khi nín, rồi bổ xuống boss. Lần lượt dùng `rong-1` đến `rong-5`, thân xoay theo hướng bay |
| Thương | 4, 7 | Khung 20–25: đầu rồng đè lên đầu và mặt người | Rồng nằm sau người ở mọi khung, đầu rồng cách mặt người ít nhất 20 px |
| Thương | 3 | Màn dọc: từ 800 ms mũi thương đã nằm trong người boss, trước cú đâm 600 ms | Lùi người hoặc rút thương về, mũi cách boss ít nhất 15 px tới 1.400 ms |
| Thương | 7 | Màn dọc: khung 26 rồng mảnh, không thấy đầu há miệng, khác hẳn ảnh đã duyệt hướng | Khung chạm phải trùng `co/thuong-390-0.jpg`: đầu rồng to, há miệng ngay trên mũi thương |

- [ ] Mỗi chiêu nộp đủ GIF ngang tốc độ thật, ngang chậm ¼, dọc tốc độ thật, và ảnh năm nhịp hai hướng.
- [ ] Mỗi chiêu thêm một ảnh đặt khung chạm cạnh ảnh đã duyệt hướng, cả ngang và dọc.
- [ ] Tự xem các khung 600–1.250 ms: không đường cắt thẳng, vật chính không đổi cỡ đột ngột.

## Chủ dự án quyết

Không chặn nhóm 1 đến 3. Trả lời được bằng một câu, ví dụ "thở mới, duyệt map Cầu đá".

1. **Nhịp thở của nam B7:** bên trái là bản cũ, bên phải là bản mới, cả hông và gối cùng thở. [GIF 180 px](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhip-1/tho-180-0-1.gif) · [GIF cỡ trong game](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhip-1/tho-90-0-1.gif). Claude đề xuất bản mới.
2. **Map mẫu Cầu đá:** [toàn cảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-4/toan.jpg) · [GIF chạy qua cầu](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-4/di.gif). Claude đề xuất duyệt để vẽ phần còn lại của bãi săn. Chỉ còn một cọc mốc đang được dời khỏi mặt đường. Duyệt xong, Claude mới xin sửa tọa độ Giếng và Hang ở [game #388](https://github.com/giathanh/van-hon-van-dao/issues/388).

## Claude đã kiểm gì

- Map: toàn cảnh, sáu người trên cầu, tám vùng cắt ở cỡ thật, chín khung GIF.
- Làng: bốn cặp trước và sau ở cỡ thật. Kết quả 16 mốc và 12 thoại lấy từ tệp kiểm của Codex, không chạy lại.
- Nữ: tay áo 6 lần, sáu khung ở 180 px, 12 khung GIF hướng phải.
- Chibi: hai subagent soi bảy hình đã sửa, phiên chính mở lại từng hình bị báo.
- N2: năm dáng phóng to, khung GIF hướng phải ở 180 px. Tay cầm kiếm nhích lên khoảng 2 px ở dáng 3 rồi mới hạ, chấp nhận được.
- Ba chiêu: bảng khung theo thời gian của cả sáu GIF, tức ngang và dọc, rồi so khung chạm với ảnh đã duyệt hướng.
- **Chưa kiểm:** xem GIF chạy liên tục ở tốc độ thật vì chỉ xem từng khung, clip `di.mp4` của làng, chạy trong game chính, câu 9 thay đồ.

## Không được ghi đè

`30-map-mau-3/`, `30-map-mau-4/`, `30-lang-net-1/`, `30-lang-net-2/suong-khau/`, `30-icon-3/`, `30-tuyet-ky-1/` đến `30-tuyet-ky-8/`, `b7-nu-5/`, `b7-nu-6/`, `chibi-30-5/`, `chibi-30-6/`, `b7-nhip-1/`, `b7-vu-khi-story-3/`, `b7-nhan-vat-4/`, `b7-dao-2/` và [danh sách bản 344](344-sua-map-chibi-icon-ve-lang.md#không-được-ghi-đè). Chưa có lệnh "merge V4": không thay bộ đang dùng, không ship hình, không ghi duyệt. Các việc chờ khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
