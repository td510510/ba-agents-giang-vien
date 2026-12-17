# Review — case2

Vòng chấm: 4. Đây là lần chấm lại sau khi người dùng sửa tay. Phạm vi gồm FR-005 và FR-006; các FR khác cố ý chưa viết nên không tính lỗi. Bản review trước lưu ở `review.round3.md` (trước nữa là `review.round1.md`, `review.round2-old.md`).

Kiểm tra tất định: chạy `python D:/Study/Teach/agents/scripts/validate_fr.py D:/Study/Teach/agents/runs/case2` cho kết quả "OK — tất cả ticket đạt kiểm tra tất định." Validator bản mới đã so với backlog các mục sau: rules, nguyên văn BR, front matter `sources`, dòng "Phụ thuộc" với `depends_on`, và phụ thuộc vòng. Chạy thêm `--all` thì chỉ báo lỗi "Backlog có FR-0xx nhưng chưa có file" cho các FR chưa viết, nên không tính.

Lưu ý: answers.md chỉ là giả định để test. Câu trả lời "OK" được hiểu là chấp nhận phần Gợi ý trong questions.md.

Nhãn nguồn lỗi: **[WRITER]** do fr-writer sửa. **[BACKLOG]** do decomposer sửa backlog.yaml, sau đó phải duyệt lại ở CHECKPOINT 2. **[VALIDATOR]** sửa ở scripts/validate_fr.py.

## Tổng quan
| FR | Điểm /16 | Kết luận |
|----|----------|----------|
| FR-005 | 15/16 (94%) | **PASS**. Không có lỗi nghiêm trọng. Điểm bị trừ duy nhất nằm ở INVEST, do backlog |
| FR-006 | 13/16 (81%) | **REVISE**. Đã quá 2 vòng, nên phần còn lại chuyển thành Open Question |

Điểm từng tiêu chí, theo thứ tự Rõ ràng / Đầy đủ / Nhất quán / Kiểm thử / Truy vết / Trung thực / Đúng tầng / INVEST:
- FR-005: 2 / 2 / 2 / 2 / 2 / 2 / 2 / 1
- FR-006: 2 / 1 / 1 / 2 / 2 / 2 / 2 / 1

Theo định nghĩa của rubric, cả hai ticket đều không có lỗi nghiêm trọng. Ngưỡng ở FR-005 khớp A-003: đúng 5.000.000đ thì không cần Quản lý, 5.000.001đ thì cần. Mọi BR đều có scenario. Không có giải pháp kỹ thuật lẫn vào. Không có chi tiết bịa mà thiếu nhãn.

---

## Đối chiếu các sửa tay với review vòng 3
| Mục vòng 3 | Tình trạng |
|---|---|
| D1: FR-015 nằm trong "Phụ thuộc" (FR-005, FR-006) | **Đã hết.** Dòng "Phụ thuộc" của FR-005 là [FR-001] và của FR-006 là [FR-001, FR-005], đúng `depends_on`. FR-015 đã chuyển sang dòng "Liên quan". Validator bản mới cũng kiểm tra điểm này |
| T1: FR-005, kiểu dữ liệu của "Số tiền hoàn" không có nguồn | **Đã hết, còn một chỗ hở nhỏ.** Ô này nay ghi "Số tiền, đơn vị VND [ASSUMPTION #6]" và cụm "hệ thống cấp" đã bị bỏ. Tuy vậy nội dung của #6 chỉ nói về *danh sách trường* hiển thị, không nói gì về đơn vị VND. Xem phần Gợi ý của FR-005 |
| F6-3: FR-006, lập luận sai "nhiều bản lưu vết từ chối" | **Mới hết một nửa.** Câu sai trong #10 đã bị bỏ. Nhưng Given của scenario "Từ chối lần thứ hai" vẫn còn vế "và YC-3015 chưa từng bị Kế toán trả về" (dòng 178). Vế này là phần còn sót của đúng lập luận sai đó |
| T2: FR-006, nguồn của tên ngân hàng và tên chủ tài khoản | **Đã hết ở phía writer.** Mục #6 nay ghi đúng: A-010 nêu các trường tài khoản và A-012 nêu việc che số. #6 cũng ghi rõ rằng hai nguồn này chưa có trong `sources` của backlog. Phần còn lại thuộc backlog |
| F6-4: scenario BR-021 không tách được nhánh đơn lớn bị CSKH từ chối | **Còn nguyên** |
| INVEST: "Nhận xử lý" nằm chung ticket với Duyệt/Từ chối | **Còn nguyên** (backlog, L-01) |
| V2', V3, V4 (validator) | **Đã sửa.** Chỉ khớp dòng `Scenario:` hoặc dòng tag. Đã so nguyên văn BR, `sources` và dòng "Phụ thuộc" |

