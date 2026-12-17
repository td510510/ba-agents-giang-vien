# Review — case4

Vòng review: 2/2 cho FR-002. FR-001 và FR-014 đã PASS ở vòng 1 (xem `review.round1.md`), không đổi nên không chấm lại; chỉ ghi lại điểm cũ.
Lưu ý: answers.md là GIẢ ĐỊNH để test pipeline, nên mọi kết luận chỉ có nghĩa là ticket nhất quán với giả định đó.

## Kiểm tra tất định

Lệnh: `python D:\Study\Teach\agents\scripts\validate_fr.py D:\Study\Teach\agents\runs\case4` (exit 0)

```
OK — tất cả ticket đạt kiểm tra tất định.
```

Lỗi BR-018 ở vòng 1 đã hết vì backlog.yaml bỏ BR-018 khỏi `rules` của FR-002 (dòng 48–49). Validator OK không có nghĩa nội dung đạt: các lỗi bên dưới validator không phát hiện được.

## Tổng quan

| FR | Điểm /16 | Rõ ràng | Đầy đủ | Nhất quán | Kiểm thử | Truy vết | Trung thực | Đúng tầng | INVEST | Kết luận |
|----|----------|---------|--------|-----------|----------|----------|------------|-----------|--------|----------|
| FR-001 | 14/16 | 2 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | PASS (vòng 1, không chấm lại) |
| FR-002 | 12/16 | 1 | 2 | 1 | 1 | 2 | 2 | 2 | 1 | REVISE (vòng 2/2: lỗi còn lại chuyển thành Open Question) |
| FR-014 | 14/16 | 1 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | PASS (vòng 1, không chấm lại) |

Ghi chú FR-002: vòng 1 là 13/16, vòng 2 là 12/16. Nhất quán và Kiểm thử không tăng vì lỗi chỉ được sửa một phần. INVEST giảm từ 2 xuống 1 vì bản sửa tạo ra một phụ thuộc vào FR-006 mà ticket không khai báo.

---

## FR-002 — REVISE (12/16), vòng 2/2

