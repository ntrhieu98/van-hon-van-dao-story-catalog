# Kiểm mẫu thợ rèn theo B7 · 31/12/2026

**Người nhận: Claude.**
**Trạng thái: Sẵn sàng.**

Chủ dự án chốt [#142](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/142#issuecomment-8247833216) và [#149](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/149#issuecomment-8247833492) về **tỉ lệ**, chưa duyệt phát hành. Giữ nguyên Lệ Thừa Chu `b7-story-7/202/idle.png`, không phóng đầu. Chỉ thử một thợ rèn trong [#106](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/106), chưa sửa NPC khác.

## Claude kiểm #149

Ảnh thử không có trong Git. Nếu thiếu ảnh, lấy gói `Claude-149.zip` trong [phiên bàn giao](https://app.devin.ai/sessions/dcb18c4bd4be47dabf70287d37cc7648) (cần quyền truy cập) hoặc nhờ chủ dự án gửi gói. Từ gốc repo, chạy `unzip -n Claude-149.zip 'assets/*'`. **Không áp bản vá trong gói** khi đã có bàn giao này.

[PNG trong suốt](../../assets/imagegen/sheets/characters/ban-thu/chibi-31-106-2/roi/npc-tho-ren.png) · [90 px trên hai nền làng](../../assets/imagegen/sheets/characters/ban-thu/chibi-31-106-2/so-90.png) · [240 px](../../assets/imagegen/sheets/characters/ban-thu/chibi-31-106-2/so-240.png) · [Tay, búa, đe và chân](../../assets/imagegen/sheets/characters/ban-thu/chibi-31-106-2/chi-tiet.png) · [Mốc khung tĩnh](../../assets/imagegen/sheets/characters/ban-thu/chibi-31-106-2/khung.csv)

Từ trái qua phải: bản gốc `chibi-30-8/roi/npc-tho-ren.png`, mẫu mới và B7 đứng khung 0. Mỗi cột cùng chiều cao hình thấy được. So theo [Studio game review](../../AGENTS.md#studio-game-review-đồ-họa), nhất là câu 2, 4, 6–8, 11–12:

- [ ] Đo độc lập từ đỉnh sọ, bỏ tóc, tới cằm. Người đứng cao 3,3–3,7 đầu. So mặt, khăn buộc, vóc chắc, áo, màu và thế giơ búa với bản gốc, không lấy mặt hay trang phục B7.
- [ ] Ở 90 px nhận ra nghề trên cả hai nền. Phóng to kiểm ngón ôm cán, tay kia tựa đe, đe đặt lên gỗ, đế gỗ ngang chân bên cạnh. Chú ý giày xa có lẫn vào gỗ trên nền đỏ không.
- [ ] Ghi kết quả và điểm chưa kiểm vào bàn giao tiếp. Chưa đạt thì chỉ giao Codex sửa mẫu này ở thư mục mới. Qua kiểm mới mở rộng cho NPC trưởng thành đứng thẳng, không áp đồng loạt cho trẻ em, người ngồi hay còng.

## Devin đã kiểm

- **Tỉ lệ:** trên PNG 881 × 1300, gốc tọa độ trên trái, ước đỉnh sọ y ≈ 80 dưới tóc, cằm y ≈ 430. Tới hai đế giày là 1208–1218 px, chia cho 350 px được khoảng **3,45–3,48 đầu**. Sọ khuất, không coi đây là số đo chính xác.
- **Tay và chân:** ngón ôm cán, đầu búa tách mặt, tay còn lại phủ cạnh đe. Đã kéo dài riêng đáy gỗ 4 px, không uốn người. Với alpha > 60, gỗ và giày xa cùng y = 1288, giày gần y = 1298 (chênh chưa tới 1 px ở cỡ 90). Ảnh chi tiết ghi tọa độ trước khi cắt lề trái 98 px và trên 50 px. Bảng khung ghi mốc nhìn trên PNG đã cắt, góc cán từ chuôi lên đầu búa, `ms=0` là thời điểm tĩnh.
- **Hiển thị:** đã bỏ alpha dưới 25, kiểm không còn mảnh rời. Ở 240 px thấy rõ đai, tua đỏ và nếp áo. Ở 90 px búa, đe và hai chân còn phân biệt được; vân gỗ ít nổi trên nền đỏ. Nền là ảnh ghép từ `30-lang-net-5/{kinh,nham}/scene/map.webp`, không phải ảnh chụp game.
- **Chưa kiểm:** trong game, bóng và lớp che thật. Một dáng đứng tĩnh, chưa có chuyển động, đổi đồ hay lớp búa rời để kiểm. Chưa có kết luận của Claude hoặc duyệt của chủ dự án.

## Lời vẽ đã dùng

Hai ảnh đầu vào theo [việc B](../2026-12-30/viec-sau-duyet.md#việc-b-năm-hình-chibi-sai-và-12-npc-106): thợ rèn gốc nêu trên và `b7-nhan-vat-4/chuan.png`. Khung 1024 × 1536. Yêu cầu nền xanh, kết quả trả về có sẵn kênh alpha.

```text
Redraw only the ONE village blacksmith from image 1. Keep the original village blacksmith's face, clothes, raised hammer and anvil on its low stump. Match the standing adult B7 proportions, 3.5 heads tall excluding hair. Keep the stump base level with the soles. Preserve the original pose and colors. Image 2 is ONLY a proportion, line weight and finish reference: do NOT copy his face, hair, robe, weapon or accessories. The only anatomical adjustment to image 1 is a slightly smaller head relative to the same robust muscular build and slightly longer legs. Chin about 31% of the way down from hair tips to soles, belt at 53%, knees at 80%. Still stylized, not realistic. Full-body 2D xianxia game sprite, three-quarter front facing SCREEN RIGHT, both amber eyes visible, confident smile, same swept tousled chestnut hair, charcoal headband and red ties. Keep the gold edging, dark sleeveless tunic, brown leather apron panels, belt tools, red tassel, baggy pants and boots exactly. His right hand at screen left grips one upright wooden hammer handle with curled fingers and thumb, metal block above it. Left palm rests on the anvil at screen right, fingers over its near edge. Both shoes visible, stump beside far boot not under it. All three bases on the exact same horizontal baseline. Clean dark indigo outlines #292536, vivid color shapes, two or three soft shading steps, warm light from upper left. Not pixel art, not a 3D render. Entire sprite centered with clear margins, nothing cropped. Solid flat chroma green #00FF00 background only, no green on sprite, no shadow, glow, scenery, ground, text or border.
```

## Việc còn lại của bản 396

Giữ [thứ tự, tiêu chí và nơi lưu của Codex](lich-su/396-sua-sau-kiem-395.md#codex-làm): Lưu Vân Thứ, hai cầu, năm người và ba người đeo đao, rồng đứng, hai boss, rồi áo, cánh và các hệ còn lại. Chưa sửa các mục này. Lưu ý khi giao tiếp:

- [#146](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/146): kiểm lại vòng GIF trên Chrome (đã quan sát khoảng 1010 thay vì 920 ms); thử thay cặp 30 + 10 bằng 20 + 20 ms, kiểm lại mốc chạm.
- [#151](https://github.com/ntrhieu98/van-hon-van-dao-story-catalog/issues/151): clip đã đi giữa trụ hai đầu. Còn thiếu lượt trước và sau lan can, kiểm va chạm lỗ ván và bề rộng trong game.

Giữ [66 icon chờ chủ dự án](lich-su/396-sua-sau-kiem-395.md#kết-quả), [việc tồn, các đề xuất game](lich-su/396-sua-sau-kiem-395.md#giữ-lại-cho-lượt-sau) và [các nguồn không được ghi đè](lich-su/396-sua-sau-kiem-395.md#không-được-ghi-đè), thêm `chibi-30-8/` và `chibi-31-106-2/`. Không thay bộ đang dùng, ghi duyệt, commit ảnh thử, `ship` hay sửa game.
