# Review — case4

Vòng review: 1/2. Phạm vi: FR-001, FR-002, FR-014. FR-006 và các FR khác cố ý chưa viết nên không chấm.
Lưu ý: answers.md là GIẢ ĐỊNH để test pipeline, nên mọi kết luận PASS chỉ có nghĩa là ticket nhất quán với giả định đó.

## Kiểm tra tất định

Lệnh: `python D:\Study\Teach\agents\scripts\validate_fr.py D:\Study\Teach\agents\runs\case4` (exit 1)

```
FAIL — 1 lỗi:
 - FR-002.md: section 5 thiếu BR của backlog: BR-018
```

FR-001 và FR-014 không có lỗi tất định.

## Kiểm tra riêng theo yêu cầu

| Hạng mục | Kết quả |
|----------|---------|
| Tên công nghệ (Redis, cache, lưu đệm, DB, API, framework) | Không có trong cả ba ticket. FR-014 chỉ nhắc "ràng buộc về công nghệ nêu trong S-003", không nêu tên. Đạt. |
| Thông báo nhất quán giữa ba ticket | Đạt. Bốn câu thông báo giống nhau từng ký tự ở mọi nơi xuất hiện: "Bạn cần đăng nhập bằng tài khoản công ty để truy cập báo cáo hoàn tiền." (FR-001, FR-002), "Bạn không có quyền xem hoặc xuất báo cáo hoàn tiền." (FR-001, FR-002), "Không có dữ liệu phù hợp" (FR-002), "Không tải được dữ liệu báo cáo hoàn tiền. Thời điểm cập nhật gần nhất: <...>." (FR-002, FR-014). Định dạng ví dụ "10:15 01/04/2026" cũng giống nhau. |
| Số trong FR-014 so với BR-016 và A-014 | Đạt. Các giá trị 1 giây, 100.000 yêu cầu, ≥ 95% số lần đo, xuất file không áp dụng, chỉ áp dụng cho mở báo cáo và áp bộ lọc đều khớp. Các biên do writer thêm (đúng 1,000 giây là không đạt, đúng 100.000 vẫn trong phạm vi, đúng 95% là đạt) suy ra đúng từ chữ "dưới" và "tối đa"/"ít nhất". |
| Bịa nguồn | Không có. Mọi mã S-/A-/BR- được trích đều có trong sources.md, answers.md, backlog.yaml; nội dung BR ở mục 5 khớp nguyên văn backlog. Những chi tiết không có nguồn (câu chữ thông báo, thứ tự chặn, định dạng tiền/ngày, cách tính lần đo) đều gắn [ASSUMPTION]. |

## Tổng quan

| FR | Điểm /16 | Rõ ràng | Đầy đủ | Nhất quán | Kiểm thử | Truy vết | Trung thực | Đúng tầng | INVEST | Kết luận |
|----|----------|---------|--------|-----------|----------|----------|------------|-----------|--------|----------|
| FR-001 | 14/16 | 2 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | PASS (có sửa nhỏ) |
| FR-002 | 13/16 | 1 | 2 | 1 | 1 | 2 | 2 | 2 | 2 | REVISE (validator FAIL do backlog, cộng lỗi của writer) |
| FR-014 | 14/16 | 1 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | PASS (có sửa; cần template NFR) |

Ghi chú FR-002: điểm không trừ vì thiếu BR-018 (theo chỉ đạo). REVISE vì 13/16 do lỗi của writer, và ticket cũng chưa qua validator.

---

## FR-001 — PASS (14/16)

### Lỗi nghiêm trọng
- Không có.

