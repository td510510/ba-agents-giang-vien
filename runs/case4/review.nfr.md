# Review NFR — case4 / FR-014 (bản viết lại theo template-nfr.md)

Vòng review: 2/2 cho FR-014. Bản cũ: `fr.v1/FR-014.md` (14/16, xem `review.round1.md`). FR-001, FR-002 không chấm lại.
Lưu ý: answers.md là GIẢ ĐỊNH để test pipeline.

## Kiểm tra tất định

Lệnh: `python D:\Study\Teach\agents\scripts\validate_fr.py D:\Study\Teach\agents\runs\case4` (exit 0)

```
OK — tất cả ticket đạt kiểm tra tất định.
```

Validator không có nhánh riêng cho NFR (chỉ nhận diện tên mục "9. NFR"); nó vẫn bắt buộc đủ 3 tag @happy/@alternative/@exception, và chính yêu cầu này đẩy writer gắn tag cho các scenario không phải phép đo (xem Lỗi vừa).

## Tổng quan

| FR | Điểm /16 | Rõ ràng | Đầy đủ | Nhất quán | Kiểm thử | Truy vết | Trung thực | Đúng tầng | INVEST | Kết luận |
|----|----------|---------|--------|-----------|----------|----------|------------|-----------|--------|----------|
| FR-014 (mới) | 13/16 | 1 | 2 | 1 | 1 | 2 | 2 | 2 | 2 | REVISE → hết 2 vòng: các lỗi còn lại chuyển thành Open Question/việc của template |
| FR-014 (v1, điểm round1) | 14/16 | 1 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | PASS |
| FR-014 (v1, chấm lại cùng chuẩn) | 12–13/16 | 1 | 2 | 1 | 0–1 | 1 | 2 | 2 | 2 | — |

Điểm thấp hơn round1 KHÔNG có nghĩa bản mới kém hơn: round1 chấm Nhất quán của v1 quá dễ (v1 có cùng lỗi BR-013 và cùng lỗi trỏ sai mục). Chấm cùng chuẩn thì bản mới bằng hoặc hơn v1. Thang 0–2 không đủ độ phân giải để thấy cải thiện ở tiêu chí Kiểm thử [rubric].

## Kiểm tra riêng theo yêu cầu

