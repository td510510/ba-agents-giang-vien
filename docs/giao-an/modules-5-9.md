# Module 5–9 và capstone: từ backlog đến Jira

## Module 5 — Decomposer và CHECKPOINT 2 (3h)
**Mục tiêu:** chia phạm vi vừa đủ và quản lý mã ổn định.

| Phút | Nội dung |
|---|---|
| 0–30 | Epic/feature/FR, INVEST, MoSCoW |
| 30–70 | Demo ba bản backlog |
| 70–150 | Lab |
| 150–180 | Bảo vệ cách chia trước lớp |

**Demo:** bản v1 có 25 FR cho một email ngắn. Bản v2 gộp còn 19, nhưng cả 3 ticket viết thử mất điểm "độc lập và nhỏ gọn". Bản cuối tách lại theo actor và nhóm dữ liệu, còn 23 FR.
**Bài học:** không có con số FR đúng tuyệt đối. Tách theo actor, trigger và cơ chế; FR quá khoảng 10 rule là dấu hiệu quá to. Ngay bản cuối vẫn còn FR vượt mức này.
**Demo bổ sung (case 4, 16 FR):**
- Redis/cache biến mất khỏi backlog và nằm trong `out_of_scope` (ràng buộc công nghệ không bắt buộc).
- **Hệ quả cần chỉ ra cho người duyệt:** yêu cầu "xóa trong 24 giờ" của brief gốc không có ticket nào vì quy trình xóa được đưa ra ngoài phạm vi (Q-008). BR-001, 007, 024 không gắn FR nào. CHECKPOINT 2 chính là lúc nhìn ra điều này.
- **Rule gán sai FR gây lỗi dây chuyền:** BR-018 (ghi lịch sử) thuộc FR-011 nhưng backlog gán cho 5 FR. Hậu quả: FR-002 thiếu rule, critic và validator báo lỗi liên tục. So sánh `backlog.v1.yaml` ↔ `backlog.yaml`. Câu hỏi cho lớp: vì sao lỗi ở backlog tốn nhiều token hơn lỗi ở ticket?
**Điểm kỹ thuật:** chỉ decomposer được cấp mã BR (`business_rules` trong backlog). Nếu nhiều writer chạy song song tự đặt mã thì sẽ trùng. Mã đã cấp không đổi; FR bị gộp đánh dấu `deprecated`.
**Lab:** chạy decomposer, sửa tay `backlog.yaml`, chọn 2–3 FR để viết.
**Đạt khi:** không phụ thuộc vòng, mọi BR thuộc ít nhất một FR, giải thích được lý do của một lần tách hoặc gộp.

## Module 6 — FR Writer (3h)
**Mục tiêu:** viết ticket chỉ từ thông tin đã xác nhận.

| Phút | Nội dung |
|---|---|
| 0–40 | Luồng chính/thay thế/ngoại lệ, decision table, Gherkin |
| 40–60 | `[ASSUMPTION]` và `[OPEN]`: giả định phải nhìn thấy được |
| 60–150 | Lab |
| 150–180 | Đọc chéo ticket |

**Demo:** FR-012 và FR-013 bản vòng 1 được viết song song, cùng một tình huống lại dùng hai câu thông báo khác nhau. Cách sửa: viết ticket phụ thuộc hoặc song sinh **tuần tự**, truyền danh sách thông báo dùng chung.
**Demo bổ sung:**
- **Điều phối viên cũng gây lỗi (case 4):** tôi chuyển cho writer lời dặn "không nhắc BR-018" lấy từ ghi chú của ticket trước, trái với backlog. Kết quả: FR-002 lệch backlog. Quy tắc: chỉ truyền cho writer kế tiếp những gì là **chuỗi nguyên văn** (thông báo, tên thao tác), không truyền kết luận về phạm vi.
- **Báo cáo của writer không đáng tin tuyệt đối:** writer báo đã đổi tag BR-019 nhưng file không đổi (`runs/case4/review.md`). Luôn đối chiếu với file thật.
- **Ticket NFR (FR-014):** xem giới hạn của template ở module 2. Nhờ viết tuần tự, bốn câu thông báo của FR-001/002/014 giống nhau từng ký tự.
**Lab:** viết 2 FR, so với ticket gold viết tay ở module 2. Trả lời: AI thêm được gì mình quên, và thêm gì không nên thêm?
**Thảo luận:** một ticket có 11 `[ASSUMPTION]` đã sẵn sàng cho dev chưa? (Chưa. Đó là danh sách việc phải hỏi.)

