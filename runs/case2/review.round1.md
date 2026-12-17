# Review — case2

Vòng review: 1/2. Phạm vi: FR-005, FR-006 (các FR khác chưa viết, không tính lỗi).
Kiểm tra tất định: `python D:/Study/Teach/agents/scripts/validate_fr.py D:/Study/Teach/agents/runs/case2` → "OK — tất cả ticket đạt kiểm tra tất định." Không có lỗi tất định.
Lưu ý: answers.md là giả định để test; "OK" được hiểu là chấp nhận Gợi ý trong questions.md.

Nhãn nguồn lỗi: **[WRITER]** = fr-writer sửa trong ticket; **[BACKLOG]** = decomposer sửa backlog.yaml (cần duyệt lại ở CHECKPOINT 2).

## Tổng quan
| FR | Điểm /16 | Kết luận |
|----|----------|----------|
| FR-005 | 9/16 (56%) | REVISE |
| FR-006 | 10/16 (63%) | REVISE |

Chi tiết điểm (Rõ ràng / Đầy đủ / Nhất quán / Kiểm thử / Truy vết / Trung thực / Đúng tầng / INVEST):
- FR-005: 1 / 1 / 1 / 1 / 1 / 1 / 2 / 1
- FR-006: 1 / 2 / 1 / 1 / 1 / 1 / 2 / 1

Không có lỗi nghiêm trọng theo định nghĩa của rubric (không có chi tiết bịa mà không gắn nhãn, không có ngưỡng sai, BR nào cũng có scenario, không lẫn giải pháp kỹ thuật). REVISE vì điểm dưới 14/16.

Thông báo giữa FR-005 và FR-006: đã so từng chữ. Năm câu chặn (E1–E5) và câu "Bạn đang xử lý yêu cầu <mã yêu cầu>." trùng nguyên văn. Không có lệch về câu chữ. Có lệch về nghĩa, xem mục chung C1.

---

## Lỗi chung cho cả hai FR

