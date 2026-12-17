# Review — refund-case1

Vòng review: 1/2. Phạm vi: FR-002, FR-012, FR-013 (các FR khác trong backlog chưa viết, không tính).
Lưu ý: answers.md là giả định để test, việc dùng A-xxx không bị tính là lỗi. Chỉ chấm việc ticket bám đúng A-xxx hay không.

Kiểm tra tất định (`python D:/Study/Teach/agents/scripts/validate_fr.py D:/Study/Teach/agents/runs/refund-case1`):
```
OK — tất cả ticket đạt kiểm tra tất định.
```

Ký hiệu nguồn gốc lỗi: **[WRITER]** = fr-writer sửa trong ticket; **[BACKLOG]** = do decomposer/backlog.yaml, cần sửa backlog trước (writer chỉ sửa được triệu chứng).

## Tổng quan
| FR | Điểm /16 | Rõ ràng | Đầy đủ | Nhất quán | Kiểm thử | Truy vết | Trung thực | Đúng tầng | INVEST | Kết luận |
|----|----------|---------|--------|-----------|----------|----------|------------|-----------|--------|----------|
| FR-002 | 12/16 (75%) | 1 | 2 | 1 | 1 | 2 | 2 | 2 | 1 | REVISE |
| FR-012 | 11/16 (69%) | 1 | 2 | 1 | 1 | 2 | 1 | 2 | 1 | REVISE |
| FR-013 | 12/16 (75%) | 1 | 2 | 1 | 1 | 2 | 2 | 2 | 1 | REVISE |

Kết quả: 0 PASS / 3 REVISE. Không ticket nào có lỗi nghiêm trọng (không thấy chi tiết bịa, không có ngưỡng số lệch answers, không có tên bảng/API). Cả ba đều dưới ngưỡng 14/16.

---

## Lỗi bắt nguồn từ backlog (decomposer), ảnh hưởng nhiều ticket
- **[BACKLOG-1][INVEST]** FR-003, FR-004 gộp vào FR-002; FR-014 gộp vào FR-012; FR-015 gộp vào FR-013. Kết quả: FR-002 gánh 19 BR (gửi yêu cầu, kiểm tra điều kiện, ảnh, tài khoản ngân hàng); FR-012/FR-013 mỗi ticket có hai actor và hai cấp duyệt. Tiêu chí 8 của cả ba ticket chỉ đạt 1 vì lỗi này. Đề xuất: tách lại theo actor/cấp duyệt (ví dụ quản lý duyệt đơn lớn là một FR riêng gồm cả chấp thuận và từ chối), hoặc giữ cách gộp nhưng ghi rõ lý do trong backlog.
- **[BACKLOG-2][AC]** BR-025 và BR-026 (thời hạn 1 ngày làm việc) được gán cho FR-012 và FR-013, nhưng hành vi quan sát được khi quá hạn (nhắc, không tự duyệt) thuộc FR-016. Vì vậy trong FR-012/FR-013 không có gì để kiểm chứng, và writer đành viết scenario giả (xem từng FR). Đề xuất: chỉ gán BR-025/BR-026/BR-027 cho FR-016, còn FR-012/FR-013 chỉ tham chiếu.
- **[BACKLOG-3][NHẤT QUÁN với answers]** BR-027 ghi "nhắc **Quản lý CSKH**", trong khi A-011 viết "nhắc **Trưởng CSKH**". Giả định "Trưởng CSKH = Quản lý CSKH" chỉ nằm trong comment YAML, nội dung BR không có nhãn [ASSUMPTION]. Glossary chỉ định nghĩa "Quản lý CSKH" (cấm dùng "trưởng nhóm"), còn Trưởng CSKH là chức danh của người hỏi (Lan Nguyen). Hai vai trò này có thể khác nhau. Đề xuất: gắn [ASSUMPTION] vào BR-027 và tạo Open Question.
- **[BACKLOG-4][AC]** Vế sau của BR-018 ("yêu cầu gửi đúng hạn vẫn được xử lý dù duyệt sau hạn") chỉ được gán cho FR-002, nơi không kiểm thử được vế này. FR-012/FR-013 không có BR-018, nên vế này không có scenario ở ticket nào. Đề xuất: gán thêm BR-018 cho FR-012 và FR-013.
- **[BACKLOG-5][INVEST/trùng lặp]** BR-001, 002, 016, 017, 019, 053 được gán cho cả FR-002 lẫn FR-005, còn BR-049 (khách thấy lý do cụ thể khi không gửi được) chỉ thuộc FR-005. Do đó FR-002 tự định nghĩa thông báo không đủ điều kiện (E2/E3/E4), dễ lệch với FR-005 khi FR-005 được viết. Đề xuất: ghi rõ ranh giới trong backlog. FR-002 chặn tại bước 9, còn FR-005 sở hữu việc hiển thị lý do khi mở trang/bước 2.
- **[BACKLOG-6][Truy vết]** BR-040 và BR-046 không có trong `rules` của FR-012/FR-013 (BR-046 cũng không có trong FR-002), nhưng các ticket này đều cần đến. Writer đã tự thêm vào (đúng hướng), nên backlog cần cập nhật cho khớp. BR-024 (không trả hàng) được gán cho FR-012 nhưng không nằm trong FR-002, nơi khách gửi yêu cầu, nên cần xem lại vị trí.

