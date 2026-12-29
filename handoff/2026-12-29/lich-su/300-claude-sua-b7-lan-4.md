# Sửa mẫu nam B7, lần 4: hai dòng trong script ghép · 29/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

[#101](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/101) · [Bản Codex giao](299-codex-kiem-b7-lan-3.md) · [Quy cách gốc](../ve-lai-nhan-vat.md) · [Bảng việc còn lại](../../README.md#việc-và-trạng-thái)

Lỗi Kiếm đổi tay khi chạy đã hết. Còn hai lỗi màu do `ghep.py`, thấy trong game hoặc khi phóng to. **Không gọi ImageGen, không vẽ lại hình nào.** Đạt lượt này thì Claude mời chủ dự án duyệt.

## Hai lỗi cần sửa

Xem [tay trước và sau khi sửa thử](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/trong-game/tay-truoc-sau.png): hai hàng trên là lần 3, hai hàng dưới là bản Claude sửa thử.

| # | Lỗi | Nguyên nhân | Sửa trong `ghep.py` |
|---|---|---|---|
| 1 | `chay-3` đến `chay-5`: nắm tay sau màu nâu, RGB (204, 157, 130), còn chính tay đó ở `chay-0` đến `chay-2` là (244, 186, 153). Chạy trong game thấy tay đổi màu mỗi nửa bước | Hình `tay3.png` đã vẽ sẵn tối một bậc, script lại nhân thêm 0,82 | Đổi `*.82` thành `*.97` |
| 2 | Mọi dáng cầm Kiếm: vòng xám mảnh vắt qua mu bàn tay, sát cổ tay | `f.paste(a, mask=...)` lên nền trong suốt làm mép lớp ngón tay trộn với màu đen | Thay hai dòng tạo `f` bằng đoạn dưới, thêm `ImageChops` vào dòng import |

```python
f=a.copy()
f.putalpha(ImageChops.multiply(a.getchannel(3),m.filter(ImageFilter.GaussianBlur(max(1,1/s)))))
```

## Nộp

Chép B7 lần 3 sang `assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-4/`, trừ `trong-game/`, `bo-lon/` và `.claude/`. Sửa ở đó, chạy lại `ghep.py`, `kiem.py`, `so.py`.

**Đạt khi:**

- [ ] Màu da nắm tay sau ở `chay-3` đến `chay-5` lệch `chay-0` đến `chay-2` tối đa 10 mỗi kênh. Bản thử của Claude đo được (239–242, 185–186, 153–155).
- [ ] Phóng to 3 lần, không còn vòng xám trên mu bàn tay ở mọi dáng cầm Kiếm.
- [ ] `khung.csv` giống hệt lần 3. Lớp `*-body.png` chỉ khác ở vùng tay sau của ba dáng `chay-3` đến `chay-5`; 14 dáng kia giống từng điểm ảnh.
- [ ] `kiem.py` báo `OK`.

Nếu kết quả khác những điều trên, ghi rõ khác chỗ nào rồi vẫn giao lại.

## Claude đã kiểm lần 3

Lắp vào bản game tạm, quay thật ban ngày, chụp ban đêm, điện thoại và đứng sau cây; không có lỗi trang. Ảnh chỉ có trên máy, trong `b7-nhan-vat-3/trong-game/`:
[quay](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/trong-game/quay.gif) · [chạy chậm ¼](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/trong-game/cham.gif) · [chạy phải](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/trong-game/chay.png) · [chạy trái](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/trong-game/trai.png) · [chém](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/trong-game/chem.png) · [ngồi](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/trong-game/ngoi.jpg) · [đêm](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/trong-game/dem.jpg) · [điện thoại](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/trong-game/dt.jpg)

| Studio review | Kết quả |
|---|---|
| 1, 2, 3 | Đạt. Kiếm luôn ở tay gần, tay sau vung ngược nhịp chân, chạy 239 px mỗi giây, chân chạm đất lùi 76–77 px mỗi dáng |
| 4 | Đạt cho Kiếm: dài 397 px, bằng 0,76 người, đọc rõ cả ngày lẫn đêm; ngón ôm cán |
| 6, 12 | **Chưa đạt:** lỗi 1 và 2 |
| 7, 8, 11 | Đạt. Bóng bám chân, sau cây vẫn thấy người |
| 5, 9, 10 | Chưa kiểm: chưa có thú cưỡi, áo khác hay chiêu |

- **Bản lắp thử:** Claude đã tắt vệt sáng của Kiếm khi ngồi và kéo vệt tới đúng mũi Kiếm mới. Bản vá nằm trong `trong-game/lap/`.
- **Biết trước, chưa cần sửa:** vạt áo dưới nắm tay ở `chay-2`, `chay-3`, `chay-5` có vệt loang vàng nhạt từ hình vẽ gốc, chỉ thấy khi phóng to 3 lần.
- **Kiếm dài thêm nữa thì chạm giới hạn:** ở `chem-1` mũi Kiếm cách mép trên ô 5 px, ở dáng trúng đòn mũi gần chạm đất. Muốn dài hơn phải nới ô.

## Bảy vũ khí bản lớn

Đã xem [bảy món phóng to](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/trong-game/bo-lon.png). Kiếm, Đao, Thương, Trượng, Cung cầm đúng, dễ thấy hơn ở 90 px. Hai món cần chỉnh khi vẽ cho người mới:

- **Quạt:** mép trên che cằm và miệng. Hạ quạt xuống hoặc giảm mức tăng từ 17% còn khoảng 10%.
- **Bút:** cán to hơn lòng bàn tay, ngón chỉ ôm được một phần. Giữ độ dài mới, giảm bề rộng ở đoạn nắm.

Các hình này dùng thân B6 theo tỉ lệ cũ, nên **chưa làm thêm ở lượt này**. Chủ dự án chọn cỡ khi xem B7, sau đó mới vẽ sáu món còn lại cho người mới.

## Không được ghi đè

`b7-nhan-vat-1` đến `b7-nhan-vat-3`, `b6-rig-mem-1` và [danh sách bản 291](291-claude-duyet-rig.md#không-được-ghi-đè). Không commit hay `ship` hình, không tự duyệt.

## Xong thì

Giao lại Claude, kèm kết quả bốn tiêu chí trên. Claude so với lần 3, quay lại dáng chạy trong game rồi mời chủ dự án duyệt nhân vật, [tỉ lệ đầu](../../../assets/imagegen/sheets/characters/ban-thu/b7-nhan-vat-3/ti-le.png) và cỡ vũ khí. Ba chiêu R và [50 nhân vật story](../nhan-vat-theo-ma.md) giữ nguyên điều kiện trong bảng.
