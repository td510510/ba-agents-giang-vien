# Bài tập và phiếu chấm theo module

Tài liệu cho **người dạy** (có đáp án). Khi tách repo học viên, chỉ đưa phần "Đề bài" và "Tiêu chí" cho học viên, giữ phần "Đáp án tham chiếu" lại.

Quy ước chấm: mỗi tiêu chí **Đạt / Chưa đạt**, không cho điểm lẻ. Module đạt khi đạt mọi tiêu chí **bắt buộc (★)** và ít nhất một nửa số tiêu chí còn lại. Thời lượng là ước lượng chưa thử với người học thật; hãy ghi lại thời gian thực tế sau buổi đầu để chỉnh.

> Mọi dữ liệu dùng trong bài tập là dữ liệu mẫu đã ẩn danh. Không cho học viên dán dữ liệu khách hàng thật vào `inputs/`.

---

## Module 0 — Khởi động
**Đề bài:** (1) Đăng nhập bằng tài khoản subscription, không đặt API key. (2) Nhờ Claude tóm tắt `inputs/case2-meeting/transcript.txt`. (3) Thêm một quy tắc vào `CLAUDE.md`, chạy lại, mô tả điều thay đổi.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Chứng minh không dùng API key (chụp màn hình trạng thái đăng nhập hoặc chỉ ra biến môi trường trống) | ★ |
| Chỉ ra đúng một thay đổi trong câu trả lời do quy tắc mới | ★ |
| Mở được `/usage` và đọc được mức đã dùng | |
| Nêu được hai việc không được làm với dữ liệu khách hàng thật | |

**Đáp án tham chiếu:** quy tắc "luôn nêu người nói" làm tóm tắt ghi tên từng người phát biểu.

---

## Module 1 — Phân rã quy trình BA
**Đề bài:** Vẽ pipeline cho quy trình từ yêu cầu thô đến ticket. Với mỗi agent ghi: input, output (một file), tool, model, và một dòng "KHÔNG được làm".

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Mỗi agent có đúng một trách nhiệm và đúng một file output | ★ |
| ★ Có ít nhất hai điểm dừng cho người (trước khi viết ticket, và duyệt phạm vi) | ★ |
| Giao tiếp giữa agent qua file, không qua trí nhớ hội thoại | |
| Chọn model nhẹ cho việc cơ học, model mạnh cho việc phán đoán, có nêu lý do | |
| Nêu ít nhất một việc giữ cho người, không giao agent | |

**Đáp án tham chiếu:** 8 agent trong repo (`.claude/agents/`). Điểm dừng: trả lời câu hỏi (CHECKPOINT 1) và duyệt backlog (CHECKPOINT 2). Lý do dừng sớm: sai từ đầu thì toàn bộ token viết ticket bị lãng phí.

---

## Module 2 — Chuẩn "FR tốt"
**Đề bài:** (1) Tự tìm lỗi trong `examples/bad-FR.md` trước khi xem chú thích. (2) Viết tay một FR cho case 1 theo template, không dùng AI. (3) Hai người chấm chéo bằng `rubric.md`.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Ticket tay đủ 12 section, qua `scripts/validate_fr.py` | ★ |
| ★ Mọi con số/ngưỡng có giá trị cụ thể hoặc đưa vào mục 11 | ★ |
| Mỗi scenario có Given/When/Then đầy đủ và có ít nhất một scenario biên | |
| Hai người chấm lệch không quá 2 điểm trên 16; nếu lệch hơn, đã sửa chỗ mơ hồ của rubric | |
| Nêu được một chỗ template FR không hợp với yêu cầu phi chức năng (xem `runs/case4/fr/FR-014.md`) | |

**Đáp án tham chiếu:** `evals/case1/gold/FR-001.md`. Về NFR: mục 1, 3, 6, 7 mô tả phép đo thay vì luồng nghiệp vụ; scenario dễ bị viết thành "kết quả đo đã có sẵn" nên hệ thống không thể làm chúng fail.

---

