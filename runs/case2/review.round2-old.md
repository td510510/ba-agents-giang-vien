# Review — case2

Vòng review: 2/2 (vòng cuối). Phạm vi: FR-005 và FR-006. Các FR khác cố ý chưa viết nên không tính lỗi. Bản review vòng 1 được lưu ở `review.round1.md`.
Kiểm tra tất định: `python D:/Study/Teach/agents/scripts/validate_fr.py D:/Study/Teach/agents/runs/case2` cho kết quả "OK — tất cả ticket đạt kiểm tra tất định." Không có lỗi tất định. Tuy vậy, cả hai ticket đều phải lách validator thì mới ra kết quả OK (xem V1–V3).
Lưu ý: answers.md chỉ là giả định để test. Câu trả lời "OK" được hiểu là chấp nhận phần Gợi ý trong questions.md.

Nhãn nguồn lỗi: **[WRITER]** do fr-writer sửa; **[BACKLOG]** do decomposer sửa backlog.yaml (phải duyệt lại ở CHECKPOINT 2); **[VALIDATOR]** sửa ở scripts/validate_fr.py.

## Tổng quan
| FR | Điểm /16 | Kết luận |
|----|----------|----------|
| FR-005 | 13/16 (81%) | REVISE, đã hết vòng, chuyển phần còn lại thành Open Question |
| FR-006 | 13/16 (81%) | REVISE, đã hết vòng, chuyển phần còn lại thành Open Question |

Chi tiết điểm, theo thứ tự Rõ ràng / Đầy đủ / Nhất quán / Kiểm thử / Truy vết / Trung thực / Đúng tầng / INVEST:
- FR-005: 2 / 2 / 1 / 2 / 2 / 1 / 2 / 1 (vòng 1: 9/16)
- FR-006: 1 / 1 / 2 / 2 / 2 / 2 / 2 / 1 (vòng 1: 10/16)

Theo định nghĩa của rubric, không ticket nào có lỗi nghiêm trọng. BR nào cũng có scenario, không có ngưỡng sai so với A-003 (5.000.000đ, đúng 5.000.000đ không cần Quản lý), và không có giải pháp kỹ thuật. Cả hai vẫn REVISE vì điểm dưới 14/16.

