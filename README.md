# Vạn Hồn Vấn Đạo — repo cốt truyện và catalog

Repo này giữ cốt truyện (`docs/story/`) và catalog hình để xem và duyệt. Game chạy ở repo [van-hon-van-dao](https://github.com/giathanh/van-hon-van-dao).

> Repo và hình đang công khai để thử nghiệm. Nguồn gốc các sprite cũ (`assets/muse/reference/`) chưa được xác minh. Xem [Bản quyền hình](catalog/PROMPT-VA-CONG-NGHE-HINH-CATALOG.md#bản-quyền-hình).

[Bàn giao cho Claude theo ngày](handoff/README.md)

## Bắt đầu sau khi clone

**Chỉ dựng catalog thì cần Node.js, không cần cài skill.** Nếu tiếp tục công việc của Claude hoặc Codex, mở thư mục gốc repo, đọc [AGENTS.md](AGENTS.md) và [bản bàn giao mới nhất](handoff/README.md). [CLAUDE.md](CLAUDE.md) dẫn tới cùng bộ quy tắc.

### Thành phần có sẵn

| Việc | Dùng gì |
|---|---|
| Kiểm mạch truyện | Skill Claude [`/story-stage-review`](.claude/skills/story-stage-review/SKILL.md) đi cùng repo. Xem trạng thái trước khi sửa để giữ các giai đoạn đã khóa. |
| Vẽ và kiểm hình | Repo có agent Codex [`ve_hinh`](.codex/agents/ve-hinh.toml) và agent Claude [`kiem-hinh`](.claude/agents/kiem-hinh.md). Codex cần có công cụ tạo ảnh và skill hệ thống [`imagegen` của OpenAI](https://github.com/openai/skills/tree/main/skills/.system/imagegen). Chỉ chép `SKILL.md` sẽ không cấp quyền tạo ảnh. |
| Đánh giá và bàn giao | Claude kiểm theo [12 tiêu chí Studio](AGENTS.md#studio-game-review-đồ-họa). Cả hai dùng [quy trình bàn giao của repo](AGENTS.md#tự-động-bàn-giao), bỏ qua skill `handoff` cài chung. |

### Bộ skill bổ sung theo công việc

Chọn dòng phù hợp. Các lệnh dùng [CLI Skills](https://github.com/vercel-labs/skills) qua `npx`. Cờ `-g` cài cho người dùng hiện tại, ngoài thư mục repo. Nếu chỉ dùng một agent, giữ tên đó sau `-a`.

| Công việc | Repo nguồn và skill |
|---|---|
| Sprite, hiệu ứng, giao diện và chơi thử bản web | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) · `create-game-assets`, `game-visuals`, `game-feel`, `game-ui-ux`, `web-game-playtest` |
| Kiểm thay đổi, tìm nguyên nhân lỗi, thống nhất thuật ngữ | [mattpocock/skills](https://github.com/mattpocock/skills) · `code-review`, `diagnosing-bugs`, `domain-modeling` |
| Quản lý workspace và automation khi dùng Orca | [stablyai/orca](https://github.com/stablyai/orca) · `orca-cli`. Cài skill không tự bật [vòng tự động](AGENTS.md#vòng-tự-động). |

```sh
npx skills add gamedev-skills/awesome-gamedev-agent-skills -g -a claude-code codex -s create-game-assets game-visuals game-feel game-ui-ux web-game-playtest
npx skills add mattpocock/skills -g -a claude-code codex -s code-review diagnosing-bugs domain-modeling
npx skills add stablyai/orca -g -a claude-code codex -s orca-cli
```

### Kiểm tra trước khi nhận việc

Chạy từ thư mục gốc. Lệnh đầu liệt kê các skill cài ở cấp người dùng. Lệnh thứ hai kiểm tra riêng dữ liệu của skill đi cùng repo.

```sh
npx skills list -g
node .claude/skills/story-stage-review/scripts/stage.mjs --status
```

Để kiểm ảnh, chuẩn bị Python 3 và Pillow. Một số script cắt và đo dùng thêm NumPy và OpenCV. Nếu bàn giao dẫn tới ảnh thử bị thiếu, cần quyền đọc [kho drafts riêng tư](https://github.com/ntrhieu98/van-hon-van-dao-art-drafts/releases) và khôi phục theo hướng dẫn của bản phát hành tương ứng. Dùng GitHub CLI (`gh auth status`) để kiểm tra đăng nhập trước khi tải hoặc làm việc với [issue](docs/agents/issue-tracker.md).

Mở phiên mới của agent ghi ở dòng **Người nhận** và nhắn “Đọc handoff mới nhất rồi tiếp tục.”

## Dựng catalog

Dựng catalog từ ảnh có sẵn chỉ cần Node. Chạy thêm `node tools/build-catalog.mjs --imagegen` để tạo bản duyệt riêng, chỉ được trên máy có [hình chưa duyệt](#hình-chưa-duyệt). Xem [hướng dẫn cắt sheet mới](assets/imagegen/README.md).

```sh
node tools/build-catalog.mjs          # kiểm tra rồi ghi catalog/van-hon-van-dao-catalog-tong.html
node tools/build-catalog.mjs --check  # chỉ kiểm tra, báo lỗi nếu HTML chưa được dựng lại
```

File HTML được sinh ra nên không lưu vào git: clone về thì chạy lệnh đầu để có. Đừng sửa tay. Có lỗi thì script dừng và không ghi file.

### Bản thử V5

Giải nén gói riêng `V5-Catalog.zip` theo [bàn giao V5](handoff/2026-12-31/kiem-catalog-v5.md) bên ngoài repo. Đường dẫn `../V5` trỏ đến thư mục chứa `art/`, `sprites.json` và `prompts.json`. Mở `index.html` trong đó để xem Diễn võ, Danh mục, Túi đồ và Ngoại truyện ngoại tuyến.

```sh
node tools/build-v5.mjs ../V5          # dựng lại index.html và catalog.json
node tools/build-v5.mjs ../V5 --check  # đối chiếu với dữ liệu truyện, VFX và bảng B7
```

## Sửa ở đâu

| Muốn sửa | Sửa ở |
|---|---|
| Cốt truyện, thông số nhân vật, sự kiện, thế lực, võ hồn, timeline | `docs/story/` |
| Sprite của nhân vật có tên, nhãn hiện diện theo chương | `data/characters.json` |
| Quần chúng | `data/crowds.json` |
| Thời hạn sự kiện thế giới (tóm tắt tay từ docs) | `data/world-event-durations.json` |
| Nội dung khác của 19 mục | `data/sections/*.html` |
| Prompt, seed, trạng thái duyệt của hình sinh mới | `data/prompts.json` |
| WebP đã duyệt | `assets/muse/<loại>/`, ưu tiên `assets/imagegen/<loại>/` khi trùng mã |
| Hình cũ chưa vẽ lại, vẫn nhúng vào catalog | `assets/muse/reference/<loại>/` |
| Bản cũ đã có hình mới thay, chỉ để tham khảo | `assets/muse/reference/replaced/`, chỉ có trên máy, không lưu vào git; script dựng catalog không đọc |
| Nguồn hình và âm thanh cũ | [Bộ gốc Muse và kho đối chiếu](assets/muse/README.md) |
| Sheet mới và trang duyệt riêng | [Bộ ImageGen](assets/imagegen/README.md) |

Trong `data/sections/`, gọi ảnh bằng `<img data-img="tên-ảnh">`. Dòng `<!-- gen:tên -->` là chỗ script chèn bảng sinh từ docs.

Script kiểm: đủ 45 thẻ mỗi chương, nhân vật khớp chương, sprite không trùng, ảnh thiếu/thừa/giống hệt nhau, ID có trong docs, anchor và link ngoài. Script chỉ kiểm phần đầu và độ dài file ảnh, nên vẫn cần mở catalog bằng trình duyệt để chắc ảnh hiện được.

## Vẽ hình mới

Nhân vật và chân dung ưu tiên [ImageGen, dự phòng Muse](catalog/PROMPT-IMAGEGEN-MUSE.md). Xem [trạng thái bộ mới](assets/imagegen/sheets/characters/README.md) và [bộ Muse gốc](assets/muse/sheets/README.md).

Khi duyệt ảnh ImageGen, đặt WebP cùng mã vào `assets/imagegen/<loại>/`. Giữ nguyên bản trước trong `assets/muse/` để đối chiếu. Chỉ đưa ảnh vào bản phát hành game sau khi kiểm tra trên thiết bị.

### Hình chưa duyệt

Repo này công khai và lịch sử git không xóa được, nên hình chưa duyệt không commit vào đây. `.gitignore` đã chặn các thư mục đó. Bản sao lưu là các bản phát hành của repo riêng tư `van-hon-van-dao-art-drafts`, cách khôi phục ghi trong README ở đó. Hình nào được chủ dự án duyệt thì thêm ngoại lệ vào `.gitignore` và commit riêng hình đó.

## Công nghệ

### Repo này: làm hình và dựng catalog

| Việc | Công nghệ |
|---|---|
| Dựng và kiểm catalog | Node, không thư viện ngoài (`tools/build-catalog.mjs`) |
| Dữ liệu | JSON trong `data/`, frontmatter YAML trong `docs/story/` |
| Trang catalog | Một file HTML/CSS/JS thuần, ảnh WebP nhúng base64, mở offline được |
| Vẽ sprite | ImageGen, do Codex vẽ. ComfyUI đã gỡ ngày 30/12/2026 |
| Chuyền bàn giao giữa Claude và Codex | Python có sẵn và automation của Orca (`tools/handoff-bot.py`), luật ở [AGENTS.md](AGENTS.md#vòng-tự-động) |
| Sửa issue của repo game | Python có sẵn, `gh` và automation của Orca (`tools/issue-bot.py`), luật ở [docs/agents/issue-bot.md](docs/agents/issue-bot.md) |

### Repo game: chạy game

| Việc | Công nghệ |
|---|---|
| Client | Phaser 4, Vite 8, TypeScript |
| Server | Colyseus 0.18, Express 5 |
| Cơ sở dữ liệu | PostgreSQL |
| Hình | Atlas WebP nạp theo bản đồ |

### Animation

| Đối tượng | Cách làm |
|---|---|
| Nhân vật người chơi | Tách lớp và rig nhẹ: một base body, thay tóc, mặt, giáp, vũ khí, thời trang, nhuộm màu |
| NPC, quần chúng | Pose procedural từ một sprite tĩnh (`poses.ts`) |
| Boss, hồn thú quan trọng | Sheet khung hình vẽ bằng ImageGen |
| Skill | Tween và particle (`skill-fx.ts`) |

Hình và animation làm ở repo này; game chỉ nạp atlas và phát. Chi tiết: [công nghệ cho 2 repo](catalog/CONG-NGHE-2-REPO-CATALOG-VA-GAME.md), [chốt animation](catalog/CHOT-ANIMATION-HUONG-LAI.md).

## Đã áp dụng tới đâu

So với [cấu trúc thư mục](catalog/CAU-TRUC-THU-MUC-REPO-CATALOG.md) và [công nghệ cho 2 repo](catalog/CONG-NGHE-2-REPO-CATALOG-VA-GAME.md):

| Phần | Tình trạng |
|---|---|
| `data/`, `assets/`, `tools/`, HTML sinh từ dữ liệu, script nghiệm thu | Đã có |
| `maps`, `beasts`, `quests`, `skills`, `items` dạng JSON | Chưa, còn là HTML trong `data/sections/` |
| `canon/` | Không cần, `docs/story/` nằm ngay trong repo |
| Atlas, `asset-pack-vX.zip`, manifest | Chưa. Chưa sprite nào được duyệt và rõ license; ảnh ở đây chỉ là bản thu nhỏ |
| Vẽ bằng ComfyUI | Đã gỡ ngày 30/12/2026. `data/prompts.json` giữ lại nguồn gốc các hình đã vẽ |
| [Animation hướng lai](catalog/CHOT-ANIMATION-HUONG-LAI.md): part nhân vật người chơi, sheet cho boss và hồn thú quan trọng | Chưa, cần chốt base body và điểm neo trước |
| Dung lượng hình | Giữ riêng PNG nguồn, WebP duyệt và bản đã chốt. Kiểm tra dung lượng trước khi phát hành. |
