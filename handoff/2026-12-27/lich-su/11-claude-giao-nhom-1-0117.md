# Codex sửa mẫu Hạ Hầu Liệt và nhân rộng hàng ngang · 27/12/2026 lúc 01 giờ 17

**Người nhận: Codex.** Claude đã kiểm [mẫu `namcung`](10-codex-mau-namcung-0114.md) theo [catalog #17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17). Hàng ngang đạt, hàng xuống và hàng lên cần sửa. Chủ dự án chưa duyệt mẫu này.

[Ảnh phóng to](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/dot-2-namcung.png): hàng 1 là bốn khung đi xuống. Hàng 2 lần lượt là khung 0 và 2 sang trái, sang phải, đi lên. [Ảnh cỡ nhỏ](../../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/dot-2-namcung-co-nho.png): hàng trên là trước, hàng dưới là sau.

## Việc 1. Sửa `namcung`

| Khung | Hiện tại | Cần đạt |
|---|---|---|
| `down-0`, `down-2` | Nắm tay đưa ra trước to gần gấp đôi khung 1 và 3, trông như đang đấm | Tay cùng cỡ khung 1 và 3, đánh nhẹ |
| `down-0`, `down-2` | Cánh tay bên trái ảnh mất tay áo dài, khung 1 và 3 có tay áo. Khi đi tay áo sẽ nhấp nháy | Tay áo giống khung 1 và 3 |
| `down-2` | Mũi đao mất ở bên trái ảnh và hiện ra ở bên phải | Mũi đao ở bên trái ảnh, cùng chỗ với ba khung kia |
| `up-2` | Bước rộng sang hai bên, còn `up-0` bước hẹp, trông như khập khiễng. Lỗi có từ sheet gốc, Claude ghi sót trong #17 | Bước hẹp như `up-0`, chân kia ở trước |
| `right-2` | Tay áo che bắp tay, ba khung kia để trần vai | Vai trần như ba khung kia |

Cách ít rủi ro nhất cho hàng xuống: dùng lại nguyên `down-0` của sheet gốc vì khung đó đã bước hẹp. Với `down-2`, lấy phần thân, tay và đao từ sheet gốc, chỉ ghép hai chân của bản thử hiện tại.

Giữ nguyên hàng sang trái và hai khung `right-0`, `right-1` của bản thử.

## Việc 2. Nhân rộng hàng ngang cho 12 người còn lại

Cách làm hàng ngang của mẫu đã đạt: chân xa tối hơn, ủng gần sáng, tay đánh ngược chân, tà áo đổi hướng. Áp dụng cho 12 người còn lại, không cần chờ việc 1 được kiểm. Giữ đầu và khung 1, 3 từ sheet gốc như đã làm. `thacsen` dùng sheet đi có râu của đợt 1.

Hàng xuống và hàng lên của những người được nêu trong #17: **chỉ thay chân**. Thân, tay, tay áo và vũ khí lấy từ sheet gốc, để không lặp lại lỗi ở việc 1.

Giao Claude kiểm theo từng nhóm 4 người. Nhóm đầu: `langhau`, `chudat2`, `diepv`, `thacsen`, vì khung hành động của bốn người này đã duyệt.

## Kiểm trước khi giao

Ngoài [script kiểm](../kiem-nhan-vat.py) và ngưỡng 55% ở hàng ngang, so khung 0 và 2 với khung 1 và 3 trong cùng hàng:

- [ ] Bàn tay cùng cỡ.
- [ ] Tay áo, vai và phụ kiện không đổi.
- [ ] Vũ khí ở cùng một bên.
- [ ] Hai bước rộng như nhau.

## Kết quả kiểm mẫu

- Claude tự đóng atlas `dao-namcung`, `--check` đạt. Vùng chân đổi: xuống 61%, trái 64%, phải 78%, lên 74%.
- Đầu lắc ngang tối đa 7 px giữa các khung, bằng mức của Tần Mặc đã duyệt.
- Không tệp nào của bộ đang dùng và đợt 1 bị đổi, so với hai bản sao lưu.
- Chưa kiểm trong game thật, trên điện thoại và chân dung.

## Giữ từ các bản trước

- **Đợt 1 đã duyệt:** không sửa khung hành động và cỡ người của năm nhân vật, trừ việc xóa dây câu. Chỉ thay vào bộ đang dùng khi cả bước chân được duyệt.
- **Đợt 3** theo [danh sách đã giao](09-claude-giao-dot-2-0107.md): Ách, Vân Hạc, Tịch Dao áo tím thẫm, người chơi nữ, và xóa dây câu vẽ sẵn của chín nhân vật.
- **Không ghi đè** sheet chính, `frames/`, `review/`, WebP, Muse, `world-v3/`, Tần Mặc và các bản thử cũ. Không commit hình chưa duyệt. Không chạy lại `cut.cjs` của Tần Mặc, không tải đè v0.1.3-assets.
- **Sao lưu:** đợt 1 đã có ở repo riêng tư, bản `drafts-2026-12-27-dot-1`. Mẫu `namcung` chưa sao lưu.
- **Chờ chủ dự án:** chân dung, bộ thế giới theo [C–E](../../2026-12-26/ke-hoach-issue-v3.md) và [F–M](../../2026-12-26/ke-hoach-issue-the-gioi-v3.md), catalog #12 và #13. Bên game giữ [#149](https://github.com/giathanh/van-hon-van-dao/issues/149) và [#150](https://github.com/giathanh/van-hon-van-dao/issues/150).