## Module 7 — Critic, Consistency, Hooks (3h) — module trọng tâm
**Mục tiêu:** phân biệt kiểm tra tất định và kiểm tra bằng phán đoán.

| Phút | Nội dung |
|---|---|
| 0–30 | Việc nào cho code, việc nào cho LLM |
| 30–60 | Demo `fr.round1/`: qua validator 100% nhưng cả 3 bị trả về |
| 60–150 | Lab |
| 150–180 | Người chấm so với critic |

**Demo:** scenario gắn mã BR nhưng kết quả không phụ thuộc rule đó; thông báo lỗi không luồng nào sinh ra được. Vòng 1: 11–12/16. Vòng 2: 15/16.
**Lab:**
1. Cố ý làm hỏng một ticket (xóa `When`, thêm "nhanh chóng"), chạy `validate_fr.py`.
2. Cấu hình hook `PostToolUse`. Dùng `$CLAUDE_PROJECT_DIR`: đường dẫn tương đối hỏng khi thư mục làm việc đổi (đã gặp trong lần chạy mẫu).
3. Cài một chi tiết bịa vào ticket, xem critic có bắt được không.
4. Chạy `consistency`.

**Demo bổ sung (case 2):** vòng viết lại thứ ba vẫn mắc lỗi "khai FR-015 là phụ thuộc" mà critic mất khoảng 100 nghìn token mới tìm ra. Lỗi này một hàm so sánh với `backlog.yaml` bắt được ngay, và validator hiện đã làm việc đó. Bài học: việc có thể kiểm bằng code thì không giao cho LLM.

**Demo bổ sung (case 4):**
- **Vòng sửa có thể làm điểm giảm:** FR-002 được 13/16 ở vòng 1, rồi 12/16 ở vòng 2 vì bản sửa tạo thêm một phụ thuộc mới (FR-006) mà ticket và backlog không khai báo. Sau 2 vòng, lỗi còn lại chuyển thành câu hỏi mở; không chạy vòng thứ ba.
- **Validator báo oan:** từ "phù hợp" nằm trong câu BR-021 phải chép nguyên văn và trong chuỗi thông báo hiển thị. Cách sửa: không quét từ mơ hồ trong chuỗi ngoặc kép và dòng BR; sau đó kiểm cả hai chiều (từ mơ hồ ở câu thường vẫn bị bắt). Bài học: mỗi lần nới một kiểm tra phải có ca âm tính chứng minh nó vẫn chạy.
- **V5 (đã làm):** mã S-/A- nhắc trong thân ticket phải có ở front matter. Bắt được A-005, S-014 ở FR-002 (case 4) và A-010 ở FR-006 (case 2). Khi chạy thử V5 lần đầu, nó cũng bắt lỗi trong **chính ticket vàng** `gold/FR-001.md`: trích sai nguồn (S-012 là lời cảm ơn cuối email, không phải căn cứ cho phạm vi). Bài học: ví dụ vàng cũng phải qua validator, và kiểm tra mới thường làm lộ lỗi cũ.
**Giới hạn cần nói:** critic cũng là LLM. Điểm của nó không thay người đọc.
**Giới hạn vòng lặp:** tối đa 2 vòng, còn lại chuyển thành câu hỏi mở.

