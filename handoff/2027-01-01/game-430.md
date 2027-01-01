# Kiểm mẫu cây và phần bổ sung V4 · 01/01/2027

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Ưu tiên [game #430](https://github.com/giathanh/van-hon-van-dao/issues/430). Giữ toàn bộ [hàng đợi 408](kiem-lai-ban-sua.md), kể cả #159, #149, #150–151 và việc chờ chủ dự án. Không đổi thứ tự sửa của Codex sau việc gấp.

## Ba quyết định theo đề xuất

Chủ dự án giao xử lý theo đề xuất, không tự ghi duyệt phát hành. Các phiên sau có ảnh, nguồn và thông số riêng:

- [#152 · áo đuôi én](https://app.devin.ai/sessions/34adbf7e5e4d473190ffe30737428e65): phom 1, lấy bản đứng 02, không dùng bản lệch 2 px. Hai chốt chân đứng trùng ở 90 px; giày phải hẹp hơn 1 px mỗi bên. Kiểm đổi áo hai hướng và điểm nắm trước khi nhân sang chạy, chém (2, 4, 8, 9, 12).
- [#153 · cánh hạc](https://app.devin.ai/sessions/59cf7d7c7fa0481fa046ac313e2ab29b): phom 2, ba thế, vòng 720 ms. Kiểm GIF 90 px hai hướng ở tốc độ thật và ¼, lớp sau tóc, không chạm kiếm khi đánh và đổi trang bị (3, 8, 9). Cả hai mẫu chưa kiểm trong game.
- [Game #300 · gói riêng](https://app.devin.ai/sessions/c06d26d4bdfc435697e43f32efb37dde): 42 giữ nguyên, 24 sửa Giáp/Giày/Nhẫn/Kiếm. Đã đối chiếu 66 SHA-256 và bảng 24/100 px, chưa kiểm trong game. Không đưa vào #430.

## Kiểm trước khi nhân rộng

Lấy gói riêng từ [phiên dựng](https://app.devin.ai/sessions/5e688533c9a04a06a927729017e51b24). Đối chiếu [kiểm kê gốc](https://github.com/giathanh/van-hon-van-dao/issues/430#issuecomment-8270810979) với before.md và after.md trong gói. Bản tích hợp có hỗ trợ charf, cần kiểm lại nhánh game đích trước khi phát hành.

- Từ v0.1.8-assets thêm riêng 9 khung nữ b7-nu-9 (0–2 đứng, 3–8 chạy) và 6 thế Linh Thỏ. Xem script stage-v4-figures.py trong gói. Chưa xác nhận nhịp, thứ tự khung, chân trụ và điểm nắm. Kiểm trên nền map ở 90 px, tốc độ thật và ¼, hai hướng (Studio 1–4, 6–9, 12).
- Gói thử nạp lại bằng fetch-assets.sh từ kho cục bộ với SHA thử; 17 test V4 đạt. Kiểm kê vẫn thiếu 78 đường dẫn riêng: 71 hình map và 5 đánh, 1 trúng đòn, 1 ngồi nữ. Không dùng ảnh đứng thay thế.
- Ngoài gói: `assets/imagegen/hieu-ung/ban-thu/game-430-1/` có sheet trees.png và bốn WebP tree3-0, 14, 3, 5. Nhìn rõ bốn tán trên nền sáng/tối; kiểm màu đào và tre so với cảnh, chân gốc, lớp che trước/sau, va chạm ở Sương Khẩu (6–8, 11–12). Chưa kiểm trong game. Đạt mẫu mới giao Codex tiếp; đối chiếu issue catalog trước khi tạo mới. Giữ riêng các mẫu chưa duyệt.

Mẫu đầu vào theo thứ tự: trees.png của game cũ trong thư mục refs, style.png từ prop3-0/1/2/5 V4, guide.png từ map-29. Prompt:

> Repaint image 1 as a polished 2 by 2 game sprite sheet, exactly four isolated trees, same silhouettes and positions as image 1. Image 2 is the approved hand-painted Chinese fantasy MMORPG V4 rendering style. Image 3 is only camera and composition reference. Top-down three-quarter view, soft light from upper left. Top left an ancient twisting pine growing on blue grey rocks, top right tall narrow Chinese cypress, bottom left bent pink flowering peach tree, bottom right green bamboo clump. Keep the distinctive roots, tiny tufts and rocks directly at the feet, no ground ellipse or cast shadow. Crisp refined painted brush detail and cool jade and indigo muted palette. No pixel art or jagged outlines. Four equal square cells without lines. Center each tree in its own quadrant with generous solid pure white blank space on every side and between sprites. All four fully visible, no other items, no labels, no writing. Pure white background.

## Điều kiện hoàn tất

Đã phát hành chính thức [v0.1.9-assets](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/releases/tag/v0.1.9-assets), tải lại bằng script game khớp SHA-256 `ffc93a26ec1e5671913db4a5171feee659a3479773f26ead20bec0c18db52c9d`. Chưa đổi khóa trên repo game hay mở PR game. Đã gửi chủ dự án bình luận để đóng issue thủ công theo phạm vi giao một phần, không đánh dấu đạt đủ tiêu chí.

Trên [bản tích hợp](https://github.com/giathanh/van-hon-van-dao/pull/536), typecheck, lint và build đạt; 13 test lỗi, riêng lỗi Ngưng Khí lặp trên gói cũ. Đo tải và kiểm UI tự động hết giờ ở màn đăng nhập. Kiểm riêng thấy nữ và thỏ ở Sương Khẩu trên PC và màn cảm ứng giả lập, nền Thiên Phong Sơn trên PC. Bốn cây chỉ ghép thử ngoài gói; chưa kết luận va chạm.

Kiểm tiếp nền di động, từng thế thỏ, cả hai bản đồ và hai giới, đo lại tải và chạy lại test. Chỉ tính đủ phạm vi ban đầu khi `node design/v4-missing.ts --check` về 0, đủ ảnh thật đã duyệt và manifest, đạt kiểm game. Không sửa `handoff/duyet.md`, `.gitignore`, HTML sinh tự động, hình đang dùng hoặc khóa game chính thức lúc này.
