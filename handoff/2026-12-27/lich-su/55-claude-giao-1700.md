# Đưa 40 chiêu và Linh Thỏ đã duyệt vào catalog · 27/12/2026 lúc 17 giờ

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án [đã duyệt](../../duyet.md): "duyệt hết 40 chiêu và Linh Thỏ". Theo [#25](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/25) và [#35](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/35). Chỉ chép hình và sửa trang catalog. Không vẽ, không chỉnh màu, không dùng ImageGen, không chia subagent.

## Việc 1: chép hình

Từ thư mục gốc repo chạy `uv run handoff/2026-12-27/dua-hinh-duyet-vao.py --write`. [Script](../dua-hinh-duyet-vao.py) tự lấy đúng bản được duyệt của từng chiêu trong `duyet.md`. Không chép tay thêm tệp nào.

| Nơi lưu | Số tệp | Nội dung |
|---|---|---|
| `assets/imagegen/chieu/MÃ-0.webp` tới `MÃ-7.webp` | 320 | 40 chiêu, mỗi chiêu tám khung |
| `assets/imagegen/quai/mob-rabbit-DÁNG.webp` | 6 | Linh Thỏ cỡ lớn cho catalog |
| `assets/imagegen/sheets/quai/mob-rabbit-DÁNG.png` | 6 | Linh Thỏ 84×64 cho game |

Sáu dáng: `idle`, `run`, `windup`, `kick`, `hurt`, `down`.

## Việc 2: hiện hình trong catalog

Sửa trong `data/sections/`, không sửa tay `catalog/van-hon-van-dao-catalog-tong.html`. Hình gọi bằng `data-img="tên-tệp"`, không có đuôi. Ảnh nào không được dùng thì lệnh dựng catalog báo lỗi.

1. **Mục 5.4** (`05-skills.html`): thêm phần "40 chiêu mới, đã duyệt 27/12/2026". Tám hàng theo vũ khí, mỗi hàng năm chiêu, mỗi chiêu một ảnh khung 4 và tên. Tên, thứ tự và hệ lấy theo [bảng 40 chiêu](../hieu-ung-chieu.md#hình-cần-vẽ). Giữ 172 sprite cũ.
2. **Mục 10.6** (`10-animations.html`): thêm phần cùng tên, 40 chiêu chạy đủ tám khung theo khuôn của `critfx`. Riêng nhịp thì không dùng `flip`: hàm đó hiện mỗi khung trong 25% vòng, nên tám khung sẽ chồng đôi. Thêm vào `00-head.html` một keyframe tắt ở 12,5%. Thời lượng một vòng: chiêu thường 400 ms, Q, W, E 600 ms, R 1.000 ms.
3. **Nền:** ô chứa 40 chiêu dùng nền tối `#171a2b`, vì bộ Trượng nhạt trên nền sáng.
4. **Linh Thỏ** (`06-hon-thu.html`): thêm một hàng sáu dáng có tên từng dáng, ghi mã `mob-rabbit`.
5. **Câu đã cũ ở mục 10.6:** sửa hai chỗ nói chưa có animation vẽ riêng cho từng chiêu và còn thiếu FX 6–8 khung. Ghi đúng là 40 chiêu của tám vũ khí đã có tám khung, còn hồn kỹ của nhân vật thì chưa. Game chưa phát được bộ này, chờ `giathanh/van-hon-van-dao#155`.
6. Chạy `node tools/build-catalog.mjs` và `node tools/build-catalog.mjs --imagegen`, rồi cả hai với `--check`.

## Đạt khi

- [ ] `uv run handoff/2026-12-27/dua-hinh-duyet-vao.py` báo `332 files | wrong or missing 0 | not approved 0`.
- [ ] Hai catalog dựng xong và `--check` đạt.
- [ ] Mở catalog bằng trình duyệt: mục 5.4 và 10.6 đủ 40 chiêu đúng tên, đúng vũ khí. Ở mục 10.6 mỗi lúc chỉ hiện một khung.
- [ ] Linh Thỏ đủ sáu dáng, không viền hồng.
- [ ] Xem ở bề ngang 1440 px và 390 px: không tràn ngang, chữ không đè hình.
- [ ] `git status` chỉ có `assets/imagegen/chieu/`, `assets/imagegen/quai/`, `assets/imagegen/sheets/quai/`, các tệp trong `data/sections/` nêu trên và `handoff/`.

Xong thì giao Claude kiểm, kèm ảnh chụp mục 5.4 và 10.6. Không commit, không phát hành.

## Không được đụng tới

Bản thử trong `ban-thu/`, bộ nhân vật đã phát hành, Tần Mặc, chân dung, `assets/muse/`, `world-v3/` và hình trong game.

## Claude đã kiểm

- 320 khung đúng khổ 128, 192 hoặc 256 px, có nền trong, không khung nào trùng nhau, không trùng tên với hình đang có.
- Đã chạy thử script trong thư mục tạm: chép đủ 332 tệp, chạy lại báo đúng, thêm một tệp lạ thì báo lỗi. Trong repo chưa chép tệp nào.
- Chưa xem GIF chạy liên tục, chưa thử trong game hay trên điện thoại.

## Cho Claude sau khi Codex giao lại

1. Kiểm theo mục "Đạt khi", rồi `ship` cả hình. Ba thư mục mới không bị `.gitignore` chặn nên không cần thêm ngoại lệ.
2. Đóng #25 và #35 khi hình đã lên `main`. Báo ở game [#155](https://github.com/giathanh/van-hon-van-dao/issues/155) và [#45](https://github.com/giathanh/van-hon-van-dao/issues/45) là hình đã có.
3. Hỏi chủ dự án về bản phát hành mới cho game. Không sửa hay tải đè `v0.1.3-assets`.

## Giữ từ các bản trước

- Các việc chờ khác ở [bảng trạng thái](../../README.md#việc-và-trạng-thái).
- Hai issue cho game, chờ chủ dự án nhắn "tạo issues" và chờ 40 chiêu phát hành:
  1. [Đặt chân Huyết Nguyệt Đương Không ở hàng 214 của khung 256 px](../../../assets/imagegen/hieu-ung/ban-thu/huyet-nguyet-chan-dat.png), để nhát chém chạm đúng mặt đất.
  2. Đặt Sơn Băng ở phía trước người đánh, vì vách đá che người nếu đặt đúng tâm.
- Các [điểm nhỏ của từng hình](54-claude-moi-duyet-1641.md#điểm-nhỏ-nên-biết-trước-khi-duyệt) đã báo trước khi duyệt, không cần sửa.
- Bản gốc `gen.png` của các bản vẽ từ sau 10 giờ 10 chưa sao lưu.