---

## FR-002 — REVISE (12/16)
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- **[AC][WRITER]** Mục 8, Scenario Outline "Đơn không đủ trạng thái hoặc chưa thanh toán" (BR-016) thiếu dữ liệu: không ghi ngày giao/thời điểm gửi, cũng không ghi "chưa có yêu cầu". Với dòng "Đã giao | chưa thanh toán", tester không biết đơn còn trong hạn 7 ngày hay không, nên không biết lỗi nào sẽ hiện ra (E2 hay E3). Cần bổ sung ngày giao và thời điểm gửi nằm trong hạn.
- **[AC][WRITER]** Mục 6 có quy tắc nhưng không có scenario: chưa chọn sản phẩm, số lượng 0 hoặc vượt số đã mua, số tài khoản có ký tự chữ, bỏ trống tên ngân hàng/chủ tài khoản. E5 (giữ nguyên dữ liệu đã nhập) và E6 (không ghi nhận được) cũng không có scenario. Mỗi dòng validate cần ít nhất một scenario, có thể gom bằng Scenario Outline.
- **[AC][WRITER]** BR-051 có hai vế ("gửi hai lần liên tiếp" và "đồng thời"). Scenario chỉ kiểm thử hai thiết bị cách nhau 1 giây, còn thiếu trường hợp bấm "Gửi" hai lần liên tiếp trên cùng một thiết bị.
- **[RÕ RÀNG][WRITER]** Ticket chưa quy định thứ tự ưu tiên khi nhiều điều kiện cùng sai (ví dụ đơn vừa quá hạn vừa đã có yêu cầu thì hiện E2 hay E4). Cần nêu thứ tự hoặc đưa vào mục 11.
- **[RÕ RÀNG][WRITER]** Precondition BR-016 với đơn thanh toán khi nhận hàng ("đã thanh toán" tính từ lúc nào) đang là Open #11, nhưng scenario DH-101/DH-102 lại khẳng định là "đã thanh toán". Cần ghi trong scenario rằng đây là giả định, gắn với #11.
- **[NHẤT QUÁN][WRITER]** Mục 12 liệt kê BR-046 nhưng mục 5 không có BR-046 và không có scenario nào cho nó (mục 7 có nhắc). Writer phải chọn một trong hai: đưa BR-046 vào mục 5 kèm scenario (lịch sử ghi người tạo, thời điểm), hoặc bỏ BR-046 khỏi mục 12 và chỉ tham chiếu FR-023.
- **[NHẤT QUÁN][WRITER]** Front-matter `sources` thiếu S-003, S-010, A-010, A-020, trong khi mục 1/9/10/12 có dùng các nguồn này. Tiêu đề ticket cũng khác tiêu đề trong backlog (bỏ mất "kèm ảnh bằng chứng và tài khoản nhận tiền khi bắt buộc"). Cần đồng bộ.
- **[INVEST][BACKLOG-1, BACKLOG-5]** Ticket gộp ba chức năng và trùng phạm vi với FR-005 (E2/E3/E4 tại bước 2). Xem phần backlog ở trên.
### Gợi ý
- BR-022 và BR-035 trong mục 5 đã bị sửa so với văn bản ở backlog (BR-022 thêm câu "Yêu cầu vừa gửi ở trạng thái Mới", BR-035 cắt mất vế lý do từ chối). Nên giữ nguyên văn BR và đưa phần diễn giải ra ngoài.
- Scenario "Gửi vào phút cuối" dùng mốc 23:59 trong khi Open #14 còn chưa chốt 23:59:00 hay 23:59:59. Nên dùng mốc 23:59:00 và ghi rõ.