---

## FR-005 — PASS (15/16)
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- [INVEST][BACKLOG] Ticket gồm hai hành vi người dùng thấy được: "Nhận xử lý" (BR-043) và "Duyệt". Backlog chỉ ngầm cho FR-005 sở hữu "Nhận xử lý", qua ghi chú ở FR-006: "dùng chung… nên thêm FR-005 vào depends_on". Việc có tách "Nhận xử lý" thành FR riêng hay không vẫn đang mở ở L-01. Lỗi này không chặn PASS.
### Gợi ý (không trừ điểm)
- [WRITER] Mục 6, dòng "Số tiền hoàn" có gắn [ASSUMPTION #6], nhưng nội dung #6 không nhắc đến "đơn vị VND". Nên bổ sung vào #6 câu: "đơn vị VND lấy theo BR-015/A-008 của FR-001, không thuộc rules của FR-005". Cách khác là bỏ chữ "đơn vị VND".
- [WRITER] Scenario happy đầu tiên (3.200.000đ) chỉ gắn BR-021, trong khi Then dựa vào BR-003. Nên gắn thêm BR-003.
- [WRITER] Scenario "Duyệt lần thứ hai" có Then "chỉ có đúng một bản lưu vết duyệt", tức là đang kiểm BR-006. Given của scenario này lại dựa vào [OPEN #10]. Nên gắn thêm BR-006 và [OPEN #10].
- [WRITER] Ba scenario kiểm thứ tự ưu tiên chưa gắn lại [ASSUMPTION #3].
- [WRITER] Chưa có scenario nào cho E1 tại bước 4, tức trường hợp người không phải CSKH chọn "Nhận xử lý".

## FR-006 — REVISE (13/16)
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- [ĐẦY ĐỦ][BACKLOG + WRITER] **F6-4 (còn nguyên):** scenario "CSKH từ chối thì yêu cầu kết thúc, không sang Quản lý hay Kế toán" (# BR-021) dùng số tiền 2.700.000đ.
  - Đơn 2.700.000đ dù được duyệt cũng không bao giờ sang "Chờ quản lý duyệt". Vì vậy vế "không phải Chờ quản lý duyệt" trong Then không kiểm chứng được điều gì.
  - Nhánh nghiệp vụ chính của A-005/Q-005, "đơn lớn bị CSKH từ chối thì kết thúc, không lên Quản lý", hiện **không có scenario nào kiểm thử**.
  - Validator không chặn một scenario 8.500.000đ gắn # BR-021. Nhưng con số này cần ngưỡng của BR-003 (S-007, A-003), mà BR-003 không thuộc rules của FR-006, còn A-003 và S-007 không có trong `sources` của backlog. Nếu writer tự thêm thì ticket sẽ mất truy vết.
  - Cách sửa:
    1. [BACKLOG] Thêm BR-003, S-007, A-003 vào FR-006. Cách khác là chỉ định một FR khác kiểm thử nhánh này. Sau đó duyệt lại ở CHECKPOINT 2.
    2. [WRITER] Thêm scenario với yêu cầu 8.500.000đ ở "Chờ CSKH duyệt". CSKH từ chối thì trạng thái phải là "Bị từ chối", không phải "Chờ quản lý duyệt".
    3. [WRITER] Giữ hoặc bỏ scenario 2.700.000đ. Nếu giữ thì bỏ vế "không phải Chờ quản lý duyệt" trong Then.
- [NHẤT QUÁN][WRITER] **F6-3 (phần còn sót):** dòng 178, Given của scenario "Từ chối lần thứ hai" vẫn ghi "và YC-3015 chưa từng bị Kế toán trả về".
  - Đây là điều kiện không bao giờ sai. "Bị từ chối" là trạng thái cuối (BR-020), và Kế toán chỉ trả về yêu cầu đã duyệt (BR-031, A-023).
  - Vì vậy vế này gợi ý sai rằng một yêu cầu có thể bị từ chối nhiều lần nếu từng bị trả về. Đó chính là lập luận vừa bị gỡ khỏi #10.
  - Cách sửa: bỏ vế này khỏi Given.
- [INVEST][BACKLOG] Giống FR-005. Ngoài ra FR-006 kiểm thử lại "Nhận xử lý" ở hai scenario: "CSKH nhận xử lý yêu cầu thành công" và "CSKH khác đang xử lý, chọn Nhận xử lý". Hai scenario này trùng hẳn với FR-005, trong khi FR-006 đã khai phụ thuộc FR-005.
### Lỗi nhỏ
- [TRUY VẾT][BACKLOG] Bước 2 hiển thị tên ngân hàng và tên chủ tài khoản. Nguồn của hai trường này là A-010, và #6 đã ghi đúng điều đó. Tuy vậy A-010 không có trong `sources` của FR-006 ở backlog, nên front matter và mục 12 không liệt kê nó. Writer không tự thêm được vì validator so `sources` với backlog. Cách sửa: [BACKLOG] thêm A-010 vào `sources` của FR-006. Không trừ điểm Truy vết vì chi tiết này đã có nguồn ghi rõ trong ticket.
### Gợi ý
- [WRITER] [OPEN] #19 có chủ sở hữu là "Decomposer, PO (Hùng)". Decomposer là một agent, không thể chịu trách nhiệm cho Open Question. Nên chỉ để PO (Hùng). Nếu backlog sửa theo F6-4 thì đóng #19.
- [WRITER] Mục 10 nên ghi "Cảnh báo tên chủ tài khoản (BR-017) thuộc FR-005", để tester không hiểu nhầm là màn từ chối không có cảnh báo.
- [WRITER] Bỏ hai scenario "Nhận xử lý" bị trùng. Cách khác là gắn nhãn rõ đó là kiểm thử hồi quy của FR-005.

---

## Lỗi của validator (còn lại, nhỏ)
- **V5 — [VALIDATOR]** Validator chưa kiểm tra hai điểm sau:
  - mã nguồn (S-/A-) được nhắc trong thân ticket nhưng không có trong `sources`, ví dụ A-010 ở #6 của FR-006;
  - mục 12 (Traceability) có khớp với front matter hay không.
  
  Lần này điều đó không gây lỗi sai kết luận, vì writer đã tự ghi chú.
- Validator không phát hiện được scenario "rỗng nghĩa" như F6-4, nơi Then khẳng định một điều mà Given không thể vi phạm. Đây là việc cần phán đoán, phải do reviewer làm, không nên đưa vào validator.

## Chuyển thành Open Question (đã quá 2 vòng, người xử lý quyết định)
| # | Nội dung | Ticket | Nguồn lỗi | Người xử lý |
|---|----------|--------|-----------|-------------|
| OQ-R3 | Nhánh "đơn lớn bị CSKH từ chối": thêm BR-003, S-007, A-003 vào FR-006 (hoặc chỉ định FR khác kiểm thử nhánh này), rồi thêm scenario 8.500.000đ (F6-4) | FR-006, backlog | BACKLOG + WRITER | Decomposer (duyệt ở CHECKPOINT 2), BA |
| OQ-R2' | Bỏ vế "chưa từng bị Kế toán trả về" trong Given của "Từ chối lần thứ hai" (F6-3, phần còn sót) | FR-006 | WRITER | BA |
| OQ-R4' | Thêm A-010 vào `sources` của FR-006 trong backlog. Bổ sung nguồn cho "đơn vị VND" vào #6 của FR-005 | FR-005, FR-006 | BACKLOG (A-010), WRITER (#6) | Decomposer, BA |
| OQ-R5 | Tách "Nhận xử lý" thành FR riêng, hoặc ghi rõ trong backlog rằng FR-005 sở hữu thao tác này và bỏ các scenario trùng ở FR-006. Trả lời L-01 | FR-005, FR-006 | BACKLOG | PO (Hùng) |
| OQ-R6' | V5: kiểm tra mã nguồn trong thân ticket so với `sources`, và mục 12 so với front matter | scripts/validate_fr.py | VALIDATOR | Người bảo trì pipeline |

Các mục đã đóng so với vòng 3: OQ-R1 (D1), OQ-R2 phần trong #10, OQ-R4 phần T1/T2 phía writer, OQ-R6 phần V2', V3, V4.

FR-006 sẽ đạt 15/16 và PASS nếu làm xong OQ-R3 và OQ-R2', vì khi đó Đầy đủ và Nhất quán đều lên 2. Phần INVEST còn lại phụ thuộc vào quyết định ở OQ-R5.
