## Agent skills

### Issue tracker

Issues about story and catalog live in GitHub Issues of `ntrhieu98/van-hon-van-dao-story-catalog`; issues about game code go to `giathanh/van-hon-van-dao`, see "Phạm vi repo và issue cho source game" below. Both use the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Domain docs

Single-context layout (`GLOSSARY.md` + `docs/adr/` at the repo root). See `docs/agents/domain.md`.

### Catalog

`catalog/van-hon-van-dao-catalog-tong.html` is generated: never edit it by hand. Edit `data/`, `assets/` or `docs/story/`, then run `node tools/build-catalog.mjs`. See `README.md`.

## Phân công Claude và Codex

| Agent | Nhiệm vụ | Không làm |
|---|---|---|
| **Codex** | Tạo ảnh bằng ImageGen: vẽ sheet, vẽ lại hình lỗi, tách nền và cắt sprite. | Tạo issue. Có đề xuất thì ghi vào bản bàn giao. |
| **Claude** | Tổng hợp, kiểm tra hình và catalog, lên ý tưởng, viết prompt và yêu cầu vẽ, tạo issue. | Tạo hoặc vẽ lại ảnh, kể cả gọi Codex hay ComfyUI để vẽ. Cần hình thì giao Codex. |

- Chỉ chủ dự án duyệt hình. Chưa duyệt thì không ghi đè bộ đang dùng, không phát hành và không commit vào repo này, kể cả bằng `git add -f`. Xem mục "Hình chưa duyệt" trong `README.md`.
- Người dùng giao trực tiếp việc khác với bảng trên thì làm theo người dùng.

### Cách vẽ nhân vật và trang bị

Áp dụng khi Codex vẽ, hoặc Claude viết yêu cầu vẽ, cho người chơi, NPC, nhân vật story và trang bị. Chủ dự án duyệt cách này ngày 30/12/2026 qua [mẫu nam B7](handoff/2026-12-29/ve-lai-nhan-vat.md). Rig cắt mảnh từng tay chân và 3D đã bị từ chối, không dùng lại.

Trước khi vẽ hoặc viết prompt, mở [bảng ảnh mẫu](assets/imagegen/mau/README.md) để lấy khung xương từng động tác và mẫu chiêu theo hình. Thiếu ảnh thì chạy `python3 tools/build-mau.py`.

1. **Tỉ lệ và góc:** người lớn cao 3,5 đầu, cho phép 3,3–3,7. Vẽ một góc chéo ba phần tư quay sang phải, dùng cho mọi hướng; hướng trái lật gương. Trong game người cao 24% màn hình.
2. **Đầu vẽ một lần,** dùng cho mọi dáng, chỉ đặt vị trí và xoay nhẹ. Đuôi tóc là lớp riêng sau đầu.
3. **Thân vẽ liền cho từng dáng:** cổ, tay, chân và áo nằm chung một hình. Không cắt khớp, không uốn bằng script. Ít dáng, dáng nào tô đen cũng đọc được.
4. **Bảng khung đi kèm:** `khung.csv` ghi thời gian, vị trí và góc đầu, điểm nắm, góc vũ khí, chân chạm đất. Vũ khí đặt theo bảng này, không căn bằng mắt.
5. **Trang bị:**
   - Vũ khí vẽ một hình, đặt vào điểm nắm; ngón tay ôm cán là lớp trên cùng. Món cùng kiểu nắm dùng lại thân có sẵn.
   - Áo đổi màu, hoa văn trên phom có sẵn. Phom mới phải vẽ lại thân ở mọi dáng và phải được chủ dự án đồng ý trước.