## Module 8 — Điều phối và tích hợp (3h)
**Mục tiêu:** chạy bằng lệnh, chạy lại từ bước lỗi, xuất Jira.

| Phút | Nội dung |
|---|---|
| 0–40 | Slash command, skill, orchestrator không tự viết nội dung |
| 40–60 | Ma trận truy vết và quản lý thay đổi |
| 60–150 | Lab |
| 150–180 | Headless và MCP (giới thiệu) |

**Lab:**
1. `/ba-run` → trả lời → `/ba-decompose` → duyệt → `/ba-write` → `/ba-export`.
2. Xóa một file trung gian, chạy lại, kiểm tra chỉ bước đó chạy.
3. Đổi một đáp án (7 ngày thành 14 ngày), tìm mọi FR bị ảnh hưởng qua mã BR.
4. Nhập `jira.csv` vào một **dự án Jira thử**. Tạo epic trước rồi ánh xạ lại cột `Epic Link`.

**Giảng viên lưu ý:** việc nhập Jira chưa được thử. Hãy thử trước buổi học.

## Module 9 — Đánh giá và vận hành (3h)
**Mục tiêu:** đo pipeline và vận hành an toàn.

| Phút | Nội dung |
|---|---|
| 0–40 | Chỉ số: phủ, bịa, rubric, ổn định, chi phí mỗi ticket |
| 40–60 | Ẩn danh dữ liệu, versioning prompt bằng git |
| 60–150 | Lab |
| 150–180 | Trình bày kết quả |

**Số đo chi phí đã có (token của subagent, đo trong lần chạy mẫu):**

| Run | Phạm vi | Token | Kết quả |
|---|---|---|---|
| case 1 | 3 ticket, đủ pipeline và xuất Jira | khoảng 0,6–0,8 triệu | 3/3 đạt ở vòng 2 |
| case 2 | 2 ticket, 3 vòng viết, sửa tay, consistency | khoảng 1,1 triệu | 2/2 đạt, dừng vì lỗi nghiêm trọng S1 |
| case 4 | 3 ticket (kèm decompose, 2 vòng review) | khoảng 0,6 triệu | 2 đạt, 1 REVISE, dừng trước consistency |

Cả 16 FR của case 4 ước khoảng 4 triệu: không cho học viên viết cả backlog. Số này chỉ là đo trên một lần chạy mỗi case, **chưa có độ dao động**, đó chính là việc của bài lab.
**Lab:** theo `evals/README.md`, chọn một thay đổi prompt, đo trước và sau trên case 2, chạy 3 lần để xem độ dao động. Ghi vào `evals/results.md`.
**Đạt khi:** kết luận dựa trên số, có nêu điều chưa đo được.

## Capstone (1–2 buổi)
Mỗi học viên mang một yêu cầu thật **đã ẩn danh**.
1. Ước lượng thời gian làm tay.
2. Chạy pipeline, ghi thời gian, token, số câu hỏi hữu ích.
3. Trình bày: một chỗ AI giúp rõ rệt, một chỗ AI sai, một thay đổi đã làm và số đo.

**Case dự phòng**

| Case | Học viên phải bắt được |
|---|---|
| case2-meeting | 7 ↔ 14 ngày cho VIP; 3 ↔ 5 triệu; hoàn một phần để phase sau |
| case3-mixed | tự hoàn khi giao thất bại chưa chốt; lưu log 2 năm chờ xác nhận; không hoàn phí vận chuyển khi "đổi ý" |
| case4-traps | Redis là giải pháp; "thân thiện", "v.v."; lưu vĩnh viễn ↔ xóa trong 24h; real-time ↔ cuối ngày (đáp án đầy đủ ở `evals/case4/expected-gaps.md`, 10 điểm; **chưa đưa cho học viên**) |

Case 3 chưa được chạy thử với pipeline; hãy chạy trước buổi học để biết kết quả thật.

Bài tập và phiếu chấm từng module: xem `bai-tap-va-cham-diem.md`.
