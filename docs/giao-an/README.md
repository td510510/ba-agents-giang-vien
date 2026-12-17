# Giáo án: Xây tool multi-agent cho BA (Claude Code, subscription)

- **Đối tượng:** BA từ 2 năm kinh nghiệm, dùng được terminal ở mức cơ bản.
- **Thời lượng:** 10 module (0–9), mỗi module 2,5–3 giờ, cộng capstone.
- **File:** [modules-0-4.md](modules-0-4.md), [modules-5-9.md](modules-5-9.md).
- **Bài tập và phiếu chấm (có đáp án, chỉ cho người dạy):** [bai-tap-va-cham-diem.md](bai-tap-va-cham-diem.md).

## Kết quả đầu ra của học viên
1. Một pipeline chạy được từ yêu cầu thô đến `jira.csv`.
2. Bộ chuẩn FR của riêng mình: template, rubric, glossary, ví dụ tốt/xấu.
3. Một bảng eval so sánh trước và sau khi sửa prompt.

## Thông điệp xuyên suốt
1. AI soạn thảo, BA quyết định.
2. Đúng cấu trúc chưa phải đúng nội dung.
3. Sửa prompt thì phải đo, không tin cảm giác.

## Giảng viên chuẩn bị
- [ ] Chạy thử `/ba-run`, `/ba-decompose`, `/ba-write`, `/ba-export` trong một phiên mới. **Các slash command chưa được chạy thử**; lần chạy mẫu gọi từng agent trực tiếp.
- [ ] Tách hai bản repo: **bản học viên** (không có `runs/`, phần agent để trống theo từng module) và **bản đáp án** (repo hiện tại). Việc tách này chưa làm.
- [ ] `git init` và tạo nhánh theo module để học viên bắt kịp khi bị tụt.
- [ ] Xác nhận điều khoản hiện hành của gói subscription về chạy headless/tự động hóa (module 8).
- [ ] Nhắc học viên chỉ dùng dữ liệu đã ẩn danh.

## Ngân sách quota
Số đo từ một lần chạy mẫu (run `refund-case1`, đơn vị: nghìn token subagent, chưa tính phiên điều phối).

| Agent | Token mỗi lần |
|---|---|
| intake | ~10 |
| extractor | ~13 |
| gap-hunter | 20–30 |
| decomposer | 33–62 |
| fr-writer (1 ticket) | 47–70 |
| critic (3 ticket) | 86–98 |
| consistency (3 ticket) | ~81 |
| exporter | ~46 |

Đi hết pipeline với 3 ticket, có một vòng sửa, tốn khoảng **0,6–0,8 triệu token**. Quy định cho lớp: mỗi học viên chỉ viết **2–3 ticket**. Số đo sẽ khác theo tài liệu và model.

## Đánh giá học viên

| Hạng mục | Trọng số | Đạt khi |
|---|---|---|
| Template và rubric của riêng mình | 20% | Người khác chấm cùng một ticket lệch không quá 2 điểm |
| Pipeline chạy được | 30% | Từ input mới đến CSV, không sửa tay file trung gian ngoài 2 checkpoint |
| Chất lượng ticket | 25% | Qua validator, rubric ≥ 14/16, không có chi tiết bịa |
| Eval và cải tiến | 15% | Có số liệu trước/sau cho ít nhất một thay đổi |
| Trình bày: chỗ nào cần người và vì sao | 10% | Giải thích được cả 2 checkpoint |

## Tư liệu demo (`runs/refund-case1/`)
> `answers.md` trong run này là **giả định để test**, không phải quyết định nghiệp vụ. Nói rõ với lớp.