## FR-012 — REVISE (11/16)
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- **[AC - Gherkin giả][WRITER, gốc BACKLOG-2]** Scenario "CSKH quyết định trong hạn 1 ngày làm việc" (BR-025) và "Quản lý CSKH duyệt trong hạn 1 ngày làm việc" (BR-026) đều chỉ chấp thuận trước hạn rồi kiểm tra "Đã duyệt". Hai scenario này vẫn PASS khi thời hạn không được cài đặt, tức là không kiểm chứng được BR. Writer cần bỏ tag BR-025/BR-026 khỏi các scenario này và để BR chỉ ở mục 9 làm tham chiếu sang FR-016, hoặc viết scenario có kết quả quan sát được nếu FR-016 không sở hữu BR.
- **[AC][WRITER]** BR-009 được gắn tag ở scenario happy nhưng không có bước Then nào kiểm tra "chỉ có Chấp thuận/Từ chối, không có Yêu cầu bổ sung thông tin". FR-013 đã có bước này, FR-012 cần thêm tương tự.
- **[TRUNG THỰC/NHẤT QUÁN][gốc BACKLOG-3, WRITER lan truyền]** Mục 5, BR-027 ghi "Quá hạn quyết định thì nhắc Quản lý CSKH... (src: A-011)", trong khi A-011 viết "Trưởng CSKH". Backlog không gán BR-027 cho FR-012, nhưng writer tự thêm vào và không gắn nhãn [ASSUMPTION]. Writer có thể bỏ BR-027 khỏi FR-012 (vì thuộc FR-016) và giữ scenario "không tự động duyệt" với chú thích tham chiếu, hoặc gắn [ASSUMPTION] kèm Open Question.
- **[RÕ RÀNG][WRITER]** Mục 6, dòng "Quyết định" có thông báo "Vui lòng chọn Chấp thuận hoặc Từ chối.", nhưng trigger lại là bấm thẳng nút "Chấp thuận" nên không có trạng thái "chưa chọn". Thông báo này không bao giờ xuất hiện. Writer cần bỏ dòng này hoặc mô tả lại giao diện chọn quyết định cho nhất quán với mục 3.
- **[NHẤT QUÁN giữa ticket][WRITER]** Cùng một tình huống nhưng FR-012 và FR-013 dùng thông báo khác nhau:
  - CSKH khác thao tác: FR-012 E1 hiện "Yêu cầu này đang do CSKH khác xử lý, bạn không thể thao tác.", FR-013 E4 hiện "Bạn không có quyền từ chối yêu cầu này."
  - CSKH thao tác trên yêu cầu "Chờ quản lý duyệt": FR-012 E3 hiện "Yêu cầu đơn lớn đang chờ Quản lý CSKH duyệt.", FR-013 E4 hiện "Bạn không có quyền từ chối yêu cầu này."
  - Đã có quyết định: FR-012 hiện "Yêu cầu đã có quyết định...", FR-013 hiện "Yêu cầu này đã có quyết định..."
  - Yêu cầu còn "Mới": FR-012 có E2, FR-013 không xử lý.
  Cần thống nhất (ưu tiên sửa FR-013 theo FR-012, hoặc ngược lại, rồi ghi rõ).
