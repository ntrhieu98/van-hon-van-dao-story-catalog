# Vẽ tiếp 27 ô nền Sương Khẩu · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Ô 2-2 **đã đạt**, không vẽ lại. Claude đã kiểm [bản 367](367-kiem-nen-2-2.md): mép tuyết, đá và đất liền. Riêng **mặt đường** bị thành gạch hình thoi đều, khác đất nứt lẫn sỏi của mảnh đã duyệt. Claude đã thay bằng script, không cần ImageGen. Xem [ô 2-2](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/nen/2-2.png) và [mép phải](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/mep/2-2-phai.png), so với [trước khi thay](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/mep/2-2-phai-truoc-dat.png).

Đường của 2-0 và 3-3 cũng đã thay cho cùng kiểu. Hiện có 13/40 ô.

## Việc cần làm, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

Phiên chính tự làm trong `assets/imagegen/hieu-ung/ban-thu/30-map-san-2/`, bằng [`nen-map.py`](../nen-map.py). Còn 27 ô, theo thứ tự:

- `1-1 1-0 1-2 0-1 0-0 0-2`
- `6-1 6-0 6-2 7-1 7-0 7-2`
- `4-3 5-3 2-3 1-3 0-3 6-3 7-3`
- `3-4 4-4 5-4 2-4 1-4 0-4 6-4 7-4`

Mỗi ô làm đúng [năm bước, ảnh mẫu và prompt của bản 366](366-ve-nen-28-o.md#việc-cần-làm-111), thêm một bước:

- **Ô nào có đường thì luôn thêm dòng `duong`** vào `datX-Y.txt`, kể cả khi đất đã đúng, rồi chạy lại `noi X Y`. ImageGen gần như lần nào cũng vẽ đường thành gạch, đừng vẽ lại vì lỗi này.

| Dòng trong `datX-Y.txt` | Nghĩa |
|---|---|
| `dat 800 600 duong` | Thay mặt đường của mảng chứa điểm này. Màu và sáng tối giữ theo hình ImageGen vẽ |
| `dat X Y bac`, `dat X Y giua`, `giu X Y RX RY` | [Như cũ](366-ve-nen-28-o.md#thay-đất-bằng-script) |

- Mỗi đoạn đường bị tuyết ngăn cách cần một dòng. Điểm phải nằm trên đường, không nằm trên tuyết. Mẫu: [`dat2-2.txt`](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/dat2-2.txt), [`dat2-0.txt`](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/dat2-0.txt).
- Đá to nằm giữa hoặc sát đường muốn giữ thì thêm `giu`, như [`dat3-3.txt`](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/dat3-3.txt).
- `giu` chỉ vừa sát hòn đá. Vùng `giu` rộng để lại vệt đất mờ, đó là lỗi ở mép phải ô 2-2 lần trước.
- `noi` nay lưu ô đã ghép trong `dem/`, chạy lại chỉ ghép ô vừa đổi. Sửa một ô cũ thì các ô ghép sau nó tự ghép lại.

### Xong khi

- [ ] Mọi mục trong [danh sách của bản 366](366-ve-nen-28-o.md#xong-khi) và [bản 362](362-ve-nen-bai-san.md#xong-khi), gồm đủ 40 tệp và ba ảnh 1280×720 có người cao 24%.
- [ ] Đường ở mọi ô mới là đất nứt lẫn sỏi, không còn gạch hình thoi đều. Mép tuyết cạnh đường không bị khuyết, nhất là tuyết trắng ngà ở hàng 3 và 4.
- [ ] `python3 handoff/2026-12-30/nen-map.py thu` vẫn báo `ok`.

Chưa hết 27 ô thì giao phần đã xong và ghi rõ còn ô nào. Còn sức thì làm tiếp [địa điểm và ba loài quái](../viec-sau-duyet.md#g2-phần-còn-lại), rồi [D, A2 với nhịp thở mới, L, M, E](354-sua-quyen-ve-cung-quat.md#thứ-tự).

## Claude đã kiểm gì

- Ô 2-0, 2-2, 3-3 ở 100%; mép phải của 2-2, mép trên của 3-3; toàn cảnh 13 ô ghép liền. Không thấy ranh giới giữa các ô.
- `duong` dùng được ở phía bắc sông, phía nam sông và cạnh tuyết trắng ngà của 3-3. `nen-map.py thu` báo `ok`, sai khác 1,29.
- **Chấp nhận:** đất ở góc trên trái của 3-3 còn vài lá cam to và rêu. Thử thay thì vân bị lẫn nên giữ nguyên. Đường của 2-1 và 2-2 hơi nâu đỏ hơn 3-2, nhưng chuyển dần.
- **Chưa kiểm:** `duong` trên ô hàng 4, họa tiết đường có lặp giữa các ô cạnh nhau không, ảnh có người cao 24%, bãi quái, che khuất, tiếp đất, chạy trong game, [phần còn lại của tuyệt kỹ 16](362-ve-nen-bai-san.md#claude-đã-kiểm-gì).

## Không được ghi đè

`net2-0.png`, `net2-1.png`, `net2-2.png`, `net3-3.png`, `dat2-0.txt`, `dat2-2.txt`, `dat3-3.txt`, các bản `-v1`, `-v2`, `-v3`, tranh tổng, và [các bộ đã khóa](362-ve-nen-bai-san.md#không-được-ghi-đè), nhất là `30-map-mau-7/`. Chưa có lệnh "merge V4": không thay bộ đang dùng, không ship hình, không ghi duyệt. [Bút vẫn chờ chủ dự án chọn nét](358-sua-tuyet-ky-14.md#chờ-chủ-dự-án-chọn). Các việc khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
