# Module 0–4: từ môi trường đến câu hỏi làm rõ

## Module 0 — Khởi động (2,5h)
**Mục tiêu:** chạy được Claude Code bằng subscription, hiểu quota, permission, `CLAUDE.md`.

| Phút | Nội dung |
|---|---|
| 0–20 | Demo đích đến: mở `inputs/case1-email/email.txt`, rồi mở `export/jira.csv` |
| 20–50 | Cài đặt, `/login` bằng tài khoản subscription, kiểm tra không đặt API key |
| 50–80 | `CLAUDE.md`, permission, plan mode, `/usage` |
| 80–140 | Lab |
| 140–150 | Tổng kết |

**Lab:** mở repo, nhờ Claude tóm tắt `inputs/case2-meeting/transcript.txt`, sau đó thêm một quy tắc vào `CLAUDE.md` (ví dụ "luôn nêu người nói") và chạy lại để thấy khác biệt.
**Đạt khi:** học viên chỉ ra được một thay đổi trong câu trả lời do `CLAUDE.md`.
**Lỗi thường gặp:** đăng nhập nhầm bằng API key; dán dữ liệu khách hàng thật.

## Module 1 — Phân rã quy trình BA thành agent (3h)
**Mục tiêu:** biết việc nào giao agent, việc nào giữ cho người.

| Phút | Nội dung |
|---|---|
| 0–40 | Elicitation → analysis → specification → validation. Học viên kể điểm đau |
| 40–80 | Single prompt, chain, subagent, song song. Mỗi agent có context riêng nên trao đổi qua file |
| 80–150 | Lab vẽ pipeline |
| 150–180 | Phản biện chéo |

**Lab:** mỗi nhóm viết spec từng agent: input, output, tool, model, "nó KHÔNG được làm gì".
**Câu hỏi thảo luận:** Vì sao checkpoint 1 đặt trước khi viết ticket? (Sai từ đầu thì toàn bộ token viết ticket bị lãng phí.)
**Đạt khi:** mỗi agent có đúng một trách nhiệm và một file output.

## Module 2 — Chuẩn "FR tốt" (3h)
**Mục tiêu:** có hợp đồng chất lượng trước khi viết bất kỳ agent nào.

| Phút | Nội dung |
|---|---|
| 0–30 | ISO/IEC/IEEE 29148, INVEST, Gherkin |
| 30–60 | Đọc `examples/bad-FR.md`, học viên tự tìm lỗi trước khi xem chú thích |
| 60–150 | Lab |
| 150–180 | Chấm chéo |

**Lab:**
1. Viết tay một FR cho case 1 (không dùng AI). Giữ lại làm "gold".
2. Sửa `template.md`, `rubric.md`, `glossary.md` theo tổ chức mình.
3. Hai người chấm cùng một ticket bằng rubric. Lệch hơn 2 điểm thì rubric còn mơ hồ, sửa lại.

**Lưu ý:** đổi tiêu đề section thì phải sửa `SECTIONS` trong `scripts/validate_fr.py`.
**Giới hạn của template 12 section:** nó chưa hợp với ticket phi chức năng (NFR). Trong `runs/case4/fr/FR-014.md`, mục 1, 3, 6 và 7 phải mô tả một phép đo thay vì luồng nghiệp vụ, và Gherkin theo khuôn FR dẫn tới scenario có kết quả đo viết sẵn trong Given/When (hệ thống không thể làm chúng fail). Cho học viên đọc FR-014 ở cuối module và hỏi: template NFR nên khác ở đâu? Hiện repo chưa có template NFR riêng; đây là bài tập mở.

## Module 3 — Intake và Extractor (3h)
**Mục tiêu:** viết subagent đầu tiên, output có cấu trúc và truy vết.

| Phút | Nội dung |
|---|---|
| 0–40 | Cấu trúc file agent: `description`, `tools`, `model`, system prompt |
| 40–60 | Demo trên case 1: email thành 12 đoạn nguồn, rồi thành `model.yaml` với 6 business rule |
| 60–150 | Lab |
| 150–180 | So kết quả giữa các nhóm |