### C1 — [WRITER, sửa cả FR-005 và FR-006] Câu chặn dùng chữ "duyệt" nhưng cũng hiện khi người dùng thao tác từ chối và khi khách đã hủy
- FR-006 E1 "Bạn không có quyền duyệt yêu cầu này.", E4 "…không thể duyệt lại.", E5 "…trước khi duyệt." hiện ra khi người dùng bấm "Từ chối". Như vậy AC đang kiểm thử một câu mà chính ticket đã biết là sai ngữ cảnh (FR-006 mục 11 #5).
- Ở cả hai FR, E4 áp dụng cho "Khách đã hủy" với câu "Yêu cầu này đã có quyết định…", nhưng hủy là thao tác của khách, không phải một quyết định duyệt.
- Cách sửa: đề xuất ngay câu trung tính dùng chung cho hai FR (ví dụ "Bạn không có quyền xử lý yêu cầu này.", "Yêu cầu này không còn ở bước CSKH duyệt."), vẫn gắn [ASSUMPTION] chờ CSKH duyệt câu chữ. Không nên để câu sai chờ Open Question. Phải sửa đồng thời cả hai FR để câu chữ vẫn trùng nhau.

### C2 — [WRITER] Scenario gắn BR nhưng kết quả không phụ thuộc BR đó
- FR-005 dòng 126 và FR-006 dòng 126, "CSKH khác đang xử lý  # BR-020": kết quả chỉ phụ thuộc thao tác "Nhận xử lý" ([ASSUMPTION] #2), không phụ thuộc danh sách trạng thái ở BR-020. Gắn nhãn sai làm traceability đếm BR-020 là đã được kiểm thử. Cần đổi tag thành `# [ASSUMPTION] #2`.
- FR-005 dòng 140 và FR-006 dòng 140, "Yêu cầu đang chờ Quản lý duyệt  # BR-021": BR-021 quy định cách chuyển tiếp sau khi duyệt, còn việc chặn ở "Chờ quản lý duyệt" là BR-020 cộng với [ASSUMPTION] #3. Cần đổi tag thành `# BR-020, [ASSUMPTION] #3`.
- FR-006 dòng 168 "# BR-023, BR-020" và dòng 175 "# BR-020, BR-021": hai scenario này kiểm thử **thứ tự ưu tiên**, và thứ tự này là suy diễn (FR-006 mục 11 #6), không có BR nào quy định. Cần đổi tag thành `# [OPEN] #6`.
- FR-005 dòng 68, happy path (3.200.000đ → "Chờ hoàn tiền") gắn BR-021 nhưng thiếu BR-003, trong khi nhánh này phụ thuộc trực tiếp vào ngưỡng.
- FR-005 dòng 154 và FR-006 dòng 154, Then "chỉ có đúng một bản lưu vết…" thực chất kiểm thử BR-006/BR-033. FR-006 đã gắn BR-006, FR-005 chưa gắn.

### C3 — [WRITER] Danh sách trường hiển thị là suy diễn nhưng chưa gắn nhãn
- Bước 2 của cả hai FR ghi "mã yêu cầu, mã đơn hàng, số tiền hoàn, phương thức thanh toán, trạng thái". Không có S-xxx hay A-xxx nào quy định CSKH thấy các trường này (A-010 và A-012 chỉ nói về thông tin ngân hàng). Cần gắn [ASSUMPTION] và đưa vào mục 11.

### C4 — [WRITER] Mục NFR trái với A-017
- Cả hai FR ở mục 9 viết "Chưa có số đo cho … thời hạn xử lý của bước duyệt/từ chối (nguồn S-013 chỉ nói 'nhanh')". A-017 đã có giá trị: "CSKH duyệt trong 1 ngày làm việc" (BR-039). Câu hiện tại sai sự thật so với answers. Cách sửa: ghi "Thời hạn CSKH xử lý: 1 ngày làm việc (BR-039, A-017), do FR-015 kiểm thử". Chỉ giữ phần thời gian phản hồi của thao tác là [OPEN].

### C5 — [WRITER] Thiếu trường hợp yêu cầu quay lại "Chờ CSKH duyệt" sau khi Kế toán trả về (Q-023, BR-032)
- Mục open_items Q-023 trong backlog khai "affects: [FR-005, …]", nhưng FR-005 không có mục nào về việc này. Sau khi bị trả về: người xử lý cũ có còn giữ yêu cầu không, CSKH khác có nhận được không, và nếu duyệt lại thì sẽ có hai bản lưu vết duyệt. Điều này trái với Then "chỉ có đúng một bản lưu vết duyệt" ở FR-005 dòng 158. Cần thêm Open Question và nói rõ Then đó chỉ đúng khi yêu cầu chưa từng bị trả về.

### C6 — [BACKLOG] Thao tác "Nhận xử lý" không có BR và không có FR, nhưng cả hai ticket dựa vào nó
- Cả lock, E2, E5 và các scenario liên quan đều dựa vào [ASSUMPTION] #2. Nguồn không có (L-01 là câu LOW chưa được trả lời). Ticket đã gắn nhãn đúng nên không tính là bịa. Tuy vậy, đây là một chức năng riêng: nhận xử lý, chưa có cách nhả, chưa rõ tương tác với BR-025 (khách được hủy khi "chưa được CSKH xử lý"; không rõ nhận xử lý có tính là "đã xử lý" không), và chưa rõ liên quan đến nhắc quá hạn ở FR-015. Hiện chức năng này được mô tả hai lần, ở FR-005 và FR-006.
- Cách sửa: decomposer tách thành một FR riêng (hoặc bỏ đi), còn PO trả lời L-01. Sau đó FR-005 và FR-006 chỉ tham chiếu.

### C7 — [BACKLOG] Trùng phạm vi BR-018 (che số tài khoản)
- BR-018 được gán cho FR-005, FR-006 và FR-019 (NFR che theo vai trò), nên hai ticket có scenario giống hệt nhau. Nên để FR-019 sở hữu BR-018 và FR-005/FR-006 chỉ khai phụ thuộc. Ngoài ra, open_items Q-012 khai "affects" thiếu FR-006.

---

## FR-005 — REVISE (9/16)
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- [RÕ RÀNG][WRITER] Chưa định nghĩa thứ tự ưu tiên khi nhiều điều kiện chặn cùng xảy ra, trong khi có ít nhất ba scenario cần đến nó:
  - Dòng 140: Hoa không phải người xử lý và yêu cầu đang ở "Chờ quản lý duyệt". Có thể ra E2 hoặc E3.
  - Dòng 147: YC-2006 "Bị từ chối", không nói Lan đã nhận xử lý hay chưa. Có thể ra E4 hoặc E5.
  - Dòng 119: Kế toán bấm "Duyệt" trên yêu cầu chưa ai nhận. Có thể ra E1 hoặc E5.
  
  Bảng mục 6 xếp theo thứ tự vai trò → người xử lý → trạng thái, còn bước 4/6 xếp vai trò → trạng thái → người xử lý. Hai thứ tự này mâu thuẫn nhau (FR-006 mục 11 #6 đã phát hiện). Cần ghi rõ một thứ tự, gắn [ASSUMPTION], và sắp bảng mục 6 theo đúng thứ tự đó.
- [NHẤT QUÁN][WRITER] C4 (NFR trái với A-017).
- [ĐẦY ĐỦ][WRITER] C5 (trả về từ Kế toán, Q-023).
- [AC][WRITER] C2 (sai tag ở các dòng 68, 126, 140, 154).
- [AC][WRITER] Dòng 103 đặt một hành động ("Lan nhận xử lý rồi chọn 'Duyệt'") trong bước Then. Cần tách thành When/Then riêng, hoặc tách thành hai scenario.
- [RÕ RÀNG][WRITER] Câu thông báo thành công của nhánh chính (≤ 5.000.000đ) "Đã duyệt yêu cầu <mã>. Yêu cầu chuyển sang Kế toán để hoàn tiền." chỉ có trong AC. Bước 6 chỉ ghi "theo nhánh (mục 8)". Cần đưa câu này vào mục 3, giống A2 đã làm cho nhánh lớn.
- [TRUNG THỰC][WRITER] C3.
- [INVEST][BACKLOG] C6: ticket gộp cả màn chi tiết, nhận xử lý và duyệt.
### Gợi ý
- [WRITER] Bước 2 chỉ liệt kê thao tác "Nhận xử lý" và "Duyệt", còn FR-006 liệt kê thêm "Từ chối". Nên mô tả màn chi tiết thống nhất ở cả hai ticket, hoặc tham chiếu chung một chỗ.
- [WRITER] Chưa nói sau khi duyệt xong thì CSKH có còn là "người xử lý" không. Điều này ảnh hưởng đến trường hợp trả về (C5).
- [WRITER] C1: đổi câu chặn sang dạng trung tính (sửa đồng thời với FR-006).
- [BACKLOG] Sources của FR-005 trong backlog ([S-003, S-007, S-010, A-003, A-005, A-010, A-012]) thiếu A-006, A-015, A-018, A-023, là nguồn của BR-020 và BR-033 mà chính backlog gán cho FR này.

## FR-006 — REVISE (10/16)
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- [NHẤT QUÁN][WRITER] Tiền điều kiện (dòng 17) ghi "CSKH này đã chọn 'Nhận xử lý'", nhưng Main Flow bước 3–4 lại yêu cầu CSKH chọn "Nhận xử lý". Nếu tiền điều kiện đúng thì bước 3–4 và E5 ở bước 6 không bao giờ xảy ra. Cần bỏ vế đó khỏi tiền điều kiện. Trigger (dòng 14) cũng cần sửa cho khớp với luồng.
- [RÕ RÀNG][WRITER] C1: ba câu chặn dùng chữ "duyệt" trong ngữ cảnh từ chối. Ticket đã nêu ở mục 11 #5, nhưng vẫn đưa câu sai vào AC.
- [AC][WRITER] C2: sai tag ở các dòng 126, 140, 168, 175.
- [NHẤT QUÁN][WRITER] C4 (NFR trái với A-017).
- [TRUNG THỰC][WRITER] C3.
- [NHẤT QUÁN][WRITER] Nội dung BR khác với backlog:
  - BR-023 thêm vế "việc từ chối ở bước này cũng do CSKH thực hiện" và thêm nguồn A-011.
  - BR-024 bỏ "và Quản lý".
  
  Theo quy tắc ID ổn định, nội dung BR trong ticket phải trùng với backlog. Phần thu hẹp phạm vi nên viết ở mục 7 hoặc 10, không sửa vào câu BR.
- [INVEST][BACKLOG] C6. Thêm nữa: depends_on của FR-006 chỉ có FR-001, trong khi ticket dùng chung thao tác "Nhận xử lý" và các câu chặn của FR-005 (ticket đã nêu ở mục 11 #12). Decomposer cần thêm FR-005 vào depends_on, hoặc thêm FR "Nhận xử lý" theo C6.
### Gợi ý
- [WRITER] Bước 2 mô tả lại màn chi tiết nhưng thiếu cảnh báo tên chủ tài khoản (BR-017), trong khi FR-005 có. Cùng một màn hình nên mô tả giống nhau, hoặc chỉ tham chiếu FR-005. [BACKLOG] BR-017 chỉ gán cho FR-005.
- [WRITER] E2 và E5 "tại bước 8" chỉ xảy ra được khi có cơ chế nhả hoặc chuyển người xử lý, mà cơ chế này chưa tồn tại ([ASSUMPTION] #2). Nên ghi rõ, hoặc bỏ "bước 8" khỏi E2 và E5.
- [WRITER] C5: yêu cầu bị Kế toán trả về rồi bị CSKH từ chối. Cần làm rõ người xử lý, và Then "chỉ có đúng một bản lưu vết từ chối" ở dòng 158. [BACKLOG] open_items Q-023 "affects" nên thêm FR-006.
- [BACKLOG] Sources của FR-006 trong backlog ([S-010, S-016, A-005, A-011]) thiếu S-003, A-006, A-012, A-015, A-018, A-023, là nguồn của BR-018, BR-020, BR-021, BR-023 và BR-033 đã gán cho FR này.
- Điểm tốt (để fr-writer giữ, không phải lỗi): đã phát hiện và nêu thứ tự ưu tiên (mục 11 #6), có ca biên đơn lớn bị từ chối, và dữ liệu test lý do đã gắn nhãn (mục 11 #7).

---

## Việc cần làm
- **fr-writer (vòng 2):** C1, C2, C3, C4, C5. FR-005: thứ tự ưu tiên, Then chứa hành động, câu thông báo nhánh chính. FR-006: tiền điều kiện và trigger, nội dung BR-023 và BR-024.
- **decomposer (backlog.yaml, cần duyệt lại ở CHECKPOINT 2):** C6 (FR hoặc BR cho "Nhận xử lý", depends_on của FR-006), C7 (người sở hữu BR-018, affects của Q-012), affects của Q-023 thêm FR-006, bổ sung sources cho FR-005 và FR-006.
- **Người dùng/PO:** trả lời L-01 (nhận xử lý / khóa yêu cầu) để gỡ [ASSUMPTION] #2 ở cả hai FR.
- Nếu sau vòng 2 còn lỗi thì chuyển các lỗi đó thành Open Question.
