# Vẽ tiếp 26 ô nền Sương Khẩu · 30/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Ô 1-1 **đã đạt**, không vẽ lại. Claude đã kiểm [bản 369](369-kiem-nen-1-1.md). Hiện có 14/40 ô.

- **Lần vẽ 2 chưa đạt**, câu 6 và 8: cả khúc sông không còn vết nứt nào, chỉ còn vân sáng như nước gợn, lệch hẳn với băng ở 2-1 và 3-1. Xem [mép phải lần 2](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/mep/1-1-phai-v2.png).
- **Lần vẽ 1 đúng là băng nứt**, chỉ hỏng một vết nứt cụt dài khoảng 40 px. Claude lấy lại lần 1 và làm vết đó nhỏ dần rồi tắt bằng script, không cần ImageGen. Xem [ô 1-1](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/nen/1-1.png), [mép phải](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/mep/1-1-phai.png) và [toàn cảnh](../../../assets/imagegen/hieu-ung/ban-thu/30-map-san-2/toan.jpg).

## Việc cần làm, [#111](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/111)

Phiên chính tự làm trong `assets/imagegen/hieu-ung/ban-thu/30-map-san-2/`, bằng [`nen-map.py`](../nen-map.py). Còn 26 ô, theo thứ tự:

- `1-0 1-2 0-1 0-0 0-2`
- `6-1 6-0 6-2 7-1 7-0 7-2`
- `4-3 5-3 2-3 1-3 0-3 6-3 7-3`
- `3-4 4-4 5-4 2-4 1-4 0-4 6-4 7-4`

Mỗi ô làm đúng [năm bước, ảnh mẫu và prompt của bản 366](366-ve-nen-28-o.md#việc-cần-làm-111), thêm [dòng `duong` của bản 368](368-ve-nen-27-o.md#việc-cần-làm-111) cho ô có đường.

### Ba ô còn lại có sông: 0-1, 6-1, 7-1

Thêm đoạn này vào cuối prompt. Đừng dùng câu làm mờ vết nứt trong prompt lần 2 của 1-1.

```text
The river is frozen: flat ice with clear white branching cracks across its whole length, as bold and as widely spaced as in the finished strip. Never open water, no ripples or wave pattern as the main detail. Every crack that leaves the finished strip continues into the sketch. A crack may end only by thinning to a fine point, never with a blunt cut.
```

| Ô | Băng ở mép đã vẽ, nhìn bằng mắt |
|---|---|
| 0-1 | Hai vết nứt của 1-1 gặp nhau gần x 1024, y 610 trong `o0-1.png`. Vẽ tiếp chúng sang trái |
| 6-1 | Vết nứt của 5-1 dày và đậm hơn 1-1. Giữ độ dày đó, chỉ thưa dần về phía đông |

Chỉ còn một hai vết nứt cụt ngắn dưới 60 px thì **đừng vẽ lại**: giữ ô, làm tiếp, ghi tọa độ vào bản giao để Claude làm mờ. Mọi vết khác vẫn theo luật cũ: vẽ lại tối đa hai lần rồi giao Claude.

### Xong khi

- [ ] Mọi mục "Xong khi" của [bản 368](368-ve-nen-27-o.md#xong-khi), [bản 366](366-ve-nen-28-o.md#xong-khi) và [bản 362](362-ve-nen-bai-san.md#xong-khi), gồm đủ 40 tệp và ba ảnh 1280×720 có người cao 24%.
- [ ] Sông ở 0-1, 6-1, 7-1 nhìn ra ngay là băng nứt, cả ở 100% lẫn trên `toan.jpg`.

Chưa hết 26 ô thì giao phần đã xong và ghi rõ còn ô nào. Còn sức thì làm tiếp [địa điểm và ba loài quái](../viec-sau-duyet.md#g2-phần-còn-lại), rồi [D, A2 với nhịp thở mới, L, M, E](354-sua-quyen-ve-cung-quat.md#thứ-tự).

## Claude đã kiểm gì

- Ô 1-1: cả ô và mép phải ở 100%, phóng to 2–3 lần chỗ sửa băng, đá lớn góc trên trái, đất hai bờ, và toàn cảnh quanh Cầu gỗ hẹp. Đá còn đủ chân, không thấy ranh giới với 2-1.
- `nen-map.py thu` báo `ok`, sai khác 1,29. Chín mảnh trong `30-map-mau-7/nen/` không đổi byte nào khi ghép lại.
- **Chấp nhận:** đất xanh lam của 1-1 còn một vạch ghép mờ dài khoảng 20 px gần (264, 150), chỉ thấy khi phóng to. Vạch đứng ở x 900 trên `toan.jpg` là ranh giới với cột 6 chưa vẽ.
- **Chưa kiểm:** ba mép của 1-1 chưa có ô bên cạnh, `duong` trên ô hàng 4, họa tiết đường có lặp giữa các ô không, ảnh có người cao 24%, bãi quái ở ô chưa vẽ, che khuất, tiếp đất, chạy trong game, [phần còn lại của tuyệt kỹ 16](362-ve-nen-bai-san.md#claude-đã-kiểm-gì).

## Không được ghi đè

`net1-1.png`, `dat1-1.txt`, mọi bản `-v1`, `-v2`, `-v3`, và [danh sách của bản 368](368-ve-nen-27-o.md#không-được-ghi-đè), nhất là `30-map-mau-7/`. Chưa có lệnh "merge V4": không thay bộ đang dùng, không ship hình, không ghi duyệt. [Bút vẫn chờ chủ dự án chọn nét](358-sua-tuyet-ky-14.md#chờ-chủ-dự-án-chọn). Các việc khác giữ trong [bảng trạng thái](../../README.md#việc-và-trạng-thái).
