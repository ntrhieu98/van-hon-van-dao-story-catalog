# Prompts & Đặc tả kỹ thuật (Game Tiên Hiệp 2.5D)

> **Chỉ để tham khảo.** Hướng vẽ theo [AGENTS.md](../../AGENTS.md#cách-vẽ-nhân-vật-và-trang-bị); chỗ nào khác nhau thì theo `AGENTS.md`.

## 1. Prompt mở rộng hệ thống trang bị (12 ô)
```text
Mở rộng hệ thống trang bị (Equipment) và cấu trúc asset cho nhân vật tiên hiệp 2.5D theo chuẩn sau:

1. Schema & Equipment Slots (12 ô):
- Visual Slots (hiển thị trực tiếp trên nhân vật - 4 ô): weapon (vũ khí chính), robe (áo/quần/đai gộp chung), headwear (nón/mão/trâm), back (phi kiếm/pháp bảo/cánh sau lưng).
- Stat-only Slots (chỉ hiện icon 2D trong túi đồ, tính chỉ số - 8 ô): offhand (phụ khí/trận bàn), belt (yêu đới), bracer (hộ uyển), boots (hài/ủng), ring1, ring2, necklace (hạng liên), pendant (ngọc bội/bùa hộ mệnh).

2. Ràng buộc Asset & Render:
- Tách rời layer nhân vật theo tư thế chuẩn 2.5D (A-pose, góc 3/4 là chính, căn chung điểm pivot ở chân đế).
- Không gộp VFX phát sáng, hào quang hay bệ đá vào sprite/part gốc; tách VFX thành layer riêng để bật/tắt theo trạng thái (idle / vận công / chiến đấu).
- Chuẩn hóa đường dẫn asset icon 2D và visual part theo slot + itemId, có fallback mặc định nếu item không có visual part.

3. Deliverable:
- Tạo data schema/types (TypeScript) cho Item & EquippedSlots.
- Tạo UI bảng trang bị 12 ô quanh khung preview nhân vật.
- Viết hàm resolveRenderLayers(equipped) trả về đúng thứ tự lớp vẽ (back -> body -> robe -> headwear -> weapon -> vfx).
```

## 2. Prompt khóa bảng màu phong cách Tiên Nghịch
```text
Áp dụng bảng màu phong cách Tiên Nghịch (tông lạnh, cô tịch, tương phản cao) cho toàn bộ game 2.5D:
- Map: hạ bão hòa (20-35%), dùng đá xám lạnh (#3A434A), xanh chàm tối (#25272E), sương bạc (#A7B6BD).
- Nhân vật: bảng màu tối giản trắng ngà / đen mực / xanh lam trầm, thêm rim light lạnh (#9AD8E8).
- VFX: luôn kết hợp lớp khói tối phía dưới (Multiply/Normal) + lõi sáng gắt phía trên (Additive). Phân màu theo công pháp: Cực Cảnh/Huyết Lôi (#E61E2A), Hồn Phách (#2AE8A0 + khói đen #16161C), Thiên Lôi (#A259FF), Kiếm Ý (#5CE1FF).
```

## 3. Prompt thiết lập Animation Controller
```text
Thiết lập hệ thống Animation Controller chuẩn cho nhân vật tiên hiệp 2.5D (6 class: sword, sabre, bow, staff, fan, spear):

1. State Machine (giữ đồng nhất tên state):
- Shared states: idle, meditate, move, dash, hit, die.
- Combat states (override theo weaponType): attack_1, attack_2, attack_3, skill_cast.
- Transition cơ bản: idle <-> move; dash có thể ngắt (cancel) phase recovery của attack/skill; hit ưu tiên trừ khi đang cast skill có super armor; die khóa input.

2. Hướng nhìn (Directional Facing):
- Hỗ trợ 5 góc mặt trước theo sheet: left, front_left, front, front_right, right (kèm tùy chọn fallback sang 2 góc 3/4 + mirror ngang nếu config mirrorMode = true).
- Luôn căn chung anchor/pivot tại tâm chân đế để không bị giật hình khi chuyển hướng hoặc chuyển state.

3. Timeline & Event Trigger (tách rời VFX khỏi sprite):
- Mỗi attack/skill chia 3 pha (startup, active, recovery) kèm bảng frame event: onVfxCharge, onVfxStrike, onHitCheck, onSfxPlay.
- Không gắn cứng hiệu ứng phát sáng vào frame gốc; controller phát event để VFX manager và Sound manager xử lý độc lập theo màu công pháp (Tiên Nghịch palette).

4. Deliverable:
- Tạo AnimationConfig & StateMachine schema (TypeScript/JSON) gồm timing mẫu cho 6 loại vũ khí.
- Viết controller quản lý chuyển đổi state, facing direction, tốc độ phát (playbackSpeed theo chỉ số Tốc đánh) và bắn event đúng frame active.
```

## 4. Prompt tạo Character Sheet chuẩn (tham chiếu image generation)
```text
2.5D xianxia game character turnaround sheet (front, 3/4 view, back view), neutral A-pose standing straight, plain flat grey background, no floor pedestal, no magic circle, no glowing VFX, no floating swords, clean cel-shaded anime game art style, consistent proportions, aligned head and feet, weapons drawn separately on the side.
```