## Module 3 — Intake và Extractor
**Đề bài:** Viết `intake` và `extractor`, chạy trên case 1 và case 2. Kiểm tra truy vết. Tham chiếu định dạng ở `mau/` (README của thư mục đó nêu rõ được và không được làm gì với mẫu) và bảng quy tắc theo agent trong `CLAUDE.md`.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Mọi mục trong `model.yaml` có `src` trỏ về S-xxx | ★ |
| ★ Case 2 ra đúng 2 mâu thuẫn (7 ↔ 14 ngày VIP; 3 ↔ 5 triệu) | ★ |
| Không có suy diễn không gắn nhãn `assumption`/`confidence` | |
| Từ mơ hồ ("nhanh", "thân thiện") được đánh dấu | |
| Chạy trên case 4: lưu vĩnh viễn ↔ xóa 24 giờ, và real-time ↔ cuối ngày được ghi là conflict; Redis không bị xếp là yêu cầu nghiệp vụ | |

**Bẫy để học viên tự gặp:** sửa prompt agent giữa phiên mà kết quả không đổi (định nghĩa agent nạp lúc khởi động phiên). Học viên phải nhận ra và khởi động lại phiên.

---

## Module 4 — Gap Hunter và CHECKPOINT 1
**Đề bài:** (1) Tự liệt kê câu hỏi cho case 1 trong 15 phút, không AI. (2) Viết `gap-hunter`, chấm bằng `evals/case1/expected-gaps.md`. (3) Sửa prompt đúng một lần, chấm lại. (4) Tự điền `answers.md`.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Phủ ≥ 80% đáp án chuẩn | ★ |
| ★ 0 con số tự bịa trong câu Loại V (ngưỡng, SLA, thời hạn lưu) | ★ |
| ★ Hai mâu thuẫn trong brief (nếu có) đều thành câu hỏi riêng | ★ |
| Câu hỏi không chứa thuật ngữ kỹ thuật (bảng, API, framework, tên công nghệ) | |
| Mỗi câu có nguồn, lý do quan trọng, người nên hỏi | |
| Trả lời của học viên: câu Loại V có giá trị cụ thể, không gõ "OK" | |
| Báo cáo được số liệu trước và sau khi sửa prompt, và nói rõ giới hạn của phép đo (đáp án chuẩn có phần "học tủ") | |

**Đề mở rộng (khuyến khích):** chạy trên case 4 (`evals/case4/expected-gaps.md`, 10 điểm). **Chỉ đưa file đáp án sau khi học viên nộp kết quả**, và rà `inputs/` để chắc chắn không còn dòng gợi ý.
**Đáp án tham chiếu:** case 1 có 18 điểm, case 4 có 10 điểm; xem bảng kết quả trong từng file. Câu hỏi hay gặp bị thiếu: bảo mật/dữ liệu cá nhân, thứ tự duyệt, trạng thái, đối tượng đủ điều kiện, nền tảng.

---

## Module 5 — Decomposer và CHECKPOINT 2
**Đề bài:** Chạy decomposer cho một run đã có `answers.md`, sửa tay `backlog.yaml`, chọn 2–3 FR để viết. Bảo vệ cách chia trước lớp.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Không có phụ thuộc vòng giữa các FR | ★ |
| ★ Mọi BR thuộc ít nhất một FR, **hoặc** được ghi rõ là ngoài phạm vi kèm lý do | ★ |
| ★ Mỗi BR chỉ gán cho FR mà kết quả thật sự phụ thuộc vào nó (kiểm tra bằng cách tìm BR gắn cho 4 FR trở lên) | ★ |
| Giải thích được một lần tách hoặc gộp bằng actor, trigger, cơ chế | |
| Chỉ ra hệ quả của `out_of_scope` đối với yêu cầu gốc (ví dụ: yêu cầu nào không còn ticket nào?) | |
| Không có tên công nghệ hay giải pháp trong tiêu đề/FR | |