### Lỗi vừa
- [NHẤT QUÁN][writer] E3 (mục 4) khẳng định hệ thống "kiểm tra lại điều kiện ở bước 2 và 3" lúc xuất và từ chối nếu không còn thỏa. Như vậy hành vi khi quyền bị thu hồi giữa chừng đã được chốt, trong khi mục 11 [OPEN] #7 lại nói hành vi này chưa xác định. Cần chọn một: hoặc đánh E3 là [ASSUMPTION] gắn với #7, hoặc thu hẹp #7 thành "khi đang xem (chưa xuất)".
- [ĐẦY ĐỦ][writer] E3 không có scenario nào. Scenario "Nhân viên CSKH bị từ chối khi xuất" kiểm thử người chưa từng có quyền, không phải người "không còn thỏa điều kiện" ở bước 6. Thiếu scenario "Quản lý đã vào báo cáo, bị thu hồi vai trò, rồi chọn xuất thì thấy thông báo E2 và không tạo file".
- [ĐẦY ĐỦ][writer] Thiếu trường hợp biên "chưa đăng nhập / phiên hết hạn". E1 chỉ nói "không dùng tài khoản công ty". Cần ghi rõ người chưa đăng nhập rơi vào E1 hay vào một luồng khác; nếu chưa biết thì đưa vào mục 11.

### Gợi ý
- [KIỂM THỬ][writer] Scenario "Ban giám đốc ... xuất báo cáo" có Then "tiếp tục thao tác xuất" là vế khó quan sát. Nên viết thành kết quả quan sát được, ví dụ "không hiển thị thông báo từ chối và hệ thống chuyển sang bước xuất của FR-009".
- Thiếu scenario "tài khoản ngoài công ty gửi yêu cầu xuất" (E1 ở bước 6). Không bắt buộc vì BR-019 đã có scenario, nhưng nên thêm để đủ cặp xem/xuất.

---

## FR-002 — REVISE (13/16)

### Lỗi tất định (validator)
- `FR-002.md: section 5 thiếu BR của backlog: BR-018`
  - **Thuộc: backlog/orchestrator, không trừ điểm writer.** Backlog gán BR-018 (ghi lịch sử, giữ 2 năm) cho FR-002, nhưng writer được dặn không nhắc BR-018 vì nó thuộc FR-011. Mục 7 đã ghi việc ghi lịch sử xem thuộc FR-011.
  - **Chờ người dùng quyết** một trong hai cách: (a) bỏ BR-018 khỏi `rules` của FR-002 trong backlog.yaml, chỉ giữ ở FR-011; (b) giữ trong backlog và cho writer đưa BR-018 vào mục 5 kèm một scenario "xem báo cáo thì một bản ghi lịch sử được tạo".
  - **Cảnh báo:** BR-018 cũng được gán cho FR-003, FR-004, FR-009, FR-012. Nếu không sửa backlog thì validator sẽ báo đúng lỗi này cho cả bốn ticket đó khi viết.

### Lỗi nghiêm trọng
- Không có lỗi thuộc nhóm nghiêm trọng của rubric (không bịa, không sai số, không lẫn giải pháp, mọi BR trong mục 5 đều có scenario).