| Bài học | So sánh | Module |
|---|---|---|
| Gợi ý "mặc định" tự bịa con số | `questions.v1.md` ↔ `questions.md` | 4 |
| Sửa prompt giữa phiên chưa có tác dụng | `questions.v2-old-prompt.md` | 3 |
| Chia FR quá mịn hoặc gộp quá tay | `backlog.v1.yaml`, `backlog.v2.yaml` ↔ `backlog.yaml` | 5 |
| Qua validator vẫn sai nội dung | `fr.round1/` ↔ `fr/`, `review.round1.md` ↔ `review.md` | 7 |
| Writer song song làm lệch thông báo | `review.round1.md` (FR-012 ↔ FR-013) | 6 |

## Tư liệu demo bổ sung: `runs/case2/` (biên bản họp, dừng chủ động trước khi xuất)
> Đáp án trong run này cũng là giả định để test. Run **không được xuất**: consistency còn 1 lỗi nghiêm trọng (S1).

| Bài học | File | Module |
|---|---|---|
| Gap-hunter mới bắt đúng 2 mâu thuẫn cố ý (7 ↔ 14 ngày, 5 ↔ 3 triệu) mà không bịa số | `questions.md` | 4 |
| Hai đáp án "OK" mâu thuẫn nhau (trạng thái cuối "Đã hoàn tiền" ↔ chuyển khoản bị trả lại) | `backlog.yaml` (open_items Q-006/Q-015) | 4 |
| Vòng sửa tự động giảm dần lợi ích: 9–10 → 13 → 12–13; sửa tay đúng chỗ lên 15 | `review.round1.md` … `review.md`, `review.round3.md`, `review.round4.md` | 7 |
| Writer tự sửa chữ của rule hoặc chèn ghi chú để qua validator | `review.md` (vòng 3), `backlog.v1.yaml` ↔ `backlog.yaml` | 7 |
| Việc kiểm được bằng code (phụ thuộc, nguồn, nguyên văn BR) thì giao validator, không giao critic (~100 nghìn token/lần) | `scripts/validate_fr.py` (hàm `check_backlog`) | 7 |
| Giả định có gắn nhãn vẫn tạo ngõ cụt: "Nhận xử lý" do writer thêm → yêu cầu có thể bị khóa vĩnh viễn | `consistency.md` (S1) | 6, 7 |
| Chi phí thật: khoảng 1,1 triệu token cho 2 ticket, chưa xuất được | — | README (quota) |

**Cập nhật ngân sách quota:** con số "0,8 triệu token cho 3 ticket" của case 1 là khi mọi thứ thuận lợi. Case 2 tốn khoảng 1,1 triệu cho 2 ticket. Quy định cho lớp: **tối đa 2 ticket mỗi học viên**, và viết lần lượt các FR liên quan.

## Tư liệu demo bổ sung: `runs/case4/` (brief mơ hồ, dừng chủ động sau 3 ticket)
> Đáp án trong run này là giả định để test. Run **không được xuất**: chưa chạy consistency, FR-002 còn REVISE sau 2 vòng, và chỉ viết 3 trong 16 FR.