| # | Hạng mục | Kết quả |
|---|----------|---------|
| 1 | Scenario có thể làm hệ thống fail, hay kết quả đo viết sẵn? | Không còn scenario nào viết sẵn kết quả đo ở Given/When. Đây là lỗi chính của v1 và đã sửa. Hệ thống CÓ THỂ fail 3/7 scenario: "Mở báo cáo với 100000", "Áp bộ lọc với 100000", "Biên khối lượng 99999". Scenario "Không tải được dữ liệu" kiểm thử được nửa đầu (thông báo, không có dòng số liệu), còn nửa sau "lần đo tính là không đạt" là quy tắc chấm. 3 scenario hệ thống KHÔNG thể làm fail vì Then là chỉ dẫn cho người đo: "Biên tỷ lệ và thời gian" (đếm lần < 1,000 giây, ≥ 95 thì đạt), "Xuất file không bị chấm" (tỷ lệ tính trên 100 lần mở), "Vượt 100000" (kết quả không dùng để kết luận). |
| 2 | Biên đủ chưa? | Khối lượng với thao tác mở: đủ 99.999 / 100.000 / 100.001. Khối lượng với thao tác áp bộ lọc: chỉ có 100.000, không có scenario ngoài phạm vi. Biên thời gian (0,999 / 1,000 giây) và biên tỷ lệ (95% / 94%) không dựng được trên hệ thống thật, nên chỉ ghi được dưới dạng quy tắc chấm. Writer đã ghi đúng ở mục 6 và mục 9, nhưng template vẫn ép đưa vào AC. Cận dưới 0 yêu cầu (nằm trong phạm vi theo mục 6) không có scenario; chấp nhận được. |
| 3 | Số khớp BR/answers? | Khớp: dưới 1 giây (strict <), tối đa 100.000 (gồm 100.000), ít nhất 95% (gồm 95%), xuất file không áp dụng, chỉ áp dụng cho mở báo cáo và áp bộ lọc (BR-016, A-014). 100 lần đo, 250.000 và 50.000 là dữ liệu thử, đã gắn [ASSUMPTION #2]. Thông báo E2 giống từng ký tự với FR-002 E3. Lệch: ASSUMPTION #6 nói "chưa rõ lần mở đầu tiên hiển thị tháng hiện tại hay toàn bộ", trong khi BR-013/A-011 đã duyệt là "mặc định hiển thị tháng hiện tại" (xem Lỗi vừa). |
| 4 | Không tên công nghệ? | Đạt. Grep không thấy Redis/cache/lưu đệm/API/DB/máy chủ. Cụm "phía máy chủ" của v1 đã bỏ. S-003 chỉ được nhắc là "ràng buộc về công nghệ", đúng A-018. |

---

## FR-014 — REVISE (13/16), vòng 2/2

### Lỗi nghiêm trọng
- Không có. Không bịa, số khớp BR-016/A-014, không lẫn giải pháp. BR-016 có scenario kiểm thử được.

### Lỗi vừa
- [KIỂM THỬ][template, một phần writer] 3/7 scenario không phải phép đo trên hệ thống (dòng 80–85, 88–92, 95–99), và scenario dòng 102–108 lẫn một Then chấm điểm. Đây đúng là dạng "Gherkin giả" của rubric: không bản cài đặt nào làm các scenario này fail. Nguyên nhân gốc là template mục 8 bắt buộc AC có "đúng ngưỡng, ngay trên, ngay dưới của từng số trong BR (kể cả ... tỷ lệ lần đạt)" và "một scenario cho điều kiện ngoài phạm vi". Với thời gian và tỷ lệ, không thể dựng hệ thống ra đúng 1,000 giây hay đúng 95%, nên writer chỉ còn cách viết quy tắc chấm dưới dạng Gherkin. Cách sửa:
  - Template: biên thời gian và biên tỷ lệ ghi ở mục 6/9 (quy tắc chấm), không ghi ở AC. AC chỉ yêu cầu biên khối lượng/tải (thứ dựng được). Scenario ngoài phạm vi chỉ viết khi nguồn nêu hành vi quan sát được; chưa có thì ghi [OPEN], không viết scenario.
  - Writer: bỏ 2 scenario "Biên tỷ lệ và thời gian" và "Vượt 100000" khỏi AC (nội dung đã có ở mục 6, 9, E1, ASSUMPTION #4). Scenario xuất file chỉ đáng giữ nếu đổi Then thành điều hệ thống có thể fail. Nếu nguồn không nêu điều đó thì bỏ.
- [NHẤT QUÁN][writer + backlog] Ba điểm lệch với BR-013/A-011 ("mặc định hiển thị tháng hiện tại", đã duyệt):
  - ASSUMPTION #6 coi chuyện này là "chưa rõ".
  - Scenario happy (dòng 60) dựng 100.000 yêu cầu bằng cách "đặt khoảng ngày của bộ lọc bao trùm" rồi mới "mở" báo cáo. Như vậy phép đo là mở báo cáo với bộ lọc không mặc định, và phụ thuộc việc bộ lọc được giữ lại khi mở lại. Không nguồn nào nêu hành vi giữ bộ lọc.
  - Các scenario 99.999, 100.001 và xuất file không nói phạm vi lọc được dựng thế nào.

  Cách sửa không phụ thuộc OPEN: "bộ dữ liệu thử có 100000 yêu cầu, tất cả có ngày tạo trong tháng hiện tại", rồi bỏ ASSUMPTION #6. Phần của backlog: BR-004 "mọi khoảng thời gian" và BR-013 vẫn chưa được hòa giải (đã nêu ở round1, chưa xử lý).
- [NHẤT QUÁN][writer] Mục 2 (dòng 21) gán "điểm bắt đầu và kết thúc của phép đo" cho [OPEN #7], nhưng #7 không nhắc nội dung này; nội dung nằm ở [ASSUMPTION #1]. Phải trỏ đúng mục.
- [RÕ RÀNG][writer] "1,000 giây" (dòng 22, 28, 46, 63, 84, 113–115) dễ bị đọc thành một nghìn giây, nhất là khi Jira CSV đến tay người đọc quen định dạng tiếng Anh, và đứng cạnh "100.000" dùng dấu chấm. Nên viết "1 giây (1000 mili giây)", hoặc thống nhất dùng mili giây: "< 1000 ms", "999 ms đạt". Lỗi này có từ v1.
- [RÕ RÀNG][writer] Phần lớn điều kiện đo còn [OPEN #7]: môi trường, trình duyệt, cỡ mẫu tối thiểu, khoảng thời gian đo. Điểm đầu/cuối của phép đo vẫn là [ASSUMPTION #1]. Ticket đã đánh dấu đúng, nhưng vẫn chưa có một cách đo duy nhất. Hết vòng review nên chuyển các mục này cho người xử lý (Ban giám đốc / Trưởng nhóm kỹ thuật) như đã ghi ở mục 11.

### Gợi ý
- [TRUY VẾT][writer] Scenario áp bộ lọc dùng tiêu chí "khoảng ngày và trạng thái". Hai tiêu chí này có nguồn (BR-013/A-011) nhưng ticket không trích. Thêm "(BR-013)" vào Given, hoặc thêm A-011 vào mục 12.
- [ĐẦY ĐỦ][writer] Bản mới bỏ OPEN "FR-006 chưa viết nên tên thao tác áp bộ lọc chưa thống nhất" (v1 #9). FR-006 vẫn chưa viết, nên cần đưa lại câu này.
- [ĐẦY ĐỦ][writer] Áp bộ lọc chưa có scenario ngoài phạm vi (> 100.000). Chỉ thêm nếu tách được thành phép đo thật. Nếu không thì để E1 phủ chung cho cả hai thao tác, và E1 nên ghi rõ điều đó.
- [KIỂM THỬ][writer] Scenario 99.999 không có giá trị kiểm thử: mức đã đạt ở 100.000 thì gần như chắc chắn đạt ở 99.999. Nó chỉ có mặt để thỏa nghi thức "ngay dưới ngưỡng" của template. Có thể bỏ, hoặc thay bằng một khối lượng điển hình (ví dụ tháng hiện tại có ít dữ liệu) [ASSUMPTION].
- [ĐÚNG TẦNG] OPEN #10 ("lần mở đầu tiên sau khi dữ liệu thay đổi") thực chất là câu hỏi về lần đo "nguội/nóng", gần với giải pháp lưu đệm. Câu chữ hiện vẫn mô tả hành vi nên chấp nhận được. Không thêm chi tiết kỹ thuật.
- [TEMPLATE] Ví dụ trong template-nfr mục 8 viết "Then <chỉ số> ≤ <ngưỡng>" và "hoàn tất trong ≤ 1 giây". Cách viết này mâu thuẫn với "dưới 1 giây" (strict <) của BR-016. Writer đã không chép theo, nhưng template phải sửa để ticket khác không đổi ngưỡng.
- [VALIDATOR] Với ticket có tiêu đề "NFR -": (a) không nên bắt buộc đủ 3 tag @happy/@alternative/@exception; (b) có thể kiểm tra tất định rằng mỗi Then của scenario NFR chứa một ngưỡng số, và Given/When không chứa cụm kiểu "N lần mất X giây". Bổ sung hai kiểm tra này sẽ bắt được lỗi viết sẵn kết quả của v1.

## So sánh với bản cũ (v1) theo tiêu chí

| Tiêu chí | Hướng | Cụ thể |
|----------|-------|--------|
| Rõ ràng | Hơn | Đã thêm điều kiện "1 người dùng" [ASSUMPTION #3], tách rõ khỏi FR-015 (lỗi round1). Main flow chỉ còn thao tác của người dùng thật, bỏ bước 5 "người kiểm thử lặp lại". Vẫn còn: "1,000 giây", điều kiện đo [OPEN]. |
| Đầy đủ | Ngang | Thêm biên 99.999 và quy tắc chấm biên ở mục 9. Mất OPEN về FR-006 chưa viết. |
| Nhất quán | Ngang (cả hai đều 1 nếu chấm cùng chuẩn) | Cả hai bản đều lệch với BR-013, và đều có chỗ trỏ sai giữa điều kiện đo và mục 11. Bản mới gộp ASSUMPTION #3/OPEN #7 của v1 thành một mục (#4), đúng gợi ý round1. |
| Kiểm thử | Hơn rõ rệt (điểm vẫn 1) | v1: 7/9 scenario viết sẵn kết quả đo, hệ thống không thể fail. Bản mới: 0 scenario viết sẵn kết quả, 3–4/7 là phép đo thật với Then so ngưỡng. Còn 3 scenario chấm điểm. |
| Truy vết | Hơn | Bỏ tiền điều kiện "trình duyệt máy tính" không trích A-022, đưa vào OPEN #7. Vẫn chưa trích BR-013 cho tiêu chí lọc. |
| Trung thực | Ngang | Cả hai bản đều gắn nhãn mọi suy diễn. |
| Đúng tầng | Hơn nhẹ | Bỏ "đo ở phía người dùng hay phía máy chủ". Mục 7 ghi "Không áp dụng" thay vì lặp lại FR-001. |
| INVEST | Ngang | Một thuộc tính, phụ thuộc FR-002/FR-006 đã khai báo, FR-015 tách riêng. |

## Chuyển thành Open Question (hết vòng 2/2)
1. Phép đo "mở báo cáo" dựng 100.000 yêu cầu bằng dữ liệu trong tháng hiện tại (theo BR-013) hay bằng bộ lọc được giữ lại? Nếu là bộ lọc được giữ lại thì cần nguồn cho hành vi giữ bộ lọc. (Ban giám đốc; backlog: hòa giải BR-004/BR-013)
2. Điều kiện đo [OPEN #7], cách xác định không tải được dữ liệu [OPEN #9], cập nhật dữ liệu trong lúc đo [OPEN #8], lần mở đầu sau khi dữ liệu thay đổi [OPEN #10]. (Trưởng nhóm kỹ thuật / Ban giám đốc)
3. Mong đợi khi phạm vi lọc > 100.000 yêu cầu [ASSUMPTION #4]. (Ban giám đốc)

## Tóm tắt trách nhiệm

| Lỗi | Thuộc |
|-----|-------|
| AC bắt buộc biên thời gian/tỷ lệ và scenario ngoài phạm vi, nên sinh scenario chấm điểm | template |
| Ví dụ "≤ 1 giây" mâu thuẫn với "dưới" | template |
| Bắt buộc 3 tag cho NFR; không kiểm tra Then có ngưỡng / Given-When không viết sẵn kết quả | validator |
| Thang 0–2 không phân biệt được v1 và bản mới ở tiêu chí Kiểm thử | rubric |
| Lệch BR-013 (ASSUMPTION #6, Given của scenario happy); trỏ sai OPEN #7; "1,000 giây"; thiếu trích BR-013; mất OPEN FR-006; giữ 3 scenario chấm điểm | writer |
| BR-004 và BR-013 chưa hòa giải (tồn từ round1) | backlog |
