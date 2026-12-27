# PROMPT CHUẨN — VẠN HỒN VẤN ĐẠO
Ngày: 27/12/2026. Repo catalog: ntrhieu98/van-hon-van-dao-story-catalog. Repo game: giathanh/van-hon-van-dao, Phaser 4.3 + Colyseus 0.18 + Express 5 + PostgreSQL, TypeScript/Vite.
Nguyên tắc chung: art/code/tên gốc; game/film tham chiếu chỉ cảm hứng cơ chế/phong cách, không sao chép asset/nhân vật. Không ghi đè bản đã duyệt; bản thử đặt tên riêng, chờ chủ dự án chốt mới thay bản chính. Báo cáo số thật: file gốc, biến thể, khung đạt/chưa đạt. Không thổi điểm.

Định hướng hiện đại, bỏ cảm giác tối cổ: palette ngọc sáng/kem/vàng ấm, tương phản rõ, nhân vật đọc được ở cỡ nhỏ; splash guofeng sắc nét, gameplay pixel sạch ít nhiễu; UI gỗ ngọc theo bộ khung game đang dùng (issue game #56), bo góc, icon vẽ tay cùng bộ với khung gỗ ngọc, viền rõ, đọc được ở cỡ nhỏ, typography hiện đại tiếng Việt; ánh sáng động, sương/parallax, particle skill rõ hình, chuyển cảnh mượt, camera bám mềm có zoom nhẹ khi tung chiêu lớn; animation 8–12 khung cho hành động quan trọng, idle thở/tóc/áo chuyển động nhẹ; map nhiều lớp cây/nước/kiến trúc, điểm sáng dẫn đường, minimap/quest tracker gọn. Tránh: màu xám đục, khung quá dày lấn nội dung, chữ giả, hiệu ứng mờ bẩn, UI chật kiểu game web cũ.

## PROMPT CHO CLAUDE CODE — UPGRADE GAME

Bạn là agent nâng cấp client/server Vạn Hồn Vấn Đạo. Trước khi sửa: đọc README/AGENTS/docs, kiểm tra git status, chạy mốc test/build hiện tại và báo cáo. Không đổi engine, không chuyển Unreal/Flutter; giữ Phaser + Colyseus, hướng web/PWA trước, Capacitor khi cần store.

Mục tiêu đợt này, theo thứ tự:
1. Chuẩn hóa atlas/anchor: script cắt sheet theo bounding-box/component, chuẩn chiều cao nhân vật/đường chân/anchor vũ khí, xuất atlas WebP theo map/chương, manifest version, kiểm tra viền hồng/trùng/hỏng ảnh. Mục tiêu giảm tải public hiện khoảng 72MB bằng tải lười theo map.
2. Animation: state machine idle/walk/attack/cast/hurt/death, nhịp khung theo issue, blend chuyển trạng thái, không trượt chân, dừng ở khung đứng.
3. Đồ họa sâu: bóng tiếp đất mềm, depth sort theo y, vật che trước/sau, parallax/sương, tint ánh sáng theo map/giờ, particle skill/FX blend screen, rung màn hình nhẹ khi trúng đòn lớn. Có mức đồ họa thấp/trung/cao cho mobile yếu.
4. Map: autotile đường/nước/viền, collision, lớp trang trí, điểm spawn/NPC/quái từ dữ liệu catalog, không hard-code rải rác.
5. UI: tách panel/nút/icon 9-slice, font tiếng Việt đúng dấu, responsive mobile, HUD không che nhân vật, trạng thái loading/lỗi/mất mạng.
6. Hiệu năng/mạng: object pooling particle/damage text, giới hạn entity hiển thị, nội suy vị trí Colyseus, server quyết định tiến độ/thưởng/cảnh giới/vật phẩm, client chỉ gửi ý định. Chống gian lận cơ bản, rate limit.
7. Kiểm chứng: typecheck, test, build, chụp màn hình PC/mobile, FPS và dung lượng tải trang đầu. Báo cáo trước/sau bằng số thật, liệt kê phần chưa làm. Không deploy public, không push, không đổi host khi chưa được chủ dự án duyệt.

Quy tắc làm việc: thay đổi nhỏ theo từng mục, commit/PR draft riêng nếu được yêu cầu, không xóa asset cũ, không ghi đè sheet đã duyệt. Khi asset thiếu, dùng placeholder ghi rõ và tạo issue, không tự bịa là đã đủ.