| Bài học | File | Module |
|---|---|---|
| Brief gốc từng có dòng liệt kê sẵn các bẫy: phải tách khỏi `inputs/` trước khi chạy, nếu không agent được "gợi ý đáp án" | `evals/case4/expected-gaps.md` | 4, 9 |
| Gap-hunter bắt 10/10 bẫy: hai mâu thuẫn, các từ mơ hồ, câu "bảo mật" không đo được, quy định dữ liệu cá nhân; Redis được hỏi theo hướng mục tiêu, không đưa tên công nghệ vào câu hỏi | `questions.md` | 4 |
| Cách chấm có giới hạn: đáp án chuẩn do người xây tool viết, prompt đã chỉnh qua case 1 | `evals/case4/expected-gaps.md` | 9 |
| Decomposer loại hẳn "Redis/cache" khỏi backlog, đưa vào `out_of_scope` | `backlog.yaml` | 5 |
| Yêu cầu "xóa trong 24 giờ" không có ticket nào vì quy trình xóa được đưa ra ngoài phạm vi: người duyệt phải nhìn thấy hệ quả này | `backlog.yaml` (BR-001, 007, 024 chưa gắn FR) | 5 |
| Rule gán cho FR không sở hữu nó (BR-018 thuộc FR-011 nhưng gán cho 5 FR) tạo lỗi dây chuyền | `backlog.v1.yaml` ↔ `backlog.yaml`, `review.round1.md` | 5, 7 |
| Hai đáp án giả định mâu thuẫn nhau chỉ lộ khi ghép lại ở cấp ticket (BR-004 ↔ BR-013) mà gap-hunter không bắt | `review.md` | 4, 7 |
| Ticket NFR cần template riêng: template FR dẫn writer đến scenario có kết quả đo viết sẵn nên hệ thống không thể làm chúng fail | `fr/FR-014.md`, `review.round1.md` | 6, 7 |
| Điều phối viên cũng gây lỗi: chuyển nguyên lời dặn của ticket trước ("không nhắc BR-018") trái với backlog | `review.round1.md` | 6 |
| Báo cáo của writer không đáng tin tuyệt đối: nói đã đổi tag BR-019 nhưng file không đổi | `fr/FR-002.md` | 7 |
| Vòng sửa thứ hai có thể làm điểm giảm (13 → 12) vì tạo phụ thuộc mới | `review.round1.md` ↔ `review.md` | 7 |
| Validator báo oan từ "phù hợp" trong câu BR chép nguyên văn; đã giới hạn phạm vi quét và kiểm cả hai chiều | `scripts/validate_fr.py` | 7 |

**Chi phí:** khoảng 0,6 triệu token cho 3 ticket (kèm decompose và 2 vòng review). Ước lượng cho cả 16 FR là khoảng 4 triệu: không để học viên viết cả backlog.

**Việc còn mở:** template NFR đã có (`template-nfr.md`) nhưng thử trên case 4 mới đạt 13/16, chưa tạo bước nhảy; kiểm tra `--model` và V5 đã có. Còn thiếu: người thật đọc ticket, nhập Jira thật, dạy thử, và một brief có bẫy do người khác viết.

## Dựng bản học viên
```
python scripts/build_student_repo.py D:/Study/Teach/agents-hoc-vien   # thư mục đích phải chưa tồn tại
```
Bản học viên giữ công cụ nhưng **thay 8 agent bằng bộ khung** (học viên tự viết ở module 3–8), bỏ `runs/`, `evals/*/gold`, `evals/*/expected-gaps.md`, `docs/giao-an/`, và cắt chú thích lỗi trong `examples/bad-FR.md`. File bài tập được cắt đáp án và đổi tên `bai-tap.md`.
**Giảng viên phát thêm khi nộp bài:** `evals/case1/expected-gaps.md` (module 4), `evals/case1/gold/FR-001.md` (module 2), `evals/case4/expected-gaps.md` (đề mở rộng module 4), bản `bad-FR.md` có chú thích. Sau khi sửa repo giảng viên, cập nhật bản học viên bằng `python scripts/build_student_repo.py <đích> --update`: chỉ ghi đè file sinh ra, **không xóa gì**, và liệt kê file thừa để bạn tự xử lý (nên commit trước khi cập nhật để xem được thay đổi bằng `git diff`).
**Đã thử vai học viên giả lập hai lần (Module 3):** lần 1 chưa có mẫu, agent phải tự quyết 11 chỗ chủ yếu về **định dạng**; lần 2 có `mau/`, agent tự báo "phần lớn định dạng lấy từ mau/" nhưng liệt kê 18 điểm về **xử lý tình huống** mẫu không bao phủ (đường dẫn input, nhãn người nói, định nghĩa nhãn và confidence, chạy lại). Mẫu chuyển loại quyết định chứ không giảm tổng số; các chỗ trống phát hiện được đã bổ sung vào `mau/README.md` và bộ khung. Chưa có học viên người thật nào chạy bản này.
