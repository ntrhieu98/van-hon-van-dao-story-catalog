# Sửa nốt mắt, ống chân nữ #47 và tóc, tay áo nam V4 #48 · 27/12/2026 lúc 18 giờ 33

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Hai việc nhỏ, chỉ dùng script, không gọi ImageGen, không chia subagent. Bản thử nằm trong `assets/imagegen/sheets/characters/ban-thu/`, chỉ có trên máy. Tọa độ dưới đây tính trên PNG gốc, kể cả hai đầu.

## Việc 1: người chơi nữ, [#47](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/47)

Làm từ `hanh-dong-mac-dinh-4/charf/`, lưu vào `hanh-dong-mac-dinh-5/charf/` cùng tên tệp và cùng bộ ảnh kiểm, GIF.

| Chỗ | Đang sai | Sửa thành |
|---|---|---|
| Mắt, thi pháp 0 | Điểm `245, 109` còn đỏ, `254, 144, 115` | Nâu sẫm như điểm tròng mắt bên cạnh. `check47.py` bỏ sót vì điều kiện `R<223` |
| Mắt, thi pháp 2 | Điểm `257, 109` và `258, 109` còn đỏ, `235, 115, 82` và `225, 121, 83` | Như trên |
| Ống chân, ra đòn 1, ra đòn 3, thi pháp 0, thi pháp 1 | Mép trước gồ ra rồi gãy bậc, xấu hơn bản 3: [ảnh so, hàng trên là bản 3](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-4-kiem/ong-chan.png) | Trả về đúng ống chân bản 3: bỏ khối `if i in [1,3,4,5]` trong `check47.py`. Claude chấp nhận mép thẳng, bỏ tiêu chí `shin-run` |

Không đụng vào giày. Giày chờ chủ dự án quyết, xem [bên dưới](#giày-nữ-chờ-chủ-dự-án).

## Việc 2: nam V4, [#48](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/48)

Làm từ `v4-nam-3/`, lưu vào `v4-nam-4/` cùng bộ ảnh kiểm, script và demo. [Ảnh so, hàng trên là bản 2, hàng dưới là bản 3](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-3-kiem/vet.png).

| Tệp | Vùng x, y | Đang sai | Sửa thành |
|---|---|---|---|
| `up` | 94–99, 270–274 và 81–85, 292–299 | Hai đầu vệt tóc còn đỏ cam | Màu tóc đen xung quanh |
| `up` | 275–282, 493–495 | Mép tay áo kem thành mảng nâu cam, mới có ở bản 3 | Chép lại đúng pixel của `v4-nam-2/up.png` |
| `right` | 246–248, 158–161 | Hai điểm đỏ ở đuôi lọn tóc | Màu tóc đen |
| `left` | 122–124, 120–123 | Hai điểm đỏ ở mép lọn tóc | Màu tóc đen |

Các vết còn lại trên vai áo và ngón tay rất mờ, không thấy ở 90 px. Claude chấp nhận, không sửa thêm.

## Đạt khi

- [ ] Script kiểm in `ALL OK`. Script này so cả phần không được đổi và kênh alpha. Chạy từ thư mục gốc của repo:

```bash
uv run --no-project --with pillow --with numpy python assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-4-kiem/kiem.py 5 4
```

- [ ] Phóng 8 lần trên nền sáng và nền tối: không còn điểm đỏ trong mắt nữ, ở tóc nam V4, và không có mảng nâu ở tay áo.

Xong thì giao Claude kiểm. Không commit, không phát hành.

## Giày nữ chờ chủ dự án

Màu giày đã sửa ba lần chưa đạt nên không giao sửa tiếp. Thân giày ở 8 khung hành động khoảng `235, 241, 232`, trắng ngả xám lục. Bộ đi khoảng `249, 222, 187`, màu kem: [ảnh so, hai hình đầu là khung đi](../../../assets/imagegen/sheets/characters/ban-thu/hanh-dong-mac-dinh-4-kiem/chan.png).

Số đo `231, 218, 199` của bản 4 không phản ánh màu này: script `do.py` của Claude lấy cả da cổ chân và đế giày vào trung vị. Lần sau đo riêng hàng thứ 5–7 tính từ đế.

Câu hỏi cho chủ dự án: giữ giày trắng, hay cho sửa thêm một lần sang màu kem của bộ đi? Claude đưa câu này vào bản mời duyệt sau khi kiểm hai việc trên.

## Claude đã kiểm

- **Nữ bản 4:** màu hoa đạt. So từng pixel với bản 3, chỉ mắt, hoa, ống chân và giày thay đổi. Điểm nắm tay giống hệt bản 3, Kiếm và Trượng nằm trong nắm tay. Bốn GIF đủ 6 khung, đã xem từng khung của hai GIF tốc độ thường.
- **V4 bản 3:** ngoài các vùng được phép, bốn PNG giống hệt bản 2, alpha không đổi. Mảng hồng ở tay và mảng đỏ sau tóc mái đã hết. Đọc rõ ở 90 px trên ba nền.
- **Script kiểm:** báo lỗi đúng trên bản hiện tại, báo đạt trên một bản sửa mẫu trong thư mục tạm.
- **Chưa kiểm:** GIF chạy liên tục, demo đổi V3/V4 trong trình duyệt, bản sao V3, trong game và trên điện thoại.

## Không được ghi đè

`hanh-dong-mac-dinh-4/`, `hanh-dong-mac-dinh-4-kiem/`, `v4-nam-3/`, `v4-nam-3-kiem/`, và mọi thứ trong [danh sách trước](66-claude-sua-mau-47-48.md#không-được-ghi-đè). Nam #47 đã duyệt và đã chép, chờ nữ để phát hành chung. Giữ [các việc đang chờ](../../README.md#việc-và-trạng-thái).

Bản Codex giao: [kiểm nữ bản 4 và nam V4 bản 3](67-codex-kiem-mau-47-48.md).