### Đã sửa so với vòng 1
- BR-018 không còn trong mục 5 và đã khớp backlog. (backlog)
- Mâu thuẫn BR-004/BR-013 đã có [ASSUMPTION #12]. Scenario BR-004 đã thêm "ngày hiện tại 15/04/2026" và đặt khoảng ngày của bộ lọc bao trùm cả ba yêu cầu. (writer)
- Scenario happy đã có một vế Then về BR-022. (writer, nhưng vế này chưa đạt, xem bên dưới)
- Đã bỏ A-017 khỏi mục 7. (writer)
- Scenario chặn ba lớp không còn gắn tag sai là BR-003. (writer, sửa một phần)

### Lỗi nghiêm trọng
- Không có. Không có chi tiết bịa, không có số liệu sai so với answers, không lẫn giải pháp kỹ thuật, và mỗi BR ở mục 5 đều có ít nhất một scenario.

### Lỗi vừa
- **[NHẤT QUÁN][writer] CHƯA SỬA:** Có 4 scenario vẫn không nêu "ngày hiện tại" hoặc khoảng ngày của bộ lọc. Theo chính [ASSUMPTION #12] (BR-013: mặc định hiển thị tháng hiện tại), kết quả của các scenario này phụ thuộc vào ngày chạy test:
  - `Quản lý CSKH xem danh sách đầy đủ các cột trên trình duyệt máy tính`: YC-1001 tạo ngày 10/03/2026, không có ngày hiện tại hay bộ lọc.
  - `Ban giám đốc xem danh sách`: "có 3 yêu cầu hoàn tiền", không có ngày tạo, không có ngày hiện tại, Then "đúng 3 dòng".
  - `Yêu cầu tạo sát nửa đêm được xếp vào ngày theo giờ Việt Nam`: YC-3001 thuộc ngày 01/04/2026, không có ngày hiện tại hay bộ lọc. Đây là scenario nhạy nhất vì nó kiểm thử ranh giới ngày, mà ranh giới tháng 31/03 và 01/04 lại trùng với bộ lọc mặc định theo tháng.
  - `Số tiền hiển thị theo VND, không có phần lẻ`: YC-3002 không có ngày tạo, không có ngày hiện tại hay bộ lọc.
  - Cách sửa: thêm vào mỗi scenario một Given dạng "ngày hiện tại là dd/mm/2026" và cho ngày tạo nằm trong tháng đó, hoặc thêm Given đặt khoảng ngày giống scenario BR-004. Hai scenario `Không có yêu cầu hoàn tiền nào` và `Nhân viên CSKH chỉ thấy thông báo từ chối` không bị ảnh hưởng vì hệ thống chưa có yêu cầu nào.
- **[KIỂM THỬ][writer] BR-022 vẫn chưa kiểm chứng được:** Vế Then mới, "danh sách hiển thị trọn vẹn trên trình duyệt máy tính và không có thông báo chặn theo loại thiết bị", có hai vấn đề. (1) "trọn vẹn" là từ mơ hồ. (2) Một hệ thống không làm gì cho BR-022 vẫn qua được vế này, nên đây vẫn là Gherkin giả. Hành vi duy nhất phân biệt được là hành vi trên điện thoại, mà hành vi đó đang là [OPEN] #10. Writer chọn một trong hai cách: (a) bỏ vế Then này, ghi ở mục 9 rằng BR-022 chỉ là phạm vi nghiệm thu, và đưa BR-022 vào danh sách BR chưa có AC chờ [OPEN] #10; (b) chờ trả lời #10 rồi viết scenario dùng điện thoại.
- **[NHẤT QUÁN][writer] Tag BR-019 chưa được thêm như writer báo:** Tag hiện tại của scenario `Vừa sai loại tài khoản vừa sai vai trò vừa lỗi tải dữ liệu thì chỉ báo lỗi tài khoản` là `# BR-021 (...); thứ tự chặn kế thừa FR-001, xem [ASSUMPTION #2]`, không có BR-019. Scenario này thực chất kiểm thử E1 (BR-019, tài khoản công ty), nhưng BR-019 không có ở mục 5 vì backlog không gán. Writer có hai cách: hoặc ghi "E1 kế thừa FR-001 (BR-019)" trong tag/comment, hoặc chỉ giữ ý thứ tự chặn. Gốc lỗi nằm ở backlog, xem mục [BACKLOG].
- **[INVEST][writer + backlog] Phụ thuộc mới chưa khai báo:** Scenario BR-004 bây giờ cần bộ lọc khoảng ngày của FR-006 mới chạy được. Tuy vậy, ở mục 10, FR-006 chỉ nằm trong "Liên quan" và "Ngoài phạm vi", còn `depends_on` trong backlog chỉ có FR-001. FR-006 cũng chưa được viết. Cần thêm FR-006 vào "Phụ thuộc" của mục 10 và vào `depends_on` của backlog, hoặc viết scenario BR-004 sao cho không cần bộ lọc.
- **[RÕ RÀNG][writer] When của scenario BR-004 có hai cách hiểu:** Given đặt khoảng ngày của bộ lọc từ trước, còn When là "mở màn hình báo cáo hoàn tiền". Theo BR-013, khi mở màn hình thì khoảng ngày mặc định là tháng hiện tại. Như vậy chưa rõ bộ lọc đã đặt có được giữ lại khi mở hay bị đưa về mặc định. Nên viết When là "áp bộ lọc khoảng ngày 01/01/2024–30/04/2026" sau khi mở.
- **[RÕ RÀNG][writer] Giữ nguyên từ vòng 1:** Ticket "xem danh sách" vẫn chưa xác định được hành vi cốt lõi: sắp xếp mặc định, chia trang ([OPEN] #8), và lần mở đầu hiển thị những gì ([OPEN] #9; #12 mới chỉ là giả định). Thêm vào đó, ngưỡng để coi là "không tải được dữ liệu" ở E3 chưa có giá trị cụ thể ([OPEN] #11). Các điểm này đã được đánh dấu đúng, nhưng vẫn trừ điểm Rõ ràng.

### Gợi ý
- [TRUY VẾT][writer + backlog] Mục 7 đã bỏ A-017 nhưng vẫn trích A-005. Dòng BR-003 ở mục 5 trích S-014 và A-005. Cả hai mã này đều không có trong frontmatter `sources` và mục 12, vì `sources` của FR-002 trong backlog cũng không có chúng. Đây là lỗi cùng loại với A-017 ở vòng 1.

### [BACKLOG] lỗi còn lại
- BR-004 trong backlog.yaml vẫn giữ nguyên câu chữ và chưa có câu hòa giải với BR-013. Cách hiểu ở [ASSUMPTION #12] mới chỉ có trong FR-002. Vì vậy FR-006 và FR-014 có thể hiểu theo cách khác.
- FR-002 được gán BR-003 nhưng không được gán BR-019, trong khi E1 và scenario chặn ba lớp kiểm thử hành vi của BR-019. Hậu quả là kiểm soát truy cập của FR-001 bị lặp ở FR-002 mà truy vết lại không đủ. Nên bỏ BR-003 khỏi FR-002 và chỉ giữ một scenario về thứ tự chặn, hoặc gán thêm BR-019.
- `depends_on` của FR-002 thiếu FR-006 (xem lỗi INVEST).
- `sources` của FR-002 thiếu S-014 và A-005, dù BR-003 được gán cho FR-002 lấy nguồn từ hai mã này.

### [VALIDATOR] không phát hiện được
- Mã S-/A- được trích trong thân ticket (A-005, S-014) nhưng không có trong frontmatter và mục 12. Lỗi này kiểm tra tất định được, nên bổ sung vào validator.
- Scenario có Given/Then dùng ngày cụ thể nhưng không có "ngày hiện tại" hoặc khoảng ngày. Có thể đưa vào validator dưới dạng cảnh báo heuristic, không chặn.
- Tag BR của scenario không khớp hành vi được kiểm thử. Lỗi này cần phán đoán nên vẫn là việc của critic.

### Open Questions chuyển cho người xử lý (hết 2 vòng review)
| # | Câu hỏi | Thuộc |
|---|---------|-------|
| RQ-1 | Thêm "ngày hiện tại" hoặc khoảng ngày cho 4 scenario: happy, Ban giám đốc, nửa đêm, VND. | writer |
| RQ-2 | BR-022 ở FR-002: bỏ AC và coi là phạm vi nghiệm thu, hay chờ [OPEN] #10 để viết scenario dùng điện thoại? | người dùng + writer |
| RQ-3 | Hòa giải BR-004 và BR-013 ngay trong backlog: có chấp nhận cách hiểu ở [ASSUMPTION #12] không? | người dùng + backlog |
| RQ-4 | Gỡ BR-003 khỏi FR-002, hay gán thêm BR-019 cho FR-002? | người dùng + backlog |
| RQ-5 | Thêm FR-006 vào `depends_on` của FR-002, hay viết lại scenario BR-004 sao cho không cần bộ lọc? | backlog + writer |
| RQ-6 | Bổ sung S-014 và A-005 vào `sources` của FR-002. | backlog |
| RQ-7 | Validator: kiểm tra mã S-/A- trích trong thân ticket có trong frontmatter. | validator |

---

## FR-001 — PASS (14/16), vòng 1, không chấm lại
Xem `review.round1.md`. Các lỗi vừa của vòng 1 (E3 mâu thuẫn [OPEN] #7, E3 không có scenario, thiếu biên "chưa đăng nhập") vẫn còn mở cho writer.

## FR-014 — PASS (14/16), vòng 1, không chấm lại
Xem `review.round1.md`. Các lỗi về scenario chấm điểm, điều kiện số người dùng đồng thời và template NFR vẫn còn mở.
