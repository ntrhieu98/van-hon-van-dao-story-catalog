# BRIEF TỔNG HỢP: GAME TIÊN HIỆP 2D MMORPG (WEB + MOBILE)

> **Chỉ để tham khảo.** Hướng vẽ theo [AGENTS.md](AGENTS.md#cách-vẽ-nhân-vật-và-trang-bị); chỗ nào khác nhau thì theo `AGENTS.md`.

## Kèm Art Direction "Guofeng Semi-Realistic Painterly 2.5D" & Nghiên cứu tham chiếu

> **Mục đích tài liệu:** Đặc tả kỹ thuật, định hướng nghệ thuật (Art Direction), pipeline sản xuất và các câu hỏi mở để AI Agent / Technical Artist / Dev review trước khi triển khai.
> **Đối tượng đích:** Web-first, Mobile-second (iOS/Android qua Capacitor). Thể loại: Tiên hiệp / Tu tiên 2D MMORPG.

---

# PHẦN 0: TÓM TẮT MỘT TRANG (EXECUTIVE SUMMARY)

- **Thể loại:** Tiên hiệp 2D MMORPG, server-authoritative.
- **Scope MVP:** 1 zone, 20–50 CCU, 1 class nhân vật, chưa guild/trade/PvP phức tạp. Cân nhắc làm "online co-op 2–10 người" trước để giảm rủi ro scope creep.
- **Stack Client:** Phaser 4 (hoặc PixiJS) + TypeScript + Vite + Capacitor. Renderer: WebGL (không Canvas2D).
- **Stack Server:** Node.js + TypeScript + Colyseus (realtime) + Fastify/Express (HTTP) + PostgreSQL + Redis + JWT Auth.
- **Art Direction chốt:** **Guofeng Semi-Realistic Painterly 2.5D** (nửa tả thực phong cách hội hoạ Trung Hoa, tỷ lệ mặt anime/2.5D, chất liệu vải/đá/nước chi tiết cao, ánh sáng điện ảnh).
- **Palette chủ đạo:** Nền xanh xám khói, trắng ngà, xanh nước trong; Accent: nắng vàng ấm (rim light), xanh băng (thủy long), đen mực (tóc/thắt lưng). Không dùng màu neon rực.
- **Pipeline Animation 3 lớp:**
  1. **KV / UI / Cut-in:** Live2D Cubism + ảnh tách lớp (hoặc video alpha).
  2. **In-game nhân vật chính/boss:** Spine 2D (mesh + free-form deform) + hybrid frame-by-frame cho khoảnh khắc đặc biệt (2–4s).
  3. **VFX:** "Pháp thuật có hình dạng" (Shaped Spells) — sprite mesh + shader nước/lửa/kiếm khí + particle có hướng, giới hạn particle budget.
- **Bắt buộc cho MMORPG:** LOD toàn diện (Animation LOD, VFX LOD, Texture LOD), hệ thống Skin/换装 trên cùng skeleton, interest management.
- **Rủi ro lớn nhất:** Scope creep của MMORPG + chi phí vận hành server 24/7 + chi phí sản xuất art chất lượng cao cho nhiều người chơi.

---

# PHẦN 1: KIẾN TRÚC KỸ THUẬT & STACK

## 1.1. Kiến trúc tổng thể
- **Client–Server, Server-Authoritative:** Client gửi input, server mô phỏng và trả state; client chỉ render + client-side prediction nhẹ cho di chuyển.
- **Không tin client:** Damage, loot, tiến trình cảnh giới, vị trí lưu đều do server quyết định.
- **Transport:** WebSocket (TCP) cho gameplay; HTTP REST cho login/account/shop/leaderboard.
- **Đồng bộ:** State sync (snapshot) + interpolation ở client + delta compression.
- **Interest Management:** Spatial grid/quadtree; chỉ gửi entity trong tầm nhìn/khoảng cách.
- **Zone/Instance:** MVP 1 zone; thiết kế sẵn cơ chế chuyển zone.

## 1.2. Stack đề xuất

### Client
| Thành phần | Lựa chọn chính | Thay thế | Ghi chú |
|---|---|---|---|
| Engine Render | Phaser 4 | PixiJS + custom loop | Phaser có scene/input/loader sẵn |
| Ngôn ngữ | TypeScript | — | Bắt buộc |
| Build Tool | Vite | — | HMR nhanh, bundle tốt |
| Đóng gói Mobile | Capacitor | Cordova | Giữ nguyên codebase web |
| Renderer | WebGL 2 (fallback WebGL 1) | — | Không dùng Canvas2D cho combat |
| Local Cache | IndexedDB | localStorage | Chỉ cache asset/setting; KHÔNG lưu gameplay |

### Server
| Thành phần | Lựa chọn chính | Thay thế | Ghi chú |
|---|---|---|---|
| Runtime | Node.js + TypeScript | Go | Node dùng chung TS với client |
| Realtime Framework | Colyseus | Nakama / Socket.io thô | Có sẵn room, state sync, interest mgmt |
| HTTP API | Fastify / Express | — | Account, inventory, shop |
| DB Chính | PostgreSQL | MySQL | Transactional (item, tiền, tiến trình) |
| Cache / PubSub | Redis | — | Session, leaderboard, cross-node |
| Auth | JWT + Refresh Token | — | |

## 1.3. Mô hình dữ liệu & Persistence
- **Account:** username/email, password hash (argon2/bcrypt), JWT.
- **Character:** tên, cảnh giới, chỉ số, vị trí (lưu khi logout).
- **Inventory/Equipment:** PostgreSQL, mọi thay đổi qua transaction.
- **Nguyên tắc:** Server là nguồn sự thật duy nhất.

## 1.4. Roadmap theo Phase
- **Phase 0 (Nền tảng):** Server Node + Colyseus + Postgres + Redis; Client Phaser kết nối WS, 2 người thấy nhau di chuyển.
- **Phase 1 (MVP):** 1 zone, 20–50 CCU, 1 class, di chuyển + đánh quái, server-authoritative, save/load Postgres. Không guild/trade/PvP/shop.
- **Phase 2 (Nội dung):** Cảnh giới + đột phá, kỹ năng, trang bị, chat zone, party, leaderboard, pipeline animation hoàn chỉnh (Spine/Live2D + skin).
- **Phase 3 (Mở rộng):** Nhiều zone, dungeon instance, guild, trade, PvP có kiểm soát, boss world.
- **Phase 4 (Phát hành):** Build Capacitor iOS/Android, monitoring, backup DB, load test.

## 1.5. Điểm cần Agent kiểm chứng (Technical)
- Colyseus đáp ứng ~50 CCU/zone ổn không? Có cần Go/custom không?
- Phaser 4 + WebSocket + prediction có mượt trên mobile tầm trung (WebGL memory ~200MB iOS Safari)?
- Spine runtime cho Phaser 4 đã tương thích chưa? Nếu chưa, dùng Phaser 3 LTS hay PixiJS?
- Sync strategy: State sync (Colyseus) vs Input sync (lockstep) cho game tiên hiệp 2D?
- Hosting chi phí thấp: VPS 2–4 vCPU / 4–8GB RAM có đủ MVP? Phương án free tier (Fly.io, Railway, Render)?
- Anti-cheat mức MVP: rate-limiting, server validation, anomaly detection?

---

# PHẦN 2: ART DIRECTION CHỐT THEO ẢNH THAM CHIẾU

## 2.1. Định nghĩa phong cách
- **Tên style:** **Guofeng Semi-Realistic Painterly 2.5D** (Quốc phong bán tả thực hội hoạ 2.5D).
- **Đặc điểm ảnh tham chiếu:**
  - Nhân vật nam, tỷ lệ 2.5D/anime (mặt thanh thoát, tóc đen dài bay, đạo bào xám xanh có viền bạc, thắt lưng đen, ngọc bội trắng).
  - Vũ khí: Trường thương đen + tua rua xanh.
  - VFX: **Thủy long (rồng nước)** dạng trong suốt, phát sáng xanh băng, uốn lượn quanh thân + nước bắn dưới chân.
  - Background: Núi non, thác nước, đình đài, sương mù, cành tùng, hoa/lá rơi.
  - Ánh sáng: Nắng chiều ấm (warm backlight/golden rim light) tương phản nền khói xanh xám.
- **Chất liệu ưu tiên:** Vải thô/lụa, gỗ mộc, đá phong hoá, đồng gỉ, giấy cũ, nước trong. Không bề mặt kim loại bóng sci-fi.

## 2.2. Bảng màu khóa cứng (Palette)
- **Nền:** Xanh xám khói (mountain mist), trắng ngà (giấy Tuyên), xanh nước trong.
- **Accent:** Vàng nắng ấm (rim light), xanh băng (thủy long/pháp khí), đen mực (tóc/thắt lưng), đỏ son (con dấu/trận văn/cảnh báo) với tỷ lệ rất nhỏ.
- **Cấm:** Neon rực, gradient cầu vồng, kim loại bóng kiểu sci-fi.

## 2.3. Bố cục & Không gian
- Học **"三远法" (Tam Viễn Pháp)** của tranh thuỷ mặc Tống: Cao viễn (nhìn từ dưới lên), Thâm viễn (xuyên nhiều lớp), Bình viễn (xa mờ).
- Triển khai 2D: **Parallax nhiều lớp** (tiền cảnh tối – trung cảnh rõ – hậu cảnh mờ) + camera zoom/depth + sương mù + ánh sáng thể tích (volumetric light).
- Chuyển thể tinh thần **Tiên Nghịch (3D UE5)**: giữ palette 青/墨/赭/玄 + 金/赤, bố cục thủy mặc, nhưng hiện thực hoá bằng 2D layers + shader.

## 2.4. Triết lý VFX: "Pháp thuật có hình dạng" (Shaped Spells)
- Không dùng VFX chỉ là "vòng sáng/发光圆阵" vô định hình.
- Phải có hình dạng và hành vi: **Thủy long uốn lượn, dây leo mọc, nước cuộn, đá nứt, kiếm khí có đường cong rõ**.
- Cách làm 2D/web:
  - **Sprite sheet / Spine mesh** có hình dạng rõ cho lõi VFX (thủy long).
  - **Particle ít nhưng có hướng** (chạy dọc theo path của lõi).
  - **Shader nước:** UV distortion, noise flow, Fresnel/rim trắng xanh, alpha mềm. Mobile giới hạn octave noise.
  - **Ngân sách VFX:** Giới hạn thời lượng (bài học 0.2s từ *一念逍遥*) + giới hạn particle/frame + ưu tiên người chơi hiện tại.

## 2.5. Phân vai sử dụng ảnh/asset theo cấp độ chi tiết
| Vị trí sử dụng | Dùng ảnh chi tiết cao (như KV)? | Cách xử lý |
|---|---|---|
| Loading / Login / Chọn nhân vật / Banner | ✅ Có | WebP/AVIF tĩnh hoặc Live2D động nhẹ |
| Chân dung UI / Thẻ nhân vật / NPC thoại | ✅ Có | Tách nền, Live2D hoặc video trong suốt (WebM alpha) |
| Cut-in đại chiêu (大招特写) | ✅ Có | Ảnh tách lớp + VFX overlay 1–2s |
| Nhân vật in-game (50 CCU) | ❌ Không dùng nguyên | Spine/Live2D mesh LOD, giữ đúng palette & ánh sáng nhưng chi tiết thấp hơn 1 bậc |
| Background | ✅ Có | Tách parallax nhiều lớp + shader nắng/sương |

## 2.6. Tách lớp cho ảnh tham chiếu (Layer Breakdown)
1. BG xa: núi, mây, nắng ấm.
2. BG gần: đình đài, thác, sương.
3. Tiền cảnh: cành tùng, đá, hoa/lá rơi.
4. Nhân vật – thân/đạo bào (xám xanh, viền bạc).
5. Tóc: nhiều cụm (dùng physics/verlet).
6. Vũ khí: thương + tua rua xanh.
7. **Thủy long:** mesh riêng, VFX shader.
8. Nước bắn + hạt sáng/lá rơi: particle layer.

## 2.7. Công cụ & Chiến lược Animate
- **Live2D Cubism:** Ưu tiên cho 立绘 nửa/toàn thân, KV, UI, NPC thoại. Làm tóc bay, vạt áo, mắt chớp, thở, rồng uốn.
- **Spine 2D (Mesh + Free-Form Deform):** Cho in-game nhân vật, combat, skin/换装.
- **Hybrid Animation:** Frame-by-frame ngắn (2–4s) cho cutscene/đòn kết liễu (tham khảo *Nine Sols*); Skeletal cho loop in-game.
- **HD-2D Post-processing:** Volumetric light, mist, tilt-shift DOF, paper/lụa grain overlay, dynamic shadows (tham khảo `九鼎记` demo, `inkrealm-rpg`).

## 2.8. Chiến lược sản xuất cho MMORPG (Chống vỡ scope)
- Nhân vật chính/boss/nhân vật shop: Full KV + Live2D/Spine chi tiết cao.
- Người chơi khác/mob thường: Base body dùng chung + **Skin/换装 system** (thay slot texture trên cùng skeleton, không nhân đôi animation).
- Kỹ năng: VFX theo họ (thủy/hỏa/lôi/kiếm khí) + biến thể màu/pháp khí, không mỗi skill một bộ VFX riêng.
- **LOD bắt buộc:**
  - Main player + mục tiêu gần: Full skeletal + full VFX.
  - Người xung quanh: Reduced skeleton (ít xương/slot) + low VFX.
  - Người ở xa: Cập nhật vị trí, sprite tĩnh/không animation chi tiết.
- **Texture:** Gom atlas theo nhóm (thân, vũ khí, VFX), nén ASTC/ETC2 cho mobile, WebP/AVIF cho web.

---

# PHẦN 3: NGHIÊN CỨU THỊ TRƯỜNG & GAME THAM KHẢO

## 3.1. Game Trung Quốc — Bài học cụ thể

### Nhánh phong cách
- **Thuỷ mặc + hiện đại hoá (水墨 + 二次元/Q萌):** *一念逍遥*, *最强祖师*.
  - *一念逍遥:* Giảm tỷ trọng thuỷ mặc tăng二次元 để dễ truyền tải thông tin. Dùng **Spine để giảm tài nguyên**.
  - *最强祖师:* 水墨 + Q萌. **Không nên học:** animation quá sơ sài ("广播体操").
- **Dynamic Portrait (动态立绘):** *鬼谷八荒*.
  - Dùng video trong suốt/sequence frame cho 立绘, M框架2.0.
  - **Không nên học:** phong cách không nhất quán giữa 立绘 và combat.
- **3D hoá:** *问剑长生*, *踏风行*.
  - Dùng 3D để thể hiện không gian御剑斗法. Không phù hợp mục tiêu 2D web-first, nhưng học cách tạo chiều sâu bằng camera/parallax/VFX.

### Pipeline Animation & VFX (Tổng hợp)
1. **Skeletal (Spine/DragonBones/LoongBones):** Xương sống in-game. G-bits (*一念逍遥*) xác nhận dùng Spine giảm tài nguyên client.
2. **Dynamic Portrait:** Cho UI/NPC. Giới hạn loop 2–4s, dùng WebP/AVIF động hoặc WebM alpha.
3. **Particle/VFX:** Coi trọng nhịp combat (0.2s cũng quan trọng). Giới hạn particle, ưu tiên người chơi chính.
4. **Công cụ miễn phí:** **LoongBones/DragonBones** — online 2D skeletal, AI generate animation, AI换皮, xuất Pixi/Cocos/Unity. Phù hợp dự án cá nhân/nhóm nhỏ.

## 3.2. Danh sách tham chiếu & Link (Đã dịch)

| Tựa game / Dự án | Link | Phong cách | Bài học cho dự án |
|---|---|---|---|
| **Nine Sols (Cửu Nhật)** | [Steam](https://store.steampowered.com/app/1809540) / [Red Candle](https://redcandlegames.com/) | 2D hand-drawn frame-by-frame, Đạo giáo + cyberpunk ("Taopunk") | Chuẩn "chất phim" cho cutscene/kết liễu; nhưng tốn nhân lực, không dùng cho toàn bộ in-game MMORPG |
| **inkrealm-rpg (Mặc Cảnh)** | [GitHub](https://github.com/Hao-weii/inkrealm-rpg) | WebGL Shader + Canvas2D runtime, không file ảnh (palette giấy Tuyên `#f4efe4`, mực `#2b2623`, đỏ son `#c83c23`) | Chuẩn cho palette thuỷ mặc + procedural rendering chạy web nhẹ, không cần asset nặng |
| **九鼎记 HD-2D Demo** | [GitHub](https://github.com/bttscm5t28-web/GameConcept) | Pixel character + low-poly 3D scene + tilt-shift, volumetric light, giấy Tuyên, chuyển cảnh thuỷ mặc | Hướng lai chi phí thấp: nhân vật 2D + không gian chiều sâu, cảm giác phim mà không cần skeletal toàn phần |
| **Tiên Nghịch (仙逆) Donghua** | [Wikipedia](https://en.wikipedia.org/wiki/Renegade_Immortal) / [Baidu](https://baike.baidu.com/item/仙逆/68401229) | Phim 3D UE5 toàn流程 (Build Dream + Tencent, 2023) | Nguồn công thức thẩm mỹ: palette 青/墨/赭/玄 + 金/赤, 三远法, chất liệu thủ công, VFX có hình dạng. KHÔNG copy pipeline 3D |
| **Ta Làm Tông Sư Trong Tiên Môn** | [tutien.vsgame.vn](https://tutien.vsgame.vn/) | 2D thuỷ mặc + Q-style (chibi) | Tham chiếu trực tiếp cho 2D thuỷ mặc thân thiện mobile/web |
| **Quy Lộ Kiếm** | [tino.page](https://thaoexeh18o383940.tino.page/#dien-dan) | MMORPG tu tiên 2D text/UI-heavy (172 cảnh giới, linh thú, bang hội) | Tham chiếu scope kỹ thuật MMORPG 2D quy mô lớn trên web, không tham chiếu thẩm mỹ |
| **《一念永恒：少年追梦》** | (Thương mại TQ) | 2D "Tân Quốc Mạn", render engine tự phát triển, thuỷ mặc + mây truyền thống | Hướng 2D anime chất lượng cao |
| **《灵画师》** | (Thương mại TQ) | Dynamic Ink Rendering, vẽ bùa trực tiếp lên màn hình | Cơ chế tương tác nét vẽ = hiệu ứng |
| **《烟雨逍遥》** | (Thương mại TQ) | Thuỷ mặc Giang Nam, ánh sáng động, VFX thơ mộng | Tham khảo VFX thơ (kiếm khí hoá mưa, mực loang núi) |
| **《梦幻剑侠》** | (Thương mại TQ) | "Thuỷ mặc biết cử động", kiếm khí = sóng mực, quái chết tan chấm mực | VFX mực tiết kiệm particle mà vẫn đẹp |
| **《妖错图》** | (Thương mại TQ) | Tranh cuộn 2D vẽ tay (国风绘卷), màu nhẹ nhàng | Tham khảo chất liệu giấy cuộn, màu nhẹ |

---

# PHẦN 4: CÂU HỎI MỞ & RỦI RO CHO AGENT

## 4.1. Kỹ thuật
- Chọn Phaser 4 hay PixiJS + custom loop cho art style nặng VFX này? (Phaser tiện scene/input, Pixi linh hoạt hơn cho custom shader).
- Colyseus vs Nakama vs tự viết cho 50 CCU/zone?
- Có cần backend riêng cho asset pipeline (CDN, versioning, nén texture tự động)?
- Giới hạn skeletal instance cùng lúc trên mobile tầm trung (iOS Safari ~200MB WebGL) là bao nhiêu?

## 4.2. Art & Animation
- Tỷ lệ chính xác giữa **KV/立绘 (Live2D)** và **in-game (Spine)** nên là bao nhiêu % ngân sách art?
- Nên dùng **Spine (trả phí)** hay **LoongBones/DragonBones (miễn phí, có AI)** cho MVP?
- Dynamic portrait cho UI/NPC: WebM alpha hay WebP/AVIF sequence frame? Cái nào nhẹ hơn trên iOS Safari?
- Shader nước cho thủy long: viết bằng GLSL qua Phaser pipeline hay dùng spine shader mặc định? Ngân sách draw call cho VFX?
- Làm sao để tách layer AI-generated art sạch (inpaint phần bị che) để animate Live2D/Spine mà không bị nhoè?

## 4.3. Vận hành & Rủi ro
- **Scope creep:** Có nên hạ xuống "co-op online 2–10 người" trước khi làm MMORPG đầy đủ?
- **Chi phí server 24/7:** Phương án VPS giá rẻ / free tier nào phù hợp?
- **Anti-cheat:** Server-authoritative + rate-limit đủ cho MVP?
- **Pháp lý:** Nếu có shop/nạp tiền, cần lưu ý thuế, điều khoản, cổng thanh toán.
- **Nhân lực:** Dự án cá nhân/nhóm nhỏ có đủ sức làm animation hybrid + 50 CCU? Có cần thuê ngoài phần Live2D/Spine?

---

# PHỤ LỤC: CHECKLIST TRIỂN KHAI NHANH

- [ ] Chốt engine client (Phaser 4 / Pixi) + kiểm tra Spine runtime tương thích.
- [ ] Dựng Phase 0: Node + Colyseus + Postgres + Redis + auth; client 2 người di chuyển.
- [ ] Khóa Palette + Style Guide (Guofeng Semi-Realistic Painterly) trong tài liệu riêng cho artist.
- [ ] Làm 1 nhân vật mẫu theo đúng ảnh tham chiếu: tách 8 layer, rig Live2D (KV) + Spine (in-game LOD) + thủy long VFX.
- [ ] Benchmark mobile tầm trung: 50 CCU, 1 zone, đo FPS, RAM, draw call, thời gian tải.
- [ ] Xây hệ thống Skin/换装 trên skeleton dùng chung.
- [ ] Thiết lập LOD rules: Animation LOD, VFX LOD, Texture LOD.
- [ ] Load test trước khi mở, backup DB định kỳ, monitoring.