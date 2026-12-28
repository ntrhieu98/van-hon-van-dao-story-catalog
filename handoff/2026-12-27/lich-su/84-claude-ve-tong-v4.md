# Vẽ tổng V4: toàn bộ phần hình còn lại · 27/12/2026

**Người nhận: Codex.**
**Trạng thái: Sẵn sàng.**

Chủ dự án dặn trong chat: "studio game tổng lại 1 loạt vào handoff để cho codex vẽ 1 lượt tất cả rồi kiểm tra", "đồ hoạ hoàn chỉnh, tỉ mỉ và nổi bật, chất lượng nhất". Vì vậy các mốc chờ duyệt giữa chừng (đợt 2 của #36, nam → nữ → Đạo Ảnh) **không còn chặn việc vẽ bản thử**. Đưa hình vào dùng vẫn cần chủ dự án duyệt.

Ba vai studio (art director, technical artist, UX) rà bằng ảnh tĩnh. Chuẩn chung: [đồ họa V4](../../../docs/do-hoa-v4.md), [nhân vật V4](../../../docs/nhan-vat-v4.md), nét và màu theo nam `v4-nam-4/`, quái lấy nét Sa Hạt.

## Cách làm

1. Vẽ theo thứ tự đợt. Loại hình mới thì làm một mẫu, tự kiểm đạt, rồi mới chia phần còn lại (tối đa ba `ve_hinh` song song).
2. Lưu bản thử vào `assets/imagegen/hieu-ung/<nhóm>-1/<mã>/`, người chơi vào `assets/imagegen/sheets/characters/ban-thu/`. Kèm prompt và ảnh tham chiếu.
3. Mỗi hình: alpha sạch, không viền hồng tím trên nền `#152434` và `#fff0da`, không cụt, một cỡ đầu và thân giữa các khung.
4. Hết lượt mà còn việc thì **viết bản bàn giao mới cho Codex**, ghi đã xong gì, còn gì. Không kết thúc lượt mà không giao tiếp (bot dừng sau hai lần gọi cùng một bản).
5. Xong cả đợt vẽ mới giao Claude kiểm.

## Đợt 1 · Đang dở và mẫu gốc

| Việc | Số hình | Yêu cầu |
|---|---|---|
| Ba quái thử, `quai-v4-5/` (#36) | 18 | Theo [bản 83](83-claude-sua-quai-5-nam-4.md), giữ nguyên bảng lỗi |
| Nam hướng phải, `v4-nam-di-4/` (#54) | 8 đi | Theo bản 83 |
| Nam ba hướng còn lại (#54) | 12 đứng, 24 đi | Sau khi hướng phải đạt, lỗi ghi ở [bản 79](79-claude-sua-quai-nam-v4.md) |
| Nam đánh, phép, trúng, gục (#55) | 21 | Nhịp theo quy cách |
| Nữ đứng bốn hướng rồi đủ bộ (#55) | 69 | Đứng trước để làm chuẩn, giày trắng |

## Đợt 2 · Quái và boss (#36)

Danh sách con và cách vẽ theo [#36](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/36): 29 con đủ sáu tư thế, **Linh Hồ cũng đủ sáu** (tránh trộn V3), tổng 180.

Thêm cho đỡ giật (76 khung): 11 boss đi 4 khung, đánh 3 khung (9 boss đợt 2, Sa Hạt, Cổ Lôi Giao); Cuồng Lang và 20 quái thường thêm 1 khung đi.

Hiện `mob4-volcano-11`, `-13` có vũng tím dưới chân, `-2`, `-3` bị cắt phẳng đáy và viền hồng, `mob3-forest-2` có mảnh rời. Bản V4 không được lặp lại.

## Đợt 3 · Giao diện, icon, hiệu ứng (#57, #58)

Cột "ở đâu" là tệp trong repo game, chỉ để tham khảo cỡ và cách dùng. Icon mới vẽ V4 painted. Không vẽ lại 192 icon trong `world-v3/review/`.

| Ưu tiên | Việc | Số hình, cỡ |
|---|---|---|
| 1 | Icon 40 chiêu, hình chủ đạo khớp 40 hiệu ứng đã duyệt (`skill-icons.ts`) | 40, 256 |
| 1 | Đan dược khác dáng nhau (hai cặp đang gần trùng); Thú Cốt là xương thú, không phải đùi gà (`panel.ts`) | 6, 256 |
| 1 | Chân dung HUD nam, nữ khớp V4 (`hud.ts`) | 2, 512 |
| 1 | Khung máu boss, hết mảng xanh xám và vệt đỏ, lòng trong suốt (`hud.css`) | 1, 2244×406 |
| 2 | Nút 2 loại × 3 trạng thái, ô chiêu 2, ô túi 3, khung thanh 1, vòng chân dung 2; chín mảnh | 14, 2× |
| 2 | Thời trang: tóc 3, y phục 4, đai 2, giày 2 | 11, 256 |
| 2 | Nghịch Mệnh Châu, Phá Hồn Tiên, Phong Tiên Ấn (đang dùng chung một đỉnh); Linh Thạch; dấu thiền, dấu boss | 6, 128–256 |
| 2 | Logo gỗ ngọc và icon ứng dụng giản lược. Gấu trúc hiện tại giữ nguyên, chủ dự án chọn sau | 2, 1024 và 512 |
| 2 | Hiệu ứng: trúng 6, chí mạng 6, chặn 4, lên cấp 8, đột phá 8, rơi đồ 6 | 38 khung, kiểu 40 chiêu |
| 2 | Vũ khí cầm tay V4: Kiếm, Đao, Thương, Trượng, Cung, Quạt, Bút, khớp tay nam V4 | 7 |
| 3 | Icon menu 14; nút Nhiều hơn, toàn màn hình, chat 3; huy hiệu tông môn 9 | 26, 128–256 |

## Đợt 4 · Bản đồ, NPC, tranh (#56, #55)

| Ưu tiên | Việc | Số hình |
|---|---|---|
| 1 | Vực Khởi Nguyên làm mẫu: nền (`dapthien`), lớp xa mây và đảo, lớp tiền cảnh. Hết đá lát lặp và mép răng cưa | 3 |
| 2 | Nền `sect, battlefield, sea, chutuoc, tuyetvuc, thienvan, lathien, dongphugioi, tiencuong`: hết sọc chéo lặp, giữ đúng đường, nước, vật cản | 9 |
| 2 | Nền làng `ground`, `ground-east` (bớt thẳng và đối xứng), nền hang chưa có | 3 |
| 2 | 14 NPC có tên đang pixel đầu to (`npc3-sect-10, -12`, `npc3-town-9, -10`, `donghua-nu-7, -9`, `npc-pho-viem`, 8 `npc-phu-*`): tạo hình V4, rồi 4 khung đứng và 2 khung chào mỗi người | 14 + 84 |
| 2 | Chân dung: 72 ảnh (12 nhân vật × 6 biểu cảm đang pixel) và 9 mặt phụ đang viền hồng (`design/chan-dung-mau`, `src/client/chan-dung`) | 81 |
| 3 | Lớp xa và tiền cảnh 11 bản đồ còn lại | 22 |
| 3 | Đăng nhập (ngang, dọc), nền chọn nhân vật, tải cảnh 12 bản đồ | 15 |
| 3 | Dân làng: 40 khóa `folk` trong `region.ts`, 9 `npc-villager2`, 5,5–6 đầu | 49 |

## Đợt 5 · Đạo Ảnh (#55)

Nữ mặc định và 12 Đạo Ảnh tranh guofeng (13), rồi mỗi Đạo Ảnh 69 khung (828) và 8 khung thiền, sinh hoạt (96). Mỗi người vẽ dáng đứng bốn hướng trước làm chuẩn.

## Cắt lại, không cần vẽ

Lưu bản đã làm sạch vào `assets/imagegen/hieu-ung/lam-sach-1/`, không sửa repo game: `npc4-elder-2, -5, -6, -10`; `gate, house, lantern, pavilion, prop2-2, prop4-4, -6, -9, -13, building2-10, -12, tree2-11, -14, tree3-10` (mảnh của ô bên cạnh, vệt tím ở đế).

## Chưa giao

Trang sức V4 (cánh, pháp trận, pháp bảo, mũ, dấu chân) và thú cưỡi: chưa chốt số lượng. Động tác nghề của game #46: chưa chốt số khung.

## Đã kiểm, chưa kiểm

Chỉ rà ảnh tĩnh, chưa chạy game, chưa xem GIF. Danh sách tệp và số lượng do ba vai studio đếm, Claude mới mở kiểm lại `mob4-volcano-11` và `npc4-elder-2` (đều đúng). Gặp tệp không lỗi như mô tả thì ghi lại, không sửa mò.

## Không được ghi đè

Mọi bản thử cũ (`quai-v4-1` đến `-4`, `nong-san-1`, `v4-nam-4`, `v4-nam-di-1` đến `-3`), `assets/muse/`, bộ V3, atlas và gói đã phát hành, repo game. Không tự duyệt, commit hay phát hành. Không tạo issue game.