### Lỗi vừa
- [NHẤT QUÁN][writer + backlog] Scenario "Xem mọi trạng thái, mọi kênh, mọi khoảng thời gian" mở màn hình và kỳ vọng thấy YC-2001 (tạo 15/02/2024) và YC-2002 (20/11/2025). Điều này mâu thuẫn với BR-013 / A-011 đã duyệt: "mặc định hiển thị tháng hiện tại". Nếu hệ thống làm đúng FR-006 thì scenario này sẽ fail. Writer đã thấy mâu thuẫn (mục 11 [OPEN] #9) nhưng scenario vẫn đứng về một phía mà không gắn [ASSUMPTION].
  - Cách sửa của writer: trong Given, đặt bộ lọc khoảng ngày bao trùm cả ba ngày (hoặc nêu rõ "khi không áp bộ lọc khoảng ngày"), và gắn [ASSUMPTION] liên kết #9.
  - Phần của backlog: BR-004 ("mọi khoảng thời gian") và BR-013 (mặc định tháng hiện tại) cần một câu hòa giải, ví dụ "BR-004 là phạm vi được phép xem, BR-013 là phạm vi hiển thị mặc định".
- [NHẤT QUÁN][writer] Các scenario khác dùng ngày cố định (10/03/2026, 01/04/2026) nhưng không nêu "ngày hiện tại" hay bộ lọc. Vì vậy kết quả cũng phụ thuộc vào tháng chạy test, cùng gốc với lỗi trên. Cần thêm Given về bộ lọc khoảng ngày hoặc ngày chạy.
- [KIỂM THỬ][writer] BR-022 (chỉ dùng trên trình duyệt máy tính) chỉ xuất hiện trong Given của scenario happy, không có Then nào kiểm chứng được. Đây là scenario giả cho BR-022. Hành vi khi mở bằng điện thoại đang là [OPEN] #10, nên đây là chỗ đúng để nêu: hoặc đưa BR-022 sang FR-016 (backlog đã có FR-016 với BR-022), hoặc ghi rõ BR-022 ở ticket này chỉ là phạm vi nghiệm thu, không có hành vi kiểm thử.
- [NHẤT QUÁN][writer] Scenario "Vừa sai loại tài khoản vừa sai vai trò vừa lỗi tải dữ liệu ..." có tag `# BR-003, BR-021` nhưng thực chất kiểm thử BR-019 (tài khoản công ty). BR-019 không có trong mục 5 của FR-002 (backlog không gán). Tag đang sai so với hành vi được kiểm thử.
- [RÕ RÀNG][writer] Lần mở đầu tiên hiển thị những dòng nào (toàn bộ thời gian hay tháng hiện tại), thứ tự sắp xếp mặc định, và có chia trang hay không đều đang ở [OPEN] #8, #9. Đây chính là hành vi cốt lõi của ticket "xem danh sách", nên ticket chưa có một cách hiểu duy nhất. Đã được đánh dấu đúng, nhưng vẫn trừ điểm Rõ ràng.

### Gợi ý
- [TRUY VẾT][writer] Mục 7 trích A-017, nhưng A-017 không có trong frontmatter `sources` và mục 12. Nên thêm vào, hoặc bỏ trích dẫn vì việc kiểm tra thuộc FR-001.
- [INVEST][backlog] E1, E2 và hai scenario từ chối lặp lại nguyên hành vi của FR-001. Mỗi lần đổi câu thông báo sẽ phải sửa hai ticket. Gốc lỗi là backlog gán BR-003 cho FR-002. Nên chỉ giữ một scenario "người bị từ chối ở FR-001 không thấy 'Không có dữ liệu phù hợp'" (kiểm thử thứ tự chặn), bỏ phần còn lại.
- [VALIDATOR] Validator không phát hiện được hai loại lỗi trên: mã A-/S- được trích trong thân ticket nhưng thiếu ở frontmatter/mục 12, và tag BR của scenario không khớp hành vi. Loại thứ nhất kiểm tra tất định được, nên bổ sung vào validator.

---

## FR-014 — PASS (14/16)

### Lỗi nghiêm trọng
- Không có. Số liệu khớp BR-016/A-014, không có tên công nghệ, không bịa.

### Lỗi vừa
- [KIỂM THỬ][writer + template] Phần lớn scenario là Gherkin giả: Given/When đã ghi sẵn kết quả đo ("97 lần dưới 1 giây", "94 lần mất 0,900 giây và 6 lần mất 1,500 giây") rồi Then chỉ kết luận đạt/không đạt. Các scenario này kiểm thử phép tính tỷ lệ của người đo, không kiểm thử hệ thống; hệ thống không thể làm chúng fail. Chỉ scenario happy cần viết lại thành kiểm chứng được: "When thực hiện N lần ... Then ít nhất 95% số lần có thời gian < 1,000 giây". Các scenario biên (95/94 lần, 0,999/1,000 giây, 100.000/100.001) nên chuyển thành bảng "quy tắc chấm" ở mục 9, không để làm AC.
- [RÕ RÀNG][writer] Điều kiện đo chưa nêu số người dùng đồng thời. FR-015 lo phần "tối đa 10 người cùng lúc", nhưng FR-014 không nói phép đo này là 1 người dùng. Nếu không ghi thì kết quả đo FR-014 và FR-015 có thể chồng lấn. Thêm "đo với 1 người dùng" dưới dạng [ASSUMPTION], hoặc thêm vào [OPEN] #5.
- [RÕ RÀNG][writer] Khối lượng của lần đo "mở báo cáo" phụ thuộc [OPEN] #8 (mặc định tháng hiện tại hay toàn bộ). Scenario happy lại giả định "phạm vi lọc có 100000" ngay khi mở, nên cùng gốc với lỗi BR-004/BR-013 của FR-002. Cần ghi trong Given cách tạo phạm vi 100.000 (bộ dữ liệu thử + bộ lọc mặc định).

### Gợi ý
- [TRUY VẾT][writer] Mục 2 đặt tiền điều kiện "dùng trình duyệt máy tính" (BR-022/A-022) nhưng không trích A-022. Nên trích, hoặc chuyển sang điều kiện đo ở [OPEN] #5.
- [ĐÚNG TẦNG] Mục 11 #5 có "đo ở phía người dùng hay phía máy chủ". Câu này chấp nhận được vì là câu hỏi về điểm đo chứ không phải giải pháp, nhưng nên viết lại theo hành vi quan sát được: "đo từ thao tác của người dùng đến khi màn hình hiển thị đủ".
- ASSUMPTION #3 và OPEN #7 cùng nói về trường hợp > 100.000. Nên gộp thành một mục để người trả lời không phải trả lời hai lần.

### Đánh giá template cho NFR [template/validator]
Template FR hiện tại dùng được cho FR-014 nhưng phải gượng ở nhiều chỗ, và chính chỗ gượng đã sinh ra lỗi kiểm thử ở trên:
- Mục 1 (User story): chấp nhận được.
- Mục 3 (Main flow): phải bịa ra "luồng của một lần đo", trong đó bước 5 là việc của người kiểm thử chứ không phải hành vi hệ thống. Gượng.
- Mục 6 (Data & Validation): phải đổi thành "đại lượng đo", cột "Thông báo lỗi" hầu như là "Không áp dụng". Gượng nhưng nội dung có ích.
- Mục 7 (Permissions & Audit): gần như rỗng, chỉ lặp lại FR-001. Không có giá trị.
- Mục 8 (Gherkin): template ép "happy/alternative/exception" và "scenario biên cho mỗi ngưỡng", nên writer viết scenario chấm điểm thay vì scenario kiểm thử hệ thống.

**Kết luận: nên có template NFR riêng** (`type: nfr` trong frontmatter, validator nhận diện). Các mục tối thiểu:
1. Thuộc tính chất lượng & thao tác áp dụng
2. Chỉ số & ngưỡng (giá trị, phân vị/tỷ lệ)
3. Điều kiện đo (khối lượng dữ liệu, số người đồng thời, nền tảng, môi trường)
4. Phương pháp đo (điểm bắt đầu/kết thúc, cỡ mẫu tối thiểu)
5. Quy tắc chấm đạt/không đạt (biên, loại trừ, lần lỗi)
6. Ngoài phạm vi
7. Assumptions & Open Questions
8. Traceability
9. Acceptance Criteria: 1–2 scenario kiểm chứng ngưỡng trên hệ thống

Validator cần cho phép NFR bỏ mục 3, 6, 7 của template FR. Đây là việc của template/validator, không phải của writer.

---

## Tóm tắt trách nhiệm

| Lỗi | Ticket | Thuộc |
|-----|--------|-------|
| Thiếu BR-018 ở mục 5 (validator FAIL); sẽ lặp lại ở FR-003/004/009/012 | FR-002 | backlog/orchestrator (chờ người dùng quyết) |
| BR-004 "mọi khoảng thời gian" và BR-013 "mặc định tháng hiện tại" chưa hòa giải | FR-002, FR-014 | backlog + writer (scenario đứng về một phía) |
| E3 mâu thuẫn [OPEN] #7; E3 không có scenario; thiếu biên chưa đăng nhập | FR-001 | writer |
| BR-022 không có Then kiểm chứng; tag scenario sai (BR-019 gắn BR-003); A-017 thiếu ở traceability | FR-002 | writer |
| Lặp lại kiểm soát truy cập của FR-001 | FR-002 | backlog (gán BR-003) |
| Scenario chấm điểm thay vì kiểm thử hệ thống; thiếu điều kiện số người đồng thời | FR-014 | writer + template |
| Không có template NFR; validator ép đủ 12 mục cho NFR | FR-014 | template/validator |
| Không kiểm tra mã nguồn trích trong thân ticket có trong frontmatter | FR-002 | validator |