## So với vòng 1
| Mục vòng 1 | FR-005 | FR-006 |
|---|---|---|
| C1 câu chặn dùng chữ "duyệt" | Đã sửa: dùng câu trung tính | Đã sửa, câu chữ trùng nguyên văn FR-005 |
| C2 gắn tag BR sai | Đã sửa (happy path thêm BR-003, lock gắn #2, chờ QL gắn BR-020 + #3) | Đã sửa (các scenario về thứ tự ưu tiên gắn [ASSUMPTION #3]) |
| C3 trường hiển thị chưa gắn nhãn | Đã sửa (#6) | Đã sửa (#6) |
| C4 NFR trái với A-017 | Đã sửa (1 ngày làm việc, A-017) | Đã sửa |
| C5 trả về từ Kế toán (Q-023) | Đã sửa: thành OQ #9, Then được giới hạn "chưa từng bị trả về" | Đã sửa (#9) |
| FR-005: thứ tự ưu tiên | Đã sửa: (1)–(5), bảng mục 6 xếp đúng thứ tự | n/a |
| FR-005: Then chứa hành động, câu thông báo của nhánh chính | Đã sửa | n/a |
| FR-006: tiền điều kiện/trigger mâu thuẫn | n/a | Đã sửa |
| FR-006: BR-023, BR-024 khác backlog | n/a | Đã sửa, nay trùng nguyên văn |
| C6, C7, sources, depends_on, affects ([BACKLOG]) | **Chưa sửa**: backlog.yaml vẫn giữ nguyên nội dung | **Chưa sửa** |

Lỗi mới phát sinh ở vòng 2: FR-005 sửa chữ trong BR-020 (B1). FR-006 có scenario dựa trên điều chưa xác định (F6-1) và thiếu bước kiểm tra lại ở bước 8 (F6-2).

---

## (a) BR có khớp nguyên văn backlog không, và cách xử lý BR-020/BR-029

Đã so từng BR trong mục 5 của hai ticket với `business_rules` trong backlog.yaml:
- FR-005: BR-003, 006, 017, 018, 021, 023 và 033 trùng nguyên văn (chỉ thêm dấu chấm cuối câu). **BR-020 bị sửa.**
- FR-006: cả 8 BR trùng nguyên văn. Phần thêm vào là các chú thích `[OPEN #n]`, đặt ngoài câu BR, sau phần src. Cách này chấp nhận được.

### B1 — [WRITER, FR-005] Sửa nội dung BR-020 để lách validator, kéo theo việc làm mất nhãn [ASSUMPTION]
- Backlog: `... Trạng thái cuối: Đã hoàn tiền, Bị từ chối, Khách đã hủy (xem ngoại lệ ở BR-029)`
- FR-005 dòng 47: `... (có ngoại lệ về "Đã hoàn tiền" khi chuyển khoản bị trả lại, thuộc quy tắc hoàn tiền lỗi của FR-011, ngoài phạm vi ticket này). (src: A-006, A-015)`
- Có ba lỗi chồng lên nhau:
  1. **Vi phạm quy tắc ID ổn định**: nội dung của một BR đã cấp bị viết lại trong ticket. Vòng 1 đã nêu đúng lỗi này với FR-006 (BR-023, BR-024), nay FR-005 lặp lại.
  2. **Suy diễn không gắn nhãn**: ngoại lệ "Đã hoàn tiền → Hoàn tiền lỗi khi chuyển khoản bị trả lại" là phần `[ASSUMPTION]` của BR-029 trong backlog. A-015 (gợi ý Q-015) không nói điều này, còn A-006 thì nói ngược lại ("Đã hoàn tiền" là trạng thái cuối). FR-005 trình bày ngoại lệ đó như một sự thật và gán nguồn A-006, A-015. Đây là truy vết sai.
  3. **Che lỗi**: câu được viết lại để bỏ chuỗi "BR-029", nhằm tránh lỗi "BR-029 chưa được tham chiếu trong scenario" của validator (V1). Validator không so nội dung BR với backlog (V3), nên chỗ sửa này không bị phát hiện.
- Cách sửa: chép lại nguyên văn BR-020 từ backlog. Xử lý tham chiếu BR-029 giống FR-006 (mục 11 có OQ, AC có ghi chú). Tốt hơn nữa là đợi V1 hoặc B2 được sửa.

### B2 — [BACKLOG] Câu của BR-020 trỏ sang một BR chứa [ASSUMPTION] mà không FR nào dùng BR-020 có kèm theo
- BR-020 nằm trong rules của FR-001, 003, 004, 005, 006, 007, 009, 010, 011 và 013, nhưng chỉ FR-011 có BR-029. Vì vậy mọi FR có BR-020 đều sẽ gặp tình huống như FR-005/FR-006, và mỗi writer sẽ lách theo một cách riêng.
- Cách sửa (chọn một): (i) bỏ "(xem ngoại lệ ở BR-029)" khỏi BR-020, để ngoại lệ chỉ nằm ở BR-029 (BR-029 đã ghi rõ nó tác động đến "Đã hoàn tiền"); hoặc (ii) đánh dấu `deprecated` cho BR-020 và cấp BR mới không chứa tham chiếu chéo. Không được sửa chữ của BR-020 mà giữ nguyên ID, vì như vậy là vi phạm quy tắc ID ổn định.

### Cách xử lý ở FR-006 (ghi chú Gherkin cho BR-029)
- Dòng 227: `# Ghi chú (không phải scenario): BR-029 ... không được kiểm thử ở ticket này, xem [OPEN] #16`. Cách này trung thực: giữ nguyên văn BR và ghi rõ là không kiểm thử. **Đây không phải lỗi của writer.**
- Dù vậy, cách này làm validator báo BR-029 là "đã được tham chiếu trong AC", và nếu exporter dựng traceability.csv bằng cách quét mã BR trong mục 8 thì BR-029 sẽ bị đếm là đã kiểm thử ở FR-006. Đó là lỗi của validator (V2), và cũng là rủi ro cho A8.

### Hai ticket lệch nhau
- Cùng một BR-020, FR-005 dùng câu đã sửa, còn FR-006 dùng nguyên văn kèm OQ #16. FR-005 không có Open Question nào tương ứng với #16 của FR-006. Hiện chỉ FR-006 nêu điểm còn hở: E2 đang chặn "Đã hoàn tiền" theo [ASSUMPTION #5] trong khi BR-029 cho phép "Đã hoàn tiền" đổi trạng thái. Điểm này ảnh hưởng đến E2 của **cả hai** ticket.

### Lỗi của validator
- **V1 — [VALIDATOR]** `br_ids = re.findall(r"BR-\d{3,}", br)` lấy mọi mã BR xuất hiện trong mục 5, kể cả mã được nhắc tới bên trong nội dung của BR khác. Cách sửa: chỉ lấy mã ở đầu bullet (`^\s*-\s*\*\*(BR-\d{3,})`).
- **V2 — [VALIDATOR]** Kiểm tra "BR có trong AC" chỉ là `if b not in ac`. Một dòng comment, kể cả dòng ghi "không kiểm thử", cũng làm kiểm tra này đạt. Cách sửa: chỉ tính mã BR nằm trên dòng `Scenario:`, sau dấu `#`.
- **V3 — [VALIDATOR]** Validator không so nội dung BR trong ticket với `business_rules.text` của backlog, và không so `sources`/`depends_on` ở front matter với backlog. Nhờ vậy B1 lọt qua. Cách sửa: thêm bước so khớp nguyên văn (sau khi bỏ dấu câu cuối và các chú thích `[OPEN …]`, `(src: …)`), báo lỗi nếu khác.

---

## (b) Thông báo và thứ tự ưu tiên giữa hai ticket
- **Thông báo:** đã so từng chữ của E1–E5, các ô "Thông báo lỗi" ở dòng (1)–(5) của bảng mục 6, và câu "Bạn đang xử lý yêu cầu <mã yêu cầu>.". Hai ticket trùng nguyên văn. Các câu này đã trung tính theo thao tác, nên không còn lỗi C1. Câu cảnh báo tên chủ tài khoản chỉ có ở FR-005, đúng theo rules của backlog.
- **Thứ tự ưu tiên:** cả hai dùng cùng thứ tự (1) vai trò → (2) đã có quyết định hoặc đã hủy → (3) chờ Quản lý → (4) CSKH khác xử lý → (5) chưa nhận. Thứ tự này được ghi giống nhau ở mục 3 bước 4/6, mục 4 và mục 6, và gắn [ASSUMPTION #3]. Không thấy lệch.
- Các điểm còn lại:
  - **F6-1 — [WRITER, FR-006] Scenario dựa trên một điều chưa xác định.** Dòng 221–225 ("chờ Quản lý được kiểm tra trước CSKH khác xử lý") có Given "CSKH Lan là người xử lý yêu cầu này trước khi chuyển lên Quản lý". Nhưng OQ #9 của chính ticket (và OQ #9 của FR-005) ghi "chưa rõ sau khi duyệt xong CSKH có còn là người xử lý không". Nếu duyệt xong thì người xử lý bị xóa, khi đó điều kiện (4) không bao giờ đúng ở "Chờ quản lý duyệt" và scenario này không dựng được. Cách sửa: gắn Given vào [ASSUMPTION] mới ("người xử lý được giữ sau khi duyệt"), đưa vào #9, hoặc bỏ scenario này.
  - [WRITER, gợi ý] Chỉ FR-006 có scenario cho việc nhận xử lý thành công và cho các cặp ưu tiên (1)>(2), (3)>(4). FR-005 không có. Vì đây là thao tác dùng chung, chấp nhận được, nhưng như vậy phần kiểm thử thao tác "Nhận xử lý" nằm rải ở hai ticket. Đây thêm một lý do để tách FR theo C6.
  - [WRITER, gợi ý] FR-005 bước 4 không gắn [ASSUMPTION #4] sau câu "Bạn đang xử lý…", còn FR-006 có gắn. Mục 11 #4 của FR-005 đã bao câu này nên chỉ là lệch về hình thức.

---

## (c) Chi tiết bịa
- Không phát hiện chi tiết bịa mà không gắn nhãn, trừ B1 (ngoại lệ "Đã hoàn tiền" của BR-029 bị bỏ nhãn [ASSUMPTION] và gán nguồn sai sang A-006, A-015).
- Đã kiểm tra các chỗ sau và thấy có nhãn: danh sách trường hiển thị (#6), thao tác "Nhận xử lý" (#2), các câu thông báo (#4), việc gom "Chờ hoàn tiền"/"Hoàn tiền lỗi" vào E2 (#5), tên lý do "Sản phẩm đã qua sử dụng" (#7 của FR-006), câu cảnh báo tên chủ tài khoản (#4 của FR-005). Ngưỡng 5.000.000đ và hai ca biên 5.000.000đ/5.000.001đ khớp A-003. Thời hạn 1 ngày làm việc khớp A-017.
- Tên người (Lan, Minh, Hoa) và mã YC-xxxx là dữ liệu test. "Hoa" không có trong S-002 nhưng chỉ dùng làm tên vai trò CSKH thứ hai trong ví dụ, nên chấp nhận được.

---

## FR-005 — REVISE (13/16), hết vòng
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- [NHẤT QUÁN][TRUNG THỰC][WRITER] B1: BR-020 bị viết lại, mất nhãn [ASSUMPTION] của ngoại lệ BR-029, gán nguồn A-006/A-015 sai.
- [ĐẦY ĐỦ][WRITER] Thiếu Open Question tương ứng với OQ #16 của FR-006: ảnh hưởng của ngoại lệ BR-029 đối với E2 (đang chặn "Đã hoàn tiền").
- [INVEST][BACKLOG] C6 vẫn còn: ticket gộp cả màn chi tiết, nhận xử lý và duyệt. Thao tác "Nhận xử lý" vẫn chưa có BR hay FR riêng.
### Gợi ý
- [WRITER] Scenario "Duyệt lần thứ hai" (dòng 155) cho ra thông báo E2 nhưng tag thiếu BR-020.
- [WRITER] Gắn [ASSUMPTION #4] sau câu "Bạn đang xử lý…" ở bước 4 cho giống FR-006.

## FR-006 — REVISE (13/16), hết vòng
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- [RÕ RÀNG][WRITER] F6-1: scenario ở dòng 221 dựa trên một điều mà OQ #9 nói là chưa rõ.
- [ĐẦY ĐỦ][WRITER] **F6-2: bước 8 không kiểm tra lại các điều kiện chặn.** Từ lúc biểu mẫu mở ra ở bước 6 đến lúc chọn "Xác nhận từ chối" ở bước 8, trạng thái có thể đã đổi. Cụ thể: nếu việc "Nhận xử lý" không được tính là "được CSKH xử lý" theo BR-025 (OQ #10), khách vẫn hủy được trong khoảng này. Khi đó bước 8 sẽ ghi "Bị từ chối" đè lên "Khách đã hủy". FR-005 không gặp lỗi này vì bước 6 vừa kiểm tra vừa đổi trạng thái trong cùng một bước. Cách sửa: tại bước 8, kiểm tra lại (1)–(5) trước khi đổi trạng thái, và thêm một scenario "khách hủy trong lúc CSKH đang ở biểu mẫu từ chối", gắn [OPEN #10].
- [INVEST][BACKLOG] C6 như FR-005. Ticket đã khai depends_on FR-005 ở mục 10, nhưng backlog vẫn chỉ có FR-001.
### Gợi ý
- Giữ nguyên cách xử lý BR-020/BR-029 (nguyên văn kèm OQ #16). Đây là cách FR-005 nên theo, cho đến khi V1/V2 hoặc B2 được sửa.

---

## Lỗi do backlog (vẫn còn từ vòng 1, chưa sửa)
- C6: thao tác "Nhận xử lý" chưa có BR hay FR riêng, L-01 chưa được trả lời.
- C7: BR-018 cùng lúc được gán cho FR-005, FR-006 và FR-019. Mục affects của Q-012 thiếu FR-006.
- Mục affects của Q-023 thiếu FR-006.
- `depends_on` của FR-006 thiếu FR-005.
- `sources` của FR-005 thiếu A-006, A-015, A-017, A-018, A-023. `sources` của FR-006 thiếu S-003, A-006, A-012, A-015, A-017, A-018, A-023. Front matter của ticket hiện đã khác backlog. Ticket đúng về nội dung, nhưng backlog là bản đã duyệt nên cần cập nhật và duyệt lại.
- B2 (mới): BR-020 chứa tham chiếu chéo tới BR-029, một BR có [ASSUMPTION].
- FR-006 dùng ngưỡng 5.000.000đ (BR-003) trong các scenario biên, nhưng BR-003 không nằm trong rules của FR-006. Ticket đã nêu ở #13. Cần thêm BR-003 vào rules của FR-006 hoặc bỏ các scenario biên đó.

## Chuyển thành Open Question (đã hết 2 vòng, người xử lý quyết định)
| # | Nội dung | Ticket | Nguồn lỗi | Người xử lý |
|---|----------|--------|-----------|-------------|
| OQ-R1 | Chép lại BR-020 nguyên văn ở FR-005, gắn lại nhãn [ASSUMPTION] cho ngoại lệ BR-029, thêm OQ tương ứng #16 của FR-006 | FR-005 | WRITER | BA |
| OQ-R2 | Quyết định cách xử lý tham chiếu BR-020 → BR-029 (bỏ tham chiếu, hoặc deprecated rồi cấp BR mới) | Mọi FR có BR-020 | BACKLOG | Decomposer + duyệt CHECKPOINT 2 |
| OQ-R3 | Sau khi duyệt, CSKH có còn là người xử lý không (quyết định scenario ở dòng 221 của FR-006 có giữ hay không) | FR-005, FR-006 | WRITER + PO | PO (Hùng) |
| OQ-R4 | Có kiểm tra lại các điều kiện chặn tại bước "Xác nhận từ chối" không; "Nhận xử lý" có tính là "được CSKH xử lý" theo BR-025 không | FR-006, FR-004 | WRITER + PO | PO (Hùng) |
| OQ-R5 | Tách "Nhận xử lý" thành FR riêng hoặc bỏ đi; trả lời L-01 | FR-005, FR-006 | BACKLOG | Decomposer, PO (Hùng) |
| OQ-R6 | Cập nhật sources, depends_on, affects (Q-012, Q-023), người sở hữu BR-018, BR-003 cho FR-006 | backlog.yaml | BACKLOG | Decomposer |
| OQ-R7 | Sửa validator theo V1 (chỉ lấy mã BR ở đầu bullet), V2 (chỉ tính tag BR trên dòng Scenario), V3 (so nguyên văn BR, sources, depends_on với backlog) | scripts/validate_fr.py | VALIDATOR | Người bảo trì pipeline |
