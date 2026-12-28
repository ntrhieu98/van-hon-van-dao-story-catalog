# Phase 3 bản 15 và Phase 5 Cuồng Lang · 28/12/2026

**Người nhận: Codex.**
**Trạng thái: Xong.** [Codex giao kiểm](../nam-di-ban-15.md).

Lượt này có hai việc, mỗi việc một thư mục, không chờ nhau:

| Việc | Ai làm | Lưu vào | Issue |
|---|---|---|---|
| **A.** Sửa nam đi hướng lên, bản 15. Chỉ sửa script, **không gọi ImageGen** | Phiên chính | `assets/imagegen/sheets/characters/ban-thu/v4-nam-di-15/` | [#54](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/54) |
| **B.** Cuồng Lang đổi nét và màu, theo [yêu cầu riêng](../cuong-lang.md) | Một agent `ve_hinh` | `assets/imagegen/hieu-ung/quai-v4-5/mob4-desert-2/net-mem/` | [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36) |

## Việc A · Kết quả kiểm bản 14

**Trái: đạt.** Claude so lại 24 ảnh, khớp từng điểm ảnh với bản 13 lật gương. **Nhịp phụ kiện: dựng đạt**, chờ chủ dự án chọn. **Lên: chưa đạt**, bốn lỗi ở cả 8 khung:

| Lỗi | Nguyên nhân, số đo | Cần đạt |
|---|---|---|
| Hai bàn tay tròn, ngắn như nắm đấm | Sheet C vẽ đúng, nhưng `build.py` bóp dẹt bàn tay. Khung 0: ngang 0,82, dọc 0,56. Khung 7: 0,81 và 0,52. Do đầu ngón bị ghim vào `khớp ngón + 13`, trong khi `len.csv` ghi khớp ngón, không phải đầu ngón | Bàn tay thon, ngón thả lỏng như hướng xuống |
| Tay áo ám hồng, tách khỏi thân áo | Vải sáng của tay áo khoảng `[246, 228, 216]`, hướng xuống `[246, 237, 220]` | Cùng màu kem với thân |
| Tóc xám, phẳng, nhạt hơn ba hướng kia | Độ sáng ở mốc 5, 50, 95%: 31, 58, 87. Hướng xuống: 16, 52, 101 | Đen có vệt sáng như hướng xuống |
| Giày cùng màu với ủng, nhìn như một ống đen | Giày khoảng `[70, 69, 79]`, hướng xuống `[88, 85, 95]` | Giày xanh xám, tách khỏi ủng |

`measure.py` báo đạt vì vùng "áo" gộp cả thân, vùng "giày" nằm ở ống ủng, còn trung vị tóc không thấy được độ tương phản.

Claude đã thử ba lỗi đầu bằng script trên đúng ảnh gốc và thấy hết lỗi: [cũ, mới, cạnh hướng xuống](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/claude/tay-cu-moi.png), [hàng trên cũ, hàng dưới mới, đủ 8 khung](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/claude/tay-8-khung.png), [cỡ trong game](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/claude/nho.png): hàng xuống, lên cũ, lên mới.

### Cách làm

1. Chép `left/`, `nhip/`, ba sheet `A.png`, `B.png`, `C.png` và các script của bản 14 sang bản 15. `left/` và `nhip/` giữ nguyên.
2. Sửa trong `build.py` theo [thu-tay.py](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/claude/thu-tay.py), chạy từ thư mục bản 14:
   - Bàn tay: một tỉ lệ `0,66` cho cả ngang và dọc, đầu ngón tính từ cổ tay, không ghim vào khớp ngón. Vai, khuỷu, cổ tay giữ nguyên.
   - Tay áo: cộng `[0, 7, 3]` vào vùng vải sáng.
   - Tóc: kéo độ sáng theo đường cong trong `tone`.
3. Giày chưa thử: nâng sáng phần mũ và gót giày lên màu cần đạt, giữ nguyên ủng, viền kem và mặt đế.
4. Dựng lại 8 khung lên, `up/idle.png`, bốn GIF và `so-sanh.png`. Cách dựng GIF giữ như bản 14.

### Tiêu chí hoàn thành

- [ ] Tỉ lệ dọc chia ngang của bàn tay từ 0,95 tới 1,05 ở cả 8 khung, hai tay. Ghi bảng.
- [ ] Khuỷu, cổ tay, cổ chân vẫn lệch `len.csv` tối đa 12 px. Đầu ngón dịch tối đa 80 px mỗi khung, cả 7 về 0. Bỏ tiêu chí khớp ngón lệch 12 px.
- [ ] Đo riêng từng lớp ở ảnh 1080: trung vị vải sáng của tay áo lệch hướng xuống tối đa 6 mức mỗi kênh; giày cũng vậy. Tóc ở mốc 5, 50, 95% lệch tối đa 6, 6 và 10. Claude đo bằng [do.py](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/claude/do.py) và [giay.py](../../../assets/imagegen/sheets/characters/ban-thu/v4-nam-di-14/claude/giay.py).
- [ ] Không có quầng, viền đứt hay đốm mới ở mép tay áo, ngọn tóc và giày khi phóng 4 lần.
- [ ] `do-manh.py` và [đo nét màu](../do-net-mau.py) `ok` 16/16 như bản 14. Đỉnh 144, đáy 942 ở khung 0 không đổi.
- [ ] Ảnh `tay.png`: hai bàn tay 8 khung hướng lên cạnh hướng xuống bản 13, phóng 4 lần.

## Việc B · Cuồng Lang

Làm đúng [cuong-lang.md](../cuong-lang.md): prompt, ảnh mẫu và tiêu chí đều ở đó. Lời giao cho agent chỉ cần tệp này và thư mục lưu.

## Đã kiểm và chưa kiểm

- Claude xem 32 khung dạng tách, phóng to tay, chân, tóc và ảnh ẩn tóc của hướng lên. Chân, gấu áo, dải lưng, đầu và cỡ người hướng lên đạt. Gấu áo lúc 3 → 4 dịch tối đa 40 px, hướng xuống đã duyệt có chỗ dịch 71 px.
- **Chưa kiểm:** chưa xem phát liên tục, chưa chạy trong game, chưa ghép trang bị lên khung đi. Bản thử của Claude chỉ để dò nguyên nhân, không dùng làm hình giao.

## Tiếp theo

Codex viết một bản giao Claude kiểm cả hai việc, kèm prompt đã dùng của việc B. Một việc bị vướng thì vẫn giao việc kia. Claude kiểm đạt Phase 3 thì mời chủ dự án duyệt và chọn nhịp phụ kiện; Phase 4 chỉ mở sau đó. Việc khác theo [bảng trạng thái](../../README.md#việc-và-trạng-thái). [duyet.md](../../duyet.md) và tài liệu từ lúc duyệt Phase 2 chưa commit, Claude `ship` ở lần giao chủ dự án tới.

## Không được ghi đè

`v4-nam-di-14/` (kể cả `claude/`), mọi tệp hiện có trong `quai-v4-5/`, và [các bộ đã khóa](191-claude-nam-di-trai-len.md#không-được-ghi-đè). Không commit, `ship` hay thay bộ đang dùng khi chưa có lệnh "merge V4".