**Lab:** viết `intake` và `extractor`, chạy trên case 1 và 2.
**Mẫu định dạng:** thư mục `mau/` (một tình huống đổi size giày, không trùng case bài tập) và bảng "quy tắc nào cho agent nào" trong `CLAUDE.md`. Lý do có mẫu: thử vai học viên cho thấy nếu không có mẫu thì học viên phải tự quyết khoảng 11 chỗ về định dạng, khiến các nhóm ra những định dạng khác nhau mà module 4 phải đọc.
**Kiểm tra:** mỗi mục trong `model.yaml` có `src`; không có suy diễn không gắn nhãn; case 2 phải ra 2 mâu thuẫn (7 và 14 ngày; 3 và 5 triệu).
**Case 4:** extractor bắt đúng 2 mâu thuẫn thật (lưu vĩnh viễn ↔ xóa trong 24 giờ; real-time ↔ cuối ngày) và gắn `vague: true` cho "nhanh", "thân thiện", "bảo mật", "lượng người dùng lớn". Câu "Cần dùng Redis cache" được xếp là ràng buộc, không phải yêu cầu nghiệp vụ. Hỏi lớp: vì sao việc phân loại này quan trọng cho bước sau?
**Bẫy để học viên tự gặp:** sửa prompt agent giữa phiên rồi chạy lại mà kết quả không đổi. Khởi động lại phiên. Trong lần chạy mẫu, `questions.v2-old-prompt.md` được sinh ra đúng theo cách này.

## Module 4 — Gap Hunter và CHECKPOINT 1 (3h) — module trọng tâm
**Mục tiêu:** tìm chỗ thiếu mà không bịa đáp án.

| Phút | Nội dung |
|---|---|
| 0–30 | 4 loại lỗi: mâu thuẫn, mơ hồ, thiếu, không kiểm thử được |
| 30–50 | Học viên tự liệt kê câu hỏi cho case 1 trong 15 phút, không dùng AI |
| 50–80 | Demo `questions.v1.md`: tìm những con số không có trong email |
| 80–150 | Lab |
| 150–180 | Đo và thảo luận |

**Demo chính:** bản v1 cho phép gõ "OK" để nhận "đề xuất mặc định", trong đó có ngưỡng 5.000.000đ, lưu log 5 năm, giảm 50% cuộc gọi. Không con số nào có trong email. Gõ "OK" là biến chúng thành "đã xác nhận".
**Cách sửa:** câu **Loại V** (giá trị do nghiệp vụ sở hữu) không được gợi ý con số và bắt buộc trả lời cụ thể; câu **Loại D** (lựa chọn hành vi) được gợi ý và chấp nhận "OK".

**Lab:** viết gap-hunter, chấm bằng `evals/case1/expected-gaps.md` (độ phủ, câu thừa, lỗi bịa, thuật ngữ kỹ thuật). Sửa prompt một lần rồi chấm lại.
**Số tham chiếu:** phủ khoảng 15–16/18 trước khi sửa, 18/18 sau khi sửa. **Hãy nói rõ 18/18 có phần học tủ**, vì đáp án chuẩn được bổ sung từ kết quả v1. Cho lớp thử trên case 2 để thấy khác biệt.
**Case 4 (phép thử thứ hai):** brief có 10 điểm cần bắt (`evals/case4/expected-gaps.md`), gap-hunter bắt 10/10 với 24 câu hỏi, 0 số bịa ở câu Loại V, và Redis được hỏi theo hướng mục tiêu (Q-018: bắt buộc hay chỉ muốn "mở nhanh") thay vì đưa vào câu hỏi như một yêu cầu. Ba điều phải nói với lớp:
1. **Bài học về chuẩn bị đầu vào:** file brief gốc có dòng chú thích liệt kê sẵn các bẫy. Nếu không tách ra khỏi `inputs/` thì agent được "gợi ý đáp án" và phép thử vô nghĩa. Yêu cầu học viên rà `inputs/` trước mỗi lần đo.
2. **Điểm 10/10 chưa phải bằng chứng độc lập:** đáp án chuẩn do người xây tool viết, và prompt đã được chỉnh qua case 1. Muốn đo khách quan phải để người khác viết bẫy.
3. **Cái gap-hunter không bắt được:** hai đáp án giả định mâu thuẫn nhau (Q-006 "xem mọi khoảng thời gian" ↔ Q-011 "mặc định hiển thị tháng hiện tại", thành BR-004 ↔ BR-013) chỉ lộ ra khi viết ticket (`runs/case4/review.md`). Mâu thuẫn giữa các đáp án chỉ xuất hiện khi ghép lại.
**Đạt khi:** phủ ≥ 80%, không có con số bịa trong câu Loại V, học viên tự điền `answers.md`.