6. **Người khác B7** chỉ lấy tỉ lệ, nét, ánh sáng và cách ghép. Mặt, tóc, áo, tuổi, vóc dáng theo hồ sơ của người đó.
7. **Một mẫu đạt rồi mới nhân ra.** Đạt [Studio review](#studio-game-review-đồ-họa), nhất là câu 2, 3, 4 và 9, thì mới làm hàng loạt.

### Studio game review đồ họa

Mọi hình nhân vật, quái, thú cưỡi, vũ khí, chiêu, map và giao diện phải qua bước này trước khi Claude ghi đạt hoặc giao chủ dự án duyệt. Phiên chính của Claude tự làm, nhìn như một studio game chứ không chỉ đọc số đo. Script đo đạt mà mắt thấy xấu thì là chưa đạt.

Xem GIF ở cỡ trong game (người cao 90 px), tốc độ thật rồi chậm ¼, trên nền map. Trả lời từng câu áp dụng được:

1. **Sống động:** đứng yên có thấy ngay đang thở không, hay cứng như tượng?
2. **Dáng:** tự nhiên, có thần thái chưa, hay khép nép, đối xứng như ảnh thẻ? Xếp mọi dáng của mọi động tác cạnh nhau: có nhận ra ngay cùng một người, cùng cỡ đầu, cùng tay chân, cùng áo không?
3. **Chuyển động:** đi, tung chiêu, đánh có lấy đà, dồn lực, thu về không? Chỗ nối giữa các động tác có giật không? Lúc đi, tay có vung cả ra trước lẫn ra sau thân, ngược nhịp với chân, khuỷu gập và cổ tay thả lỏng không, hay chỉ là một hình tay xoay quanh vai? Tay còn lại có vung theo không, hay ghim một chỗ như giấu sau lưng; nhìn ngang có thấy đủ hai tay không? Chạy trong game, chân trụ có bám đất hay trượt, hông và đầu có nhún theo bước không, hay thân trên đứng im trên đôi chân? Chạy cầm vũ khí, món đó có giữ thế ổn định theo tay không, hay vung vẩy, vạch vệt như đang đánh? Chuyển động có gọn, ít dáng mà rõ, tóc và vải chỉ đung đưa nhẹ không, hay nội suy quá mượt, mọi thứ cùng uốn như 3D?
4. **Trang bị:** Khi đổi góc hoặc tư thế, chiều dài vũ khí theo tỉ lệ người đứng và điểm nắm trên cán có giữ nguyên sau khi tính phối cảnh không? phóng to bàn tay, cán có đi xuyên qua lòng tay và ngón có ôm vòng không, hay là nắm đấm đặt cạnh cán? Mu bàn tay có quay đúng phía không: tay buông cầm ngang thì mu ở trên, ngón ôm xuống dưới? Vũ khí có đi theo tay, tự nhiên ở mọi hướng quay không? Đặt cạnh Đạo Ảnh cùng loại vũ khí: thế cầm có hợp món đó, mũi có hạ theo sức nặng, cỡ và nét có liền với người không, hay như dán vào? Mũi kiếm, mũi đao, ngòi bút có chỉ về phía mặt đang nhìn không, hay ngược ra sau; ảnh mẫu nhìn hướng khác thì đã lật gương cả thế cầm chưa? Vũ khí có đủ to để nổi bật ở 90 px không, có hiệu ứng riêng của món ôm theo lưỡi hoặc cán chứ không phải đốm sao rải chung không? Đặt cạnh cả mẫu B5 và V4 cùng món: lưỡi đao có quay cạnh sắc xuống đất và mũi vểnh ra ngoài khi đi và đánh, chỉ vác lên vai khi đứng nghỉ không, quạt xếp có cầm ngay chốt chứ không mọc thêm cán, bút dài 0,69 người có bắt chéo trước thân, tay phía sau buông nắm giữa cán, đuôi vểnh sau tay, ngòi chúc xuống ra phía trước theo ảnh chủ dự án gửi 29/12/2026 không, hay dựng lên trong nắm đấm như cầm đuốc? Cung lúc đứng nghỉ có hạ thấp, gần ngang trước đùi, tay nắm đúng giữa, theo bản `b6-ao-vai-29-6` chủ dự án đã chọn không? Quạt có nằm trước ngực, tay gần trục giữa thân không, hay lơ lửng ngoài người? So cả với ảnh game thật, trước hết là Where Winds Meet rồi game tiên hiệp Trung Quốc, không chỉ với mẫu trong dự án. Tô đen toàn hình, áo có ra dáng tu tiên (vạt nhiều lớp dài, tay áo rộng, dải lụa, một điểm linh khí) như phim Tiên Nghịch không, hay chỉ là võ phục cổ trang thêm hoa văn?
   Khi bắn cung, tay trước có giữ chắc giữa cung, tay sau có kéo dây cùng đuôi tên về sát má, rồi mở ngón đúng lúc tên rời dây ở cả hai hướng không?
5. **Thú cưỡi:** thân có duỗi và uốn lượn, quay đúng hướng đi, người có ngồi trên lưng không?
6. **Đồng bộ:** màu, nét, cỡ đầu, ánh sáng có khớp mẫu đã duyệt và các hình đứng cạnh không?
7. **Nổi bật:** ở cỡ nhỏ có nhận ra ngay là ai, đang làm gì, và tách khỏi nền không? Chụp trong game đặt cạnh hình vẽ gốc: có còn nhận ra cùng gương mặt, tóc, áo không, hay nhỏ và vỡ nét như pixel?
   Khi so bốn vai chính ở 90 px, tà áo, tóc và dáng đứng có gợi chất tu tiên mà vẫn đúng thân phận từng người không? Khi che tóc và trang sức, gương mặt, vai và bàn tay của các nhân vật nữ có nét nữ tính riêng, còn phân biệt được Thanh Y, Chiêu Nguyệt và nữ mặc định không?
8. **Chiều sâu và tiếp đất:** Khi đi trước và sau đạo cụ, lớp che có đúng không? Bóng có bám chân trụ và cùng hướng sáng với map không? Texture tóc, áo và giày còn rõ trên nền sáng và tối ở 90 px không? Áo tối màu còn thấy nếp vải và tách khỏi quần trên nền đá, nền đêm không?
9. **Thay đồ:** Đổi áo và vũ khí khi đứng, đi và đánh có làm hở thân, xuyên tóc, lệch tay hoặc sai thứ tự lớp không?
10. **Chiêu và giao diện:** Vệt chiêu có xuất phát đúng nhịp tay, tách lớp trước sau, đủ lớn mà vẫn thấy mục tiêu và cảnh báo không? Có nhận ra công dụng từ icon 40 px khi che tên và phủ hồi chiêu không? Hình, màu và hướng có nhất quán với hiệu ứng trên map không?
   Các lớp chiêu có độ sâu và lệch nhịp khi tụ, phóng, chạm và tan không? Độ phủ ở đỉnh có đủ rộng so với bản trước, còn thấy người, hướng đánh và cảnh báo trên cả màn hình ngang lẫn dọc không?
   Riêng tuyệt kỹ, chủ dự án chê "chưa đủ wow" ngày 30/12/2026: Bỏ màu và tô đen tám khung đỉnh, còn đoán ra từng chiêu không, hay cùng một vòng tròn dưới đất đổi màu? Vật chính có cao từ 60% màn hình không? Người có thế riêng đang làm chủ chiêu không, hay ngồi thiền nhỏ xíu ở giữa? Có một khoảnh khắc nín lại rồi nổ, và có để lại dấu trên mặt đất sau khi đánh không?
11. **Màu và ánh sáng:** Chiêu không dùng VFX thủy mặc (chủ dự án bỏ ngày 31/12/2026). Cảnh xa, mặt đất và người có tách rõ bằng sắc độ không? Lúc tụ, phóng, chạm và tan, có thấy màu đậm, màu chính, cạnh sáng và ánh hắt đúng hướng mà không cháy trắng mục tiêu không?
12. **Cân đối và sắc nét:** Tỉ lệ đầu, vai, thân và chân có nhất quán với mẫu riêng của nhân vật qua các hướng và khi thay đồ không? Trọng tâm có chuyển đúng theo chân trụ và sức nặng vũ khí không? Ở 90 px trên nền sáng và tối, có phân biệt được mặt với tóc, tay với cán, hai chân với bóng mà viền không rung hoặc nhòe khi chuyển động không?

Ghi kết quả vào bản bàn giao: câu nào chưa đạt, ở hướng và khung nào, cần sửa ra sao. Có câu chưa đạt thì giao lại Codex, chưa đưa chủ dự án. Chưa xem được trong game thì ghi rõ là chưa kiểm. Chủ dự án chê điểm nào chưa có ở trên thì thêm vào danh sách này.

### Tự động bàn giao

Gặp một trong các trường hợp sau thì viết bản bàn giao ngay trong lượt đó, không chờ người dùng nhắc:

| Khi nào | Ai viết | Làm gì |
|---|---|---|
| Claude phát hiện hình lỗi, thiếu hình hoặc cần vẽ lại | Claude | Tìm issue trùng, tạo issue ở repo catalog nếu chưa có, rồi giao Codex. |
| Codex vẽ xong, bị chặn, hoặc thấy việc ngoài phần vẽ | Codex | Giao Claude kiểm tra hoặc tạo issue. |
| Người dùng muốn chuyển việc cho agent hay phiên khác, hoặc phiên dừng khi việc còn dở | Agent đang làm | Giao phần còn lại. |

Không cần bàn giao khi chỉ trả lời câu hỏi, hoặc agent đang làm tự xong được việc trong phiên. Issue ở repo game vẫn theo mục "Phạm vi repo và issue cho source game": liệt kê rồi chờ người dùng.

1. Đọc bản mới nhất từ `handoff/README.md`. Việc nào trong đó chưa xong thì chuyển sang bản mới, không để mất.
2. Lưu bản cũ vào `lich-su/`, viết bản mới và cập nhật liên kết theo mục "Cập nhật" của file đó.
3. Bản mới ghi: ai nhận, việc cần làm, link issue, tiêu chí hoàn thành, đã kiểm và chưa kiểm gì, tệp nào không được ghi đè. Giao việc vẽ thì thêm ảnh mẫu, prompt và nơi lưu bản thử. Codex giao lại hình thì kèm prompt đã dùng.
4. Cập nhật bảng "Việc và trạng thái" trong `handoff/README.md`: việc vừa giao là `Đang làm`, việc mới thêm một dòng, việc `Xong` thì xóa ở lần giao sau. Có việc `Sẵn sàng` cho cùng người nhận thì đưa luôn vào bản mới.
5. Dẫn link tới tài liệu có sẵn thay vì chép lại. Repo công khai nên không ghi token, email, tài khoản hay đường dẫn trên máy.
6. Báo người dùng link bản bàn giao và câu cần nhắn cho agent nhận: "Đọc handoff mới nhất rồi tiếp tục." Không tự gọi agent kia, không tự commit hay push, trừ khi đang chạy trong [vòng tự động](#vòng-tự-động).

Làm theo các bước này thay cho skill `handoff` cài chung trên máy: skill đó không tự kích hoạt và lưu ra ngoài repo.

### Chia việc cho subagent

Mỗi phiên nhận bàn giao có từ ba nhân vật hoặc ba chiêu độc lập trở lên thì chia cho subagent chạy song song, tối đa ba agent cùng lúc. Đây là yêu cầu trực tiếp của người dùng, không cần hỏi lại.

| Việc | Ai làm | Model |
|---|---|---|
| Đo, cắt khung, đổi cỡ, làm GIF, dựng catalog | Script, không dùng agent | |
| Tìm tệp, tra truyện hoặc code ở nhiều nơi | Claude: `Explore`. Codex: `explorer` | `haiku`. `gpt-6-luna`, mức `high` |
| Kiểm hình | Claude: `kiem-hinh`, mỗi agent ba nhân vật hoặc ba chiêu | `sonnet` |
| Vẽ hình | Codex: `ve_hinh`, mỗi agent một nhân vật hoặc một chiêu | `gpt-6.2-sol` |
| Viết prompt, chốt đạt hay chưa, viết bàn giao, tạo issue, `ship` | Phiên chính | Model của phiên |

- **Không chia** khi có dưới ba phần, khi phần sau cần kết quả phần trước, hoặc khi đang thử cách vẽ mới: phiên chính làm xong một mẫu đạt rồi mới chia phần còn lại.
- **Lời giao ngắn:** chỉ đưa dòng việc của phần đó, tiêu chí, đường dẫn ảnh và thư mục lưu. Không bảo subagent đọc cả bàn giao hay lịch sử.
- **Kết quả ngắn:** tối đa năm dòng mỗi phần, chỉ ghi lỗi và đường dẫn, không gửi lại ảnh.
- **Kiểm lại:** phiên chính tự mở ảnh của phần được báo `ĐẠT` hoặc `NGHI`, vì bỏ sót lỗi tốn thêm cả một vòng vẽ. Phần `CHƯA ĐẠT` có vị trí lỗi rõ ràng thì không cần mở lại.
- **Tránh ghi đè nhau:** mỗi subagent chỉ ghi vào thư mục của nó. Chỉ phiên chính sửa `handoff/`, tạo issue và chạy `ship`.

### Vòng tự động

Hai automation của Orca, `Handoff bot: Codex` và `Handoff bot: Claude`, mỗi phút hỏi `tools/handoff-bot.py` một lần. Bàn giao mới nhất gửi cho ai thì agent đó được gọi, khi không còn agent nào làm việc trong repo này. Người dùng đã cho phép vòng này tự commit, mở PR và merge bằng lệnh `ship`. Lượt chạy tự động ghi rõ "Vòng tự động" trong lời nhắc và theo thêm các luật sau:

- Bản bàn giao phải có dòng `**Người nhận: Codex.**`, `**Người nhận: Claude.**`, `**Người nhận: Chủ dự án.**` hoặc `**Người nhận: Không ai.**`. Ngay sau đó ghi `**Trạng thái: Sẵn sàng.**`; ghi `Bị chặn`, `Chờ duyệt` hoặc `Xong` thì bot không gọi ai. Sửa `handoff/README.md` sau cùng, khi mọi tệp khác đã xong.
- Không hỏi người dùng giữa lượt. Việc cần họ quyết thì gom vào một bản giao Chủ dự án, viết để họ trả lời được bằng một câu.
- Claude kiểm chưa đạt thì giao lại Codex. Cùng một lỗi sửa ba lần chưa được thì giao Chủ dự án.
- Khi không còn gì để vẽ hoặc sửa, Claude giao Chủ dự án duyệt hình một lần, kèm link ảnh so sánh. Không agent nào được tự duyệt.
- Chủ dự án duyệt trong chat thì Claude ghi vào `handoff/duyet.md`: dòng `` - `đường/dẫn/` · ngày · nguyên văn câu duyệt ``. Sau đó mới giao Codex thay bộ đang dùng, và Claude thêm ngoại lệ vào `.gitignore`. Lượt tự động không được thêm dòng vào tệp này.
- Riêng V4: từ 30/12/2026 code V4 được merge dần vào `main` của repo game, phần thiếu bổ sung sau. Cùng ngày chủ dự án chốt **V4 thay V3 làm đồ họa chính thức**: issue và hình mới đều làm theo V4, chỗ chưa có hình V4 thì tạm dùng V3. Hình V4 vẫn cần chủ dự án duyệt từng bộ mới được đưa lên repo, `ship` hay vào gói hình của game. Theo [bảng chia phase](handoff/2026-12-28/phase-v4.md).
- Chỉ Claude chạy `ship`, vào hai lúc: ngay sau khi viết bản giao Chủ dự án (chỉ tài liệu và script), và khi bộ đã duyệt được thay và kiểm xong (cả hình). Viết commit message tiếng Anh vào một tệp tạm rồi chạy `python3 tools/handoff-bot.py ship TỆP_MESSAGE ĐƯỜNG_DẪN...`, liệt kê đúng đường dẫn mình đã sửa. Lệnh này kéo `main`, dựng catalog, chặn hình chưa duyệt và thông tin riêng tư, rồi commit, mở PR và merge. Nó báo lỗi thì sửa nguyên nhân, không merge bằng cách khác.
- Merge xong lần cuối thì viết bản `**Người nhận: Không ai.**` và `ship` bản đó. Vòng dừng tại đây.

Bot không đọc usage và không đổi tài khoản, vì điều khoản OpenAI cấm cấu hình dịch vụ để né hạn mức. Agent cũng không tự làm hai việc này. Hết hạn mức thì lượt chạy hỏng, bot thử lại một lần rồi dừng; hạn mức hồi thì người dùng chạy `reset`. Codex nhận một bàn giao mà thư mục bản thử đã có tệp dở từ lượt bị ngắt thì kiểm rồi làm tiếp trong thư mục đó, không vẽ lại từ đầu.

Bot tự dừng và đánh dấu workspace trong Orca khi một bản bàn giao được gọi 2 lần mà chưa giao tiếp, hoặc sau 24 lượt liên tiếp chưa tới Chủ dự án. Xem tình trạng bằng `python3 tools/handoff-bot.py status`. Xử lý xong nguyên nhân thì chạy `reset`.

## Quy ước Git: Commit & Branch

- Commit theo [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/). `type` được dùng: `feat`, `fix`, `build`, `chore`, `ci`, `docs`, `style`, `refactor`, `perf`, `test`, `revert`.
- Nhánh theo [Conventional Branch 1.1.0](https://conventionalbranch.org/). `type` được dùng: `feature/` hoặc `feat/`, `bugfix/` hoặc `fix/`, `hotfix/`, `release/`, `chore/`; nhánh do AI agent tạo dùng thêm `ai/`, `claude/`, `codex/`, `copilot/`, `cursor/`. Có số ticket thì đưa vào tên, ví dụ `feature/issue-123-new-login`.
- **Ngôn ngữ bắt buộc (tiếng Anh)**: mọi tên nhánh (branch name), commit message, và comment (comment trong code, PR/issue comment) do agent tạo phải viết bằng **tiếng Anh** (không dùng tiếng Việt có dấu hoặc không dấu).
- **Issue viết bằng tiếng Việt**: tiêu đề và nội dung issue do agent tạo hoặc sửa phải là **tiếng Việt có dấu**, dễ hiểu với người không đọc code, kể cả tên các mục (`Cần làm gì`, `Tiêu chí hoàn thành`, `Bị chặn bởi`). Giữ nguyên tên file, hàm, lệnh, nhãn, thông báo lỗi và tiền tố `type(scope):` nếu có, ví dụ `fix(farm): bỏ phản hồi nông trại cũ sau khi đăng xuất`. Câu hỏi gửi người dùng trong comment của issue cũng viết bằng tiếng Việt; các comment khác vẫn theo quy tắc tiếng Anh ở trên.

## Phạm vi repo và issue cho source game

Repo này chỉ chứa **cốt truyện và catalog** (gồm hình, prompt vẽ và công cụ dựng catalog). Source game nằm ở [giathanh/van-hon-van-dao](https://github.com/giathanh/van-hon-van-dao): từ repo này chỉ đọc source để tra cứu, còn mọi thay đổi code game đều giao qua issue ở repo đó.

Khi bàn xong một việc cần sửa code game, liệt kê các issue dự kiến (tiêu đề, một dòng nội dung, bị chặn bởi) rồi chờ. Khi người dùng bảo "tạo issues", đó là lệnh đăng: tạo luôn các issue đã chốt, không hỏi lại. Chỉ hỏi khi còn điểm chưa chốt làm thay đổi nội dung issue.

Issue đăng xong sẽ được automation `Issue bot: game` của Orca nhận từng cái một: hợp lý thì sửa và mở PR, lệch nhiều thì bình luận lại. Bot chỉ đọc issue và bình luận của người có quyền ghi, và không tự merge. Luật ở `docs/agents/issue-bot.md`, tình trạng xem bằng `python3 tools/issue-bot.py status`.

1. Đọc code liên quan trên nhánh `main` của `giathanh/van-hon-van-dao`, và tìm issue trùng, cả đang mở lẫn đã đóng: `gh issue list -R giathanh/van-hon-van-dao --state all --search "<từ khóa>"`. Đã có issue đang mở cho cùng việc thì báo người dùng thay vì tạo thêm.
2. Mỗi issue là một thay đổi làm và kiểm được độc lập. Tạo issue chặn trước để có số điền vào issue bị chặn.
3. Tạo bằng `gh issue create -R giathanh/van-hon-van-dao --title "..." --body-file <file>`, theo mẫu dưới. Nhãn: `bug` cho lỗi, `enhancement` cho tính năng hoặc cải tiến. Thêm `priority` khi người dùng muốn bot làm issue đó trước mọi issue khác, kể cả lỗi. Nhãn `agent-approved` để chủ repo tự gắn, vì nó khởi động agent viết code.
4. Xong khi mọi issue đã chốt đều có link; gửi người dùng danh sách link, kèm ảnh nào họ cần tự kéo vào issue.

Tiêu đề: `type(scope): <kết quả mong muốn>`, `type` theo mục Quy ước Git. Nội dung:

```markdown
## Cần làm gì

<Hiện tại sai hoặc thiếu gì, người chơi thấy thế nào, và kết quả mong muốn. Lỗi thì thêm cách tái hiện. Nêu file hoặc hàm liên quan nếu đã đọc và chắc chắn.>

## Tiêu chí hoàn thành

- [ ] <Điều kiện kiểm được, có số đo nếu có.>
- [ ] <Thay đổi nhìn thấy được: có ảnh trước và sau, chuyển động thì có clip chạy thật trong game.>
- [ ] Typecheck, build và các test hiện có vẫn đạt.

## Bị chặn bởi

- <`#số` hoặc `chủ/repo#số` của issue phải đóng trước: bot chờ tới khi issue đó đóng. Hoặc một điều kiện bằng lời. Không có thì ghi "Không có, làm được ngay.">
```

Repo game đang công khai: nội dung issue chỉ dùng đường dẫn tương đối trong repo, không ghi đường dẫn trên máy, email hay token.
