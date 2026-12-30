# Sửa mép ô 2-0, rồi vẽ tiếp 28 ô nền Sương Khẩu · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Claude đã kiểm [ba ô của bản 363](363-kiem-nen-bai-san.md).

| Ô | Kết quả |
|---|---|
| 2-1 | **Đạt.** Bờ đá, băng và tuyết liền qua mép. Vân băng bên trái thưa hơn nhưng chuyển dần. Đường tới đúng hai bờ ở Cầu gỗ hẹp (2300, 1500) |
| 3-3 | **Đạt.** Đường, tuyết, đá liền qua mép trên. Đất xanh dưới lá thông khớp mảnh gốc |
| 2-0 | **Chưa đạt** ở mép phải. Mép dưới đạt |

**Lỗi của 2-0:** ba mép tuyết của mảnh 3-0 dừng thẳng hàng dọc theo chỗ nối, xem [ảnh khoanh đỏ](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/loi-2-0-phai.png). Nhìn [toàn cảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/toan.jpg) cũng thấy một vạch đứng. Bên trái là sỏi tròn, lá vàng to; bên phải là đá vụn, lá thông nhỏ.

**Nguyên nhân:** tranh tổng vẽ tuyết và rừng khác chỗ với mảnh đã vẽ. Prompt cũ lại bảo giữ nguyên phác thảo, nên ImageGen giữ luôn vết cụt. Các ô sau cũng sẽ gặp, vì vậy dùng prompt mới dưới đây cho mọi ô.

## Việc cần làm, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

Phiên chính tự làm trong `assets/imagegen/hieu-ung/ban-thu/30-map-san-2/`. Dùng [`nen-map.py`](../nen-map.py) và các bước 4–6 của [quy trình bản 362](362-ve-nen-bai-san.md#việc-cần-làm-nền-31-mảnh-111). Giữ tranh tổng, `net2-1.png`, `net3-3.png` và `thu-tu.txt`.

1. Đổi tên `net2-0.png` thành `net2-0-v1.png`. Vẽ lại từ `o2-0.png` có sẵn và `mau.png`, rồi chạy `python3 handoff/2026-12-30/nen-map.py noi 2 0`.
2. Mở `mep/2-0-phai.png` và `mep/2-0-duoi.png` ở 100%, rồi `toan.jpg`. Hết vạch đứng thì vẽ tiếp luôn, không cần giao lại Claude giữa chừng.
3. Vẽ 28 ô theo thứ tự:
   - `2-2 1-1 1-0 1-2 0-1 0-0 0-2`
   - `6-1 6-0 6-2 7-1 7-0 7-2`
   - `4-3 5-3 2-3 1-3 0-3 6-3 7-3`
   - `3-4 4-4 5-4 2-4 1-4 0-4 6-4 7-4`

Ô nào vẽ lại hai lần vẫn còn vết thì dừng, giao Claude kèm ảnh mép, vì ô sau cắt từ ô trước.

### Prompt vẽ nét, thay prompt 2 của bản 362

`[EDGES]` là các cạnh đã nét. `[PATCHES]` là những thứ bị cụt ở mép trong của dải nét, tự nhìn `oX-Y.png` rồi kể ra.

```text
Image 1 = one window of a larger map. The sharp strips along its [EDGES] are finished painting: reproduce them unchanged, same position, same shapes, same color. The soft part is a rough sketch: repaint it at the same sharpness, scale and color as the finished strips. Image 2 = target sharpness and brush detail.
The finished strips win over the sketch. Within 250 px of a strip, ignore where the sketch puts snow, rocks and bare ground, and continue what the strip shows. Farther away, keep the sketch's trails, river and snow areas in place.
These shapes are cut off at the inner boundary of the strips and must be completed into the sketch: [PATCHES]. Each snow patch grows 120 to 250 px further with a ragged, slanted outline and ends at a different distance. Each cut rock becomes one whole rock.
No snow outline, rock side or change of ground texture may run straight along that boundary. Bare ground keeps the strip's texture: the same angular stone chips and thin brown pine needles, no large round pebbles, no broad orange leaves.
Individual pebbles, cracked frozen earth, crisp snow edges, separate rocks. Keep ice cracks sparse and irregular. No bridge, trees or buildings, no streaks, no blur. Keep the framing exactly, up to the image border.
```

`[PATCHES]` cho 2-0: `three snow edges on the right strip, at x 1152, y 185-300, y 390-440 and y 450-570`.

### Chỗ cần để ý ở các ô sau

Tọa độ ước lượng bằng mắt trong `oX-Y.png`.

| Ô | Chỗ dễ lỗi |
|---|---|
| 2-2 | Hai cụm đá bị cắt đôi ở mép phải, y khoảng 230–330 và 830–940. Đường từ 2-1 nâu đỏ hơn các mảnh gốc, chuyển dần sang nâu xám |
| 6-0 | Cụm đá bị cắt ở mép trái, y khoảng 270–430. Thu đầu đường phía đông vào trong ô, phủ tuyết ở đầu cụt; bản phác đang đâm thẳng vào mép, y khoảng 720–920 |
| 6-2 | Tuyết mép trái, y khoảng 670–790, gặp ngay rêu của bản phác |
| 4-3, 5-3 | Tuyết mép trên gặp rêu của bản phác |
| 3-4 và cả hàng 4 | Tuyết 3-3 trắng lạnh theo mảnh gốc. Ngả dần sang trắng ngà từ trên xuống, để vòng 1 sáng ấm |

### Xong khi

- [ ] Ô 2-0 không còn mép tuyết thẳng hàng theo chỗ nối, cả ở 100% lẫn trên `toan.jpg`.
- [ ] Mọi mục trong [danh sách của bản 362](362-ve-nen-bai-san.md#xong-khi), gồm đủ 40 tệp và ba ảnh 1280×720 có người cao 24%.
- [ ] `prompt.txt` ghi prompt mới và `[PATCHES]` của từng ô.

Chưa hết 28 ô thì giao phần đã xong và ghi rõ còn ô nào. Còn sức thì làm tiếp [địa điểm và ba loài quái](../viec-sau-duyet.md#g2-phần-còn-lại), rồi [các việc D, A2 với nhịp thở mới, L, M, E](354-sua-quyen-ve-cung-quat.md#thứ-tự).

## Claude đã kiểm gì

- Bốn ảnh mép ở 100%, toàn cảnh, vùng quanh Cầu gỗ hẹp, và so với mảnh gốc cùng làng.
- Bãi quái trong 2-0 (2262, 359) và 3-3 (3667, 3751): nhìn bằng mắt còn trống khoảng 700×500.
- Chín mảnh trong `30-map-mau-7/nen/` không bị ghi lại từ lúc Codex bắt đầu.
- **Chưa kiểm:** bãi quái ở các ô chưa vẽ, ảnh có người cao 24%, che khuất, tiếp đất, chạy trong game; [phần chưa kiểm của tuyệt kỹ 16](362-ve-nen-bai-san.md#claude-đã-kiểm-gì).

## Không được ghi đè

[Các bộ đã khóa](362-ve-nen-bai-san.md#không-được-ghi-đè), nhất là `30-map-mau-7/`. Chưa có lệnh "merge V4": không thay bộ đang dùng, không ship hình, không ghi duyệt. [Bút vẫn chờ chủ dự án chọn nét](358-sua-tuyet-ky-14.md#chờ-chủ-dự-án-chọn). Các việc khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