**Đáp án tham chiếu / điều cần bắt:** trong `runs/case4/backlog.v1.yaml`, BR-018 (ghi lịch sử) bị gán cho 5 FR dù FR-011 sở hữu nó; yêu cầu "xóa trong 24 giờ" không có ticket nào vì quy trình xóa được đưa ra ngoài phạm vi (BR-001, 007, 024). Không có số FR "đúng": bản case 1 thử 25, 19 và 23 FR.

---

## Module 6 — FR Writer
**Đề bài:** Viết 2 FR liên quan **tuần tự**. So với ticket gold tay. Trả lời: AI thêm gì mình quên, và thêm gì không nên thêm?

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Hai ticket dùng thông báo, tên thao tác, vai trò **giống từng ký tự** | ★ |
| ★ Mọi giả định gắn `[ASSUMPTION]` và có dòng ở mục 11 | ★ |
| ★ Mọi mã BR trong ticket nằm trong `rules` của backlog, chép nguyên văn | ★ |
| Không có chi tiết (trường dữ liệu, hành động) ngoài nguồn mà không gắn nhãn | |
| Section 10: dòng "Phụ thuộc" đúng `depends_on`; FR chỉ liên quan ghi ở dòng "Liên quan" | |
| Đã đối chiếu **báo cáo của writer với file thật** và nêu ít nhất một chỗ báo cáo và file lệch nhau (nếu có) | |
| Trả lời được: ticket có 11 `[ASSUMPTION]` đã sẵn sàng cho dev chưa? (Chưa, đó là danh sách việc phải hỏi.) | |

**Bài tập NFR (mở rộng):** viết FR-014 (hoặc một NFR khác) và chỉ ra ba mục template không hợp. Đáp án tham chiếu: `runs/case4/fr/FR-014.md`, `review.round1.md`.
**Bẫy:** viết hai ticket song sinh song song sẽ ra hai câu thông báo khác nhau (case 1: FR-012 ↔ FR-013). Điều phối viên chỉ nên truyền cho writer sau những **chuỗi nguyên văn**, không truyền kết luận về phạm vi (đã gây lỗi BR-018 ở case 4).

---

## Module 7 — Critic, Consistency, Hooks
**Đề bài:** (1) Cố ý làm hỏng một ticket (xóa `When`, thêm "nhanh chóng"), chạy validator. (2) Cấu hình hook `PostToolUse` bằng `$CLAUDE_PROJECT_DIR`. (3) Cài một chi tiết bịa vào ticket, xem critic có bắt không. (4) Chạy `consistency`. (5) Viết một kiểm tra mới cho validator.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Validator bắt cả hai lỗi cố ý ở bước (1) | ★ |
| ★ Hook chạy được khi thư mục làm việc đổi (thử bằng `cd` sang thư mục con) | ★ |
| ★ Phân loại đúng: kiểm tra nào cho code, nào cho LLM, với lý do | ★ |
| Ghi lại critic có bắt được chi tiết bịa hay không, **không điều chỉnh để ra kết quả đẹp** | |
| Kiểm tra mới ở bước (5) có **ca dương và ca âm** (ca âm: lỗi thật bị bắt; ca dương: ticket đúng vẫn qua) | |
| Nêu được hai giới hạn: critic cũng là LLM; vòng sửa tối đa 2 | |

**Đề bài (5) gợi ý:** validator đã có V5 (`check_sources_used`) và `--model` (`check_model`). Đọc hai hàm này rồi viết một kiểm tra **mới**, ví dụ: mỗi `[ASSUMPTION #n]`/`[OPEN #n]` nhắc trong thân ticket phải có dòng n ở mục 11. Ví dụ lỗi thật cho V5: `runs/case4/fr.v1`, `runs/case2` (A-010 ở FR-006 trước khi khai).
**Điều cần bắt từ ví dụ thật:**
- Case 1: qua validator 100% nhưng cả 3 ticket bị critic trả về (11–12/16).
- Case 2: viết lại ba vòng điểm không tăng đều (9–10 → 13 → 12–13); phụ thuộc sai bị critic mất ~100 nghìn token mới tìm ra, trong khi hàm so sánh với backlog bắt ngay.
- Case 4: vòng sửa hai làm FR-002 giảm 13 → 12; validator báo oan từ "phù hợp" và đã được thu hẹp phạm vi với ca âm tính kiểm tra lại.

