# Đưa hình 13 nhân vật đã duyệt vào bộ đang dùng · 27/12/2026

Việc cho Codex, theo [#17](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/17). Không vẽ, không chỉnh màu. Chủ dự án [đã duyệt](../duyet.md): "duyệt luôn bước chân, hình đợt 3 và khung câu cá".

Hiện `frames/` và `assets/imagegen/characters/` mới có Tần Mặc, nên đây là lần đầu 13 người này vào bộ. Đường dẫn dưới đây tính từ `assets/imagegen/sheets/characters/`.

## Các bước

1. **Lưu bản cũ.** Chép `nhan-vat/`, `chan-dung/portrait-liumy.png` và `review/frames/` sang `ban-thu/13-nhan-vat-v3-cu/`. Các tệp này không có trong git.
2. **Chép khung.** Từ thư mục gốc repo chạy `uv run handoff/2026-12-27/thay-bo.py --write`, mất vài giây. [Script](thay-bo.py) tự chọn đúng 336 PNG đã duyệt cho `frames/` và nén 172 WebP cho `assets/imagegen/characters/`. Không chép tay thêm tệp nào.
3. **Thay sheet gốc:**
   - `nhan-vat/anim-MÃ.png` của 13 người bằng `anim-MÃ-buoc-chan.png` trong thư mục bước chân đã chọn, theo bảng `WALK` của script. Lạc Kinh Hồng dùng mã `chudat2`.
   - `nhan-vat/cast-MÃ.png` của `thacsen`, `uyennhi` bằng sheet cùng tên trong `ban-thu/13-nhan-vat/MÃ/`; của `donthien`, `thienco`, `liumy` bằng sheet trong thư mục hành động đã duyệt.
   - `chan-dung/portrait-liumy.png` bằng bản trong `liumy/chan-dung-2/`.
   - `langhau`, `chudat`, `diepv` không có sheet hành động mới: giữ sheet gốc. Khung trong `frames/` mới là bản chuẩn.
4. **Trang duyệt.** Chép 336 PNG sang `review/frames/`, mở `review/index.html` xem đủ người và không lệch khổ.
5. **Tài liệu.** Sửa `README.md` của nhân vật: ai đã duyệt, phần nào chờ, `frames/` là bản chuẩn và không cắt lại từ sheet gốc.
6. Chạy `node tools/build-catalog.mjs` và `node tools/build-catalog.mjs --imagegen`, rồi cả hai với `--check`.

## Không được đưa vào

- 48 khung hành động của `namcung`, `thanhthuy`, `tuyetvu`: 42 khung chưa ai duyệt. Sáu khung câu cá đã duyệt cũng chờ đi cùng, để một hàng động tác không trộn hình cũ và mới. Claude đang hỏi chủ dự án qua [ảnh so sánh](../../assets/imagegen/sheets/characters/ban-thu/kiem-13-nhan-vat/duyet-hanh-dong-ba-nguoi.png).
- Chân dung của 13 người còn lại, kể cả Tần Mặc, và bộ thế giới V3.

## Đạt khi

- [ ] `uv run handoff/2026-12-27/thay-bo.py` báo `336 PNG, 172 WebP | wrong or missing 0 | not approved 0`.
- [ ] 52 tệp của Tần Mặc giống từng byte với trước khi thay.
- [ ] Hai catalog dựng xong, `--check` đạt. Thẻ của 11 người và mục 10 hiện hình mới, không viền hồng hay quầng sáng trên nền sáng và tối.
- [ ] Bản cũ đủ trong `ban-thu/13-nhan-vat-v3-cu/`. Không đổi `assets/muse/`, `world-v3/` và các bản thử.

Codex xong thì giao Claude kiểm, không commit. Claude kiểm đạt thì thêm ngoại lệ vào `.gitignore` cho đúng các tệp trong [danh sách duyệt](../duyet.md) rồi `ship`.