- **[INVEST][BACKLOG-1]** Hai actor và hai cấp duyệt trong một ticket (đã gộp FR-014).
### Gợi ý
- Postcondition A1 (CSKH đồng ý đơn lớn chuyển sang "Chờ quản lý duyệt") nên ghi rõ đây chưa phải "kết quả duyệt" theo BR-030, để FR-021 không gửi thông báo kết quả quá sớm. Nếu muốn khẳng định điều này thì đưa vào mục 11.
- Mục 7 nhắc thời hạn lưu 5 năm (A-021). Phần này thuộc FR-025, nên chỉ tham chiếu FR-025, không lặp lại.
- Open #6 và #7 là câu hỏi đúng và nên được đẩy lên open-questions chung.

## FR-013 — REVISE (12/16)
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- **[AC - Gherkin giả][WRITER, gốc BACKLOG-2]** Hai scenario "CSKH từ chối sau khi đã quá hạn quyết định" (tag BR-025) và "Quản lý CSKH từ chối sau khi đã quá hạn duyệt" (tag BR-026) thực chất kiểm thử giả định #6 ("quá hạn không khóa thao tác"), không kiểm thử BR-025/BR-026. Tag BR đang gây hiểu nhầm về độ phủ. Cần đổi tag sang giả định #6 và để BR-025/BR-026 tham chiếu FR-016. Nhãn @boundary cũng sai, vì đây không phải giá trị biên (Open #7 đã thừa nhận chưa viết được scenario tại mốc hết hạn).
- **[AC/RÕ RÀNG][WRITER]** Scenario "Số tiền đúng ngưỡng không có bước quản lý duyệt" (BR-005, BR-007) không phân biệt được ngưỡng. Quản lý Hà bị chặn vì YC-1004 đang do CSKH Minh nhận (BR-040 / precondition), nên với bất kỳ số tiền nào kết quả cũng như nhau. Scenario này còn chốt luôn hành vi mà Open #8 đang để ngỏ (Quản lý có được thao tác ở cấp CSKH không). Cần bỏ scenario, hoặc viết lại để kết quả phụ thuộc vào ngưỡng: CSKH từ chối 3.000.000đ thì kết thúc ngay, so với từ chối 3.000.001đ (scenario YC-1003 đã có dạng này). Đồng thời gắn [ASSUMPTION] cho phần liên quan Open #8.
- **[KIỂM THỬ/ĐÚNG TẦNG][WRITER]** Scenario happy có bước "Then lý do đã nhập được chuyển cho chức năng thông báo khách". Đây là mô tả nội bộ, không quan sát được. Cần thay bằng kết quả quan sát được, ví dụ "lý do hiển thị cùng trạng thái Từ chối cho khách", nếu A-009/A-012 cho phép, hoặc chỉ tham chiếu FR-021 mà không đưa vào Then.
- **[AC][WRITER]** E4 có hai nhánh nhưng mới có scenario cho nhánh "CSKH khác". Nhánh "CSKH thao tác trên yêu cầu Chờ quản lý duyệt" (BR-005, BR-008: quyết định của quản lý là cuối) chưa có scenario. Trường hợp từ chối yêu cầu còn "Mới" (chưa ai nhận) cũng chưa được nêu trong luồng lẫn AC.
- **[NHẤT QUÁN][WRITER]** Front-matter `sources` thiếu A-008, A-012 và A-021, trong khi mục 10/12/2/7 có dùng. Thông báo lỗi lệch với FR-012 (xem FR-012).
- **[INVEST][BACKLOG-1]** Hai actor và hai cấp duyệt trong một ticket (đã gộp FR-015).
### Gợi ý
- BR-007 không có trong `rules` của backlog cho FR-013 mà do writer thêm vào. Việc thêm là hợp lý (cần cho vế "CSKH từ chối đơn lớn thì kết thúc"), nhưng cần báo decomposer cập nhật backlog (BACKLOG-6).
- Ngày trong scenario đã kiểm tra đúng: 07/12/2026 là thứ Hai, 10/12/2026 là thứ Năm.

---

## Hướng dẫn cho vòng 2
- fr-writer sửa các mục [WRITER] ở trên.
- Các mục [BACKLOG-1..6] cần người duyệt backlog (CHECKPOINT 2) hoặc decomposer xử lý. Nếu backlog không đổi, writer giữ nguyên phạm vi và các mục này sẽ không bị chấm lại là lỗi của writer ở vòng 2. Nếu sau vòng 2 vẫn còn, các mục này chuyển thành Open Question cho người xử lý.