---

## Module 8 — Điều phối và tích hợp
**Đề bài:** (1) Chạy `/ba-run` → trả lời → `/ba-decompose` → duyệt → `/ba-write` → `/ba-export`. (2) Xóa một file trung gian, chạy lại, kiểm tra chỉ bước đó chạy. (3) Đổi một đáp án, tìm mọi FR bị ảnh hưởng qua mã BR. (4) Nhập `jira.csv` vào dự án Jira **thử**.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Pipeline dừng đúng ở hai checkpoint, không tự vượt | ★ |
| ★ Chỉ ra đúng danh sách FR bị ảnh hưởng khi đổi một đáp án | ★ |
| Chạy lại chỉ bước bị xóa, không chạy lại toàn bộ | |
| Export bị từ chối khi còn FR chưa đạt, và học viên giải thích được vì sao đó là hành vi đúng | |
| `jira.csv` nhập được vào Jira thử; ghi lại cột phải ánh xạ lại (Epic Link `EP-01` không phải mã Jira thật) | |

**Lưu ý giảng viên:** nhập Jira chưa được thử bởi người xây repo; hãy thử trước buổi học. `/ba-review` và `/ba-export` dưới dạng command cũng chưa được chạy thử (exporter mới chạy như một agent).

---

## Module 9 — Đánh giá và vận hành
**Đề bài:** Chọn một thay đổi prompt. Đo trước và sau trên cùng một case, **chạy mỗi bản 3 lần** để thấy độ dao động. Ghi vào `evals/results.md`.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Có số đo trước/sau (phủ, số bịa, điểm rubric, token), không chỉ nhận xét | ★ |
| ★ Báo cáo độ dao động giữa 3 lần chạy | ★ |
| ★ Nêu ít nhất một điều **chưa đo được** hoặc giới hạn của phép đo | ★ |
| Kết luận không vượt quá số liệu (ví dụ không kết luận từ một lần chạy) | |
| Chi phí tính theo token trên mỗi ticket đạt, không chỉ mỗi ticket | |
| Có kế hoạch ẩn danh dữ liệu và lưu phiên bản prompt | |

**Số tham chiếu (một lần chạy mỗi case, chưa có độ dao động):** case 1 khoảng 0,6–0,8 triệu token / 3 ticket; case 2 khoảng 1,1 triệu / 2 ticket; case 4 khoảng 0,6 triệu / 3 ticket. Học viên nên thử tái lập các số này.

---

## Capstone
**Đề bài:** mang một yêu cầu thật **đã ẩn danh**; ước lượng thời gian làm tay; chạy pipeline; ghi thời gian, token, số câu hỏi hữu ích; trình bày một chỗ AI giúp rõ rệt, một chỗ AI sai, một thay đổi đã làm kèm số đo.

| Tiêu chí | Bắt buộc |
|---|---|
| ★ Dữ liệu đầu vào đã ẩn danh, có người ký xác nhận | ★ |
| ★ Có số đo thật (thời gian, token) thay vì cảm nhận | ★ |
| ★ Có một chỗ **AI sai** được phát hiện bằng đối chiếu với nguồn, không phải do đoán | ★ |
| Mọi đáp án trong `answers.md` là của người có thẩm quyền, hoặc được gắn nhãn giả định | |
| Tối đa 2 ticket được viết đầy đủ (giới hạn quota) | |
| Một đề xuất cải tiến cho pipeline, có kèm cách kiểm chứng | |

**Cảnh báo đạo đức cho giảng viên:** ticket sinh ra từ đáp án giả định không được dùng như yêu cầu đã chốt. Các run mẫu trong repo (`runs/*/answers.md`) đều có nhãn "giả định để test".
