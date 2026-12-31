# Kiểm bản thử V5 · 31/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Theo dõi việc kiểm catalog tại [#159](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/159). Phần này bổ sung cho [bàn giao đang thực hiện](kiem-lai-tho-ren-149.md).

## Tệp và nguồn

Lấy V5-Catalog.zip, V5-Game.zip và video Diễn võ từ [phiên dựng V5](https://app.devin.ai/sessions/9af489cec41448808b12227bf04f31b9). Giải nén catalog ở ngoài repo, mở index.html. Bản thử có ngoại truyện [Bậc đá thấp nhất](../../docs/story/characters/npcs/CHR-603-ha-ba.md#ngoại-truyện--bậc-đá-thấp-nhất). Huyết Minh là mẫu riêng. Tần Mặc có bản thợ săn và bản sau nhập tông.

Trong gói, tra ID trong `catalog.json`, dùng `reuse` cho vai trùng và `sheets` để tìm lời vẽ trong `prompts.json`. Bảy thẻ VFX là mẫu người dùng gửi. Hồn Công dùng ảnh linh thể ngồi trên sen, bản icon mới có mã `hc`. Thời gian, vùng cắt và tư thế nằm trong `sprites.json` và `khung.csv`. Thư mục B7 chứa bảng tham chiếu trước khi vẽ.

Từ gốc repo, thay `../V5` bằng đường dẫn tới thư mục đã giải nén chứa index.html.

```sh
node tools/build-v5.mjs ../V5
node tools/build-v5.mjs ../V5 --check
```

## Đã kiểm

- 896 mục, 1.185 ảnh WebP đọc được, 179 atlas và 1.356 ô có hình. 40 chiêu khớp tên và phím trong game, chạm đích ở khung 4 tính từ 0. Tám nhóm atlas game khớp 320 khóa và kích thước logic ở phiên bản ghi trong catalog. So thời gian ra đòn của 16 sheet nam nữ theo tám bảng B7.
- Diễn võ trên nền sáng và tối, hai hướng, tám hệ, Kiếm phát lại ở ¼. Trượng R minh họa hồi phục đồng đội theo truyện. Catalog chính dựng và kiểm thành công. Sơ đồ truyện có 0 lỗi, 0 cảnh báo, 66 thông tin.

## Claude kiểm tiếp

Ưu tiên Sương Khẩu theo [12 tiêu chí](../../AGENTS.md#studio-game-review-đồ-họa). Mở Danh mục, chọn Có chuyển động, chọn động tác, dừng và kéo thanh khung. Các số dưới đây tính từ 0, hướng phải. Giao sửa từng mã chưa đạt, lưu ở bản thử riêng.

- Câu 1–4, 6–9 và 12. Nam Kiếm giữ kiếm lúc chạy ở khung 4 và 7. Nữ Quạt khung 2, 4, 7 khó thấy quạt trên cát. Tách màu cạnh quạt khỏi tay áo, kiểm lại chốt quạt và tay khi lật trái. Sheet theo hệ vẽ liền vũ khí. Chưa xác nhận ngón tay, góc từng cán, thay đồ, lớp tóc và chân trụ trong game. NPC có sáu dáng với một hình đứng, cần kiểm nhịp thở và bước chạy.
- Câu 5, 7, 8 và 11. Thái Cổ Lôi Long khung 0 và 4 lẫn thân với quầng sáng trên nền tối. Giảm sáng sát bụng, kiểm lại bóng, chỗ ngồi, người cưỡi và lượt đổi hướng. Map là tranh nền, chưa kiểm đường đi và lớp che.
- Câu 10–11. Kiểm riêng các icon 40 px có mặt nạ hồi chiêu, vùng cảnh báo và tám đỉnh R ở 90 px trên máy ngang và dọc. 230 hồn kỹ, 60 kỹ năng thần binh và 39 hồn kỹ mẫu mới có icon tĩnh. Đạo Ảnh và NPC trùng tên dùng lại hình nhân vật. Chưa kiểm toàn bộ từng vai và từng khung trong game.
- Ba khóa game dùng chung cho sáu quái, xem `shared/keys.json` trong gói game. Cần tách khóa trước khi hiển thị đồng thời. Chỉ mục trong gói là phần ghép thêm. Chưa đăng issue game. Chờ kết quả kiểm và duyệt hình trước khi đề xuất tích hợp.

## Việc tiếp nối

Claude [kiểm lại thợ rèn #149](kiem-lai-tho-ren-149.md) sau khi dọn nền và nối đáy gỗ. Giữ việc còn lại của bản 396, 66 icon chờ duyệt và [các nguồn được bảo vệ](lich-su/398-sua-tho-ren-149.md#giữ-lại-và-không-được-ghi-đè). Giữ hình V5 ở kho riêng. Chỉ chủ dự án duyệt phát hành.
