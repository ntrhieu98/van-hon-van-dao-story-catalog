# Dựng ba tuyệt kỹ bản 15, rồi vẽ nền bãi săn · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [bản giao trước](./359-kiem-tuyet-ky-14.md), [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110).

| Phần | Kết quả |
|---|---|
| Bách Mạch 14 | **Đạt.** Da và trượng đúng màu. Bản 14 là bản chính |
| Quạt 14 | Mép trăng **đạt**, không phải sửa nữa. Sóng vỡ **chưa đạt** |
| Cung 14 | Đầu cháy của tên và vệt đất **đạt**. Cánh cung tan **chưa đạt** |
| Thương 14 | Rồng tan, nền quanh đầu người, gốc sáng ở mũi thương **đạt**. Nét mực sau người lúc đứt **chưa đạt** |

## Thứ tự

| Nhóm | Việc | Ai làm | Nơi lưu, dưới `assets/imagegen/hieu-ung/ban-thu/` |
|---:|---|---|---|
| 1 | [Dựng bản 15 bằng bản vá có sẵn](#1-dựng-bản-15-chỉ-script-110) | Phiên chính, chỉ script | `30-tuyet-ky-15/` |
| 2 | [Nền bãi săn, 31 mảnh](#2-nền-bãi-săn-111) | Phiên chính, vì ô sau cắt từ ô trước | `30-map-san-1/` |
| 3 | D, A2 với nhịp thở mới, L, M, E theo [nhóm 3 của bản 354](./354-sua-quyen-ve-cung-quat.md#thứ-tự) | Như bản 354 | Như bản 354 |

Nhóm 1 ngắn nên làm luôn nhóm 2 trong cùng lượt, rồi giao Claude kiểm cả hai. Nhóm 3 còn sức mới làm.

## 1. Dựng bản 15, chỉ script, [#110](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/110)

Claude đã sửa bốn script trên một bản chép và dựng đủ sáu GIF tốc độ thật để thử. Các khung đã sửa nhìn đạt. Bản vá là [`sua-tuyet-ky-15.patch`](../sua-tuyet-ky-15.patch). Chạy từ gốc repo:

```sh
B=assets/imagegen/hieu-ung/ban-thu
P="$PWD/handoff/2026-12-30/sua-tuyet-ky-15.patch"
rsync -a --exclude truong --exclude '*.gif' --exclude 'mep-*' --exclude 'kiem14-*' $B/30-tuyet-ky-14/ $B/30-tuyet-ky-15/
(cd $B/30-tuyet-ky-15 && patch -p1 < "$P" && python3 dong.py cung quat thuong)
```

| Chiêu | Còn sai ở bản 14 | Bản vá đổi gì |
|---|---|---|
| Quạt, câu 3, 10, 11 | Khung 40–47 cả hai màn: bóng boss vẽ đè lên sóng nên sóng và bọt thành mảng xám tối. Ở 1.690 ms chỉ có một chấm bọt rời, nằm dưới vòng đỏ | Vẽ bóng trước, sóng sau. Sóng dừng ở mép trái boss, bọt bung ngay dưới chân boss từ 1.600 ms, rộng tới 180 px ngang và 150 px dọc, hết ở 1.930–1.970 ms |
| Quạt, câu 8 | Khung 62: mẩu hồ còn sót làm bóng chân người thành vệt đen méo | Bỏ hồ khi chỉ còn dưới 5% |
| Cung, câu 10 | Ngang 47–52, dọc 47–51: đầu lông bị cắt thẳng đứng như kéo cắt giấy, có mẩu rời hình chữ nhật. Ngang 56–60: thân cung còn một miếng chữ D cạnh trái phẳng | Mép tan tỏa theo hướng lông từ tay cầm, chỉ giữ phần dính với tay cầm, thân cung thu lại thành một vệt lửa mảnh rồi tắt |
| Thương, câu 3, 10 | Dọc 29–33, ngang 31–34: nét mực bị chẻ bằng các khe thẳng cách đều, nhìn như răng lược hoặc rèm sáo | Sợi mực uốn theo đúng thân nét cọ, dài ngắn khác nhau, đầu thuôn, hết trước 1.900 ms |

Sóng được che bóng boss trong 1.600–1.930 ms. Luật "không che quá nửa bóng boss" ở bản trước do Claude đặt, nay bỏ, vì chính nó làm sóng yếu. Vòng đỏ vẫn nằm trên.

- [ ] Đủ GIF ngang, dọc, chậm ¼, `khung.csv`, `sua.jpg` với bản 14 ở trên, bản 15 ở dưới, cho cả ba chiêu.
- [ ] Ở 1.690 và 1.770 ms, che tên chiêu vẫn thấy ngay sóng vừa vỡ dưới chân boss, cả hai màn.
- [ ] Cánh cung và nét mực không còn cạnh cắt thẳng, không còn mảnh rời hình khối.
- [ ] Các khung ngoài bảng trên giống bản 14. Khác thì ghi khung nào.
- [ ] Bản vá báo lỗi, hoặc mắt thấy chỗ nào xấu thì sửa tiếp và ghi lại số đã đổi. Không vẽ hình mới.

**Đã chấp nhận, không sửa:** một cánh hoa ở Quạt dọc quanh (151, 325) có sẵn trong hình dải lụa của trăng. Bóng trăng dưới nước có mép răng cưa bên trái. Dây lớn của Cung hiện trong một khung ở 800 ms. Vết nứt đất của Thương còn tới hết GIF, vì tuyệt kỹ cần để lại dấu.

## 2. Nền bãi săn, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

Làm lượt 1 của [G2](../viec-sau-duyet.md#g2-phần-còn-lại): chỉ mặt đất. Chưa đặt cây, địa điểm, cổng hay quái. Map 8192×5120 chia tám cột, năm hàng. Chín mảnh đã duyệt là cột 3–5, hàng 0–2, trong [`30-map-mau-7/nen/`](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-7/nen/), giáp phần mới ở **ba phía** trái, phải, dưới. Vị trí theo [`bo-cuc.json`](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-7/bo-cuc.json) của bản đó.

1. Dựng khối màu cho cả map như bước 1 của [G1](../viec-sau-duyet.md#g1-mảng-thử-30723072-làm-trước), mở rộng từ [`khoi.py`](../../../assets/imagegen/hieu-ung/ban-thu/30-map-mau-2/khoi.py), rồi dán ảnh chín mảnh đã duyệt vào đúng chỗ. Đường và sông mới nối tiếp chỗ chúng chạm mép chín mảnh.
2. Vẽ tranh tổng từ khối đó theo prompt tranh tổng của G1. Thu nhỏ xem trước: sông, đường, ba vòng màu phải đọc được rồi mới vẽ nét.
3. Vẽ nét từng ô chồng nhau, đi từ mép chín mảnh ra ngoài, ô sau cắt từ nền đã ghép. Dùng prompt vẽ nét của G1.
4. Xuất 31 mảnh 1024×1024 vào `nen/<cột>-<hàng>.png`, kèm script, khối màu và prompt đã dùng.

- [ ] Đủ 31 mảnh, đúng cỡ. Chín mảnh đã duyệt giữ nguyên từng byte.
- [ ] Phóng 100% mọi mép giữa các mảnh, nhất là ba cạnh giáp chín mảnh: không đường thẳng, không vệt nhòe, đá không bị cắt đôi, màu không nhảy.
- [ ] Ảnh toàn map thu còn 1.200 px thấy rõ sông, hai cầu, đường nối các địa điểm và ba vòng: vòng 1 sáng ấm, vòng 2 xanh thông sẫm, vòng 3 lam lạnh. Không có họa tiết lặp.
- [ ] Mỗi bãi quái còn khoảng trống ít nhất 700×500.
- [ ] Đặt cạnh `30-bai-san-2/scene/3.webp` nhìn cùng một thế giới.
- [ ] Giao `toan.jpg`, ảnh các mép ở 100%, và ba ảnh 1280×720 ở ba vòng có người cao 24% màn hình.

Chưa kịp hết 31 mảnh thì giao phần đã xong, ghi rõ còn những mảnh nào.

## Chờ chủ dự án chọn

[Bút tím hay mực](./358-sua-tuyet-ky-14.md#chờ-chủ-dự-án-chọn). Claude đề xuất **bản mực**. Chưa chọn thì chưa dựng chuyển động Bút.

## Claude đã kiểm gì

- Bản 14: hai subagent xem đủ bảng khung của Quạt, Cung, Thương. Phiên chính tự xem lại các đoạn có sửa ở cả hai màn, phóng to chỗ nghi, đọc script tìm nguyên nhân. Bách Mạch xem bốn khung nêu trong tiêu chí, trước và sau.
- Bản vá: áp sạch lên bản chép mới của các script bản 14. Dựng xong, đủ số khung, mỗi GIF 2.600 ms. Đã xem các khung vừa sửa trong GIF đã xuất.
- **Chưa kiểm:** GIF chạy liên tục ở tốc độ thật và chậm ¼, hướng trái khi chuyển động, chạy trong game, câu 9 thay đồ, clip `di.mp4` của làng.

## Không được ghi đè

`30-tuyet-ky-14/`, `30-tuyet-ky-13/`, `30-map-mau-7/`, `30-muc-3/` và [danh sách bản 356](./356-sua-cung-quat-13.md#không-được-ghi-đè). Giữ Cầu đá, hai lối ra và tọa độ đã chốt trong [bản 356](./356-sua-cung-quat-13.md#chủ-dự-án-đã-quyết). Chưa có lệnh "merge V4": không thay bộ đang dùng, không ship hình, không ghi duyệt. Các việc chờ khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
