# Review — case2

Vòng review: 3 (viết lại theo backlog v2, sau khi đã hết 2 vòng). Phạm vi: FR-005 và FR-006. Các FR khác chưa viết nên không tính lỗi. Bản trước lưu ở `review.round1.md` và `review.round2-old.md`.
Kiểm tra tất định: `python D:/Study/Teach/agents/scripts/validate_fr.py D:/Study/Teach/agents/runs/case2` cho kết quả "OK — tất cả ticket đạt kiểm tra tất định." Chạy thêm `--all` thì chỉ báo 17 lỗi "Backlog có FR-0xx nhưng chưa có file", đều thuộc các FR chưa viết nên không tính. Không có phụ thuộc vòng trong backlog.
Lưu ý: answers.md chỉ là giả định để test. Câu trả lời "OK" được hiểu là chấp nhận phần Gợi ý trong questions.md.

Nhãn nguồn lỗi: **[WRITER]** do fr-writer sửa; **[BACKLOG]** do decomposer sửa backlog.yaml (phải duyệt lại ở CHECKPOINT 2); **[VALIDATOR]** sửa ở scripts/validate_fr.py.

## Tổng quan
| FR | Điểm /16 | Kết luận |
|----|----------|----------|
| FR-005 | 13/16 (81%) | REVISE. Đã quá 2 vòng nên phần còn lại chuyển thành Open Question |
| FR-006 | 12/16 (75%) | REVISE. Đã quá 2 vòng nên phần còn lại chuyển thành Open Question |

Điểm từng tiêu chí, theo thứ tự Rõ ràng / Đầy đủ / Nhất quán / Kiểm thử / Truy vết / Trung thực / Đúng tầng / INVEST:
- FR-005: 2 / 2 / 1 / 2 / 1 / 2 / 2 / 1
- FR-006: 2 / 1 / 1 / 2 / 1 / 2 / 2 / 1

Theo định nghĩa của rubric, không ticket nào có lỗi nghiêm trọng:
- Mọi BR đều có scenario.
- Ngưỡng khớp A-003 (trên 5.000.000đ mới cần Quản lý; đúng 5.000.000đ thì không cần; có ca biên 5.000.000đ và 5.000.001đ).
- Không có giải pháp kỹ thuật lẫn vào yêu cầu.
- Không phát hiện chi tiết bịa mà không gắn nhãn.

Cả hai vẫn REVISE vì điểm dưới 14/16. Ghi chú về điểm: điểm FR-006 thấp hơn vòng 2 (13) không có nghĩa là ticket kém hơn. Lần này chấm độc lập, và trong đó có hai lỗi mới do chính phần viết lại sinh ra (F6-3, F6-4).

---

## So với review vòng 2 (review.round2-old.md)
| Mục vòng 2 | Nguồn | Tình trạng hiện tại |
|---|---|---|
| B1: FR-005 viết lại chữ của BR-020 | WRITER | **Đã hết.** BR-020 trùng nguyên văn backlog v2 ở cả hai ticket |
| B2: BR-020 trỏ sang BR-029 (có [ASSUMPTION]) | BACKLOG | **Đã hết.** Backlog v2 bỏ tham chiếu. Mâu thuẫn A-006/A-015 được đưa vào open_items Q-006/Q-015 và [OPEN] #8 ở cả hai ticket |
| FR-005 thiếu OQ tương ứng #16 cũ của FR-006 | WRITER | **Đã hết.** Hai ticket có cùng [OPEN] #8 |
| F6-1: scenario "chờ QL trước CSKH khác" dựa trên điều chưa rõ | WRITER | **Đã hết.** Scenario đã bỏ; scenario chờ QL nay dùng Given "chưa nhận xử lý" |
| F6-2: bước 8 không kiểm tra lại | WRITER | **Đã hết.** Bước 8 kiểm tra lại (1)–(4) theo [ASSUMPTION #15]; có thêm scenario khách hủy, gắn [OPEN #10, #18] |
| FR-005: "Duyệt lần thứ hai" thiếu BR-020 | WRITER | **Đã hết** |
| FR-005 bước 4 thiếu [ASSUMPTION #4] | WRITER | **Đã hết** |
| C6: "Nhận xử lý" chưa có BR | BACKLOG | **Hết một phần.** Đã có BR-043 ([ASSUMPTION], src rỗng, L-01). Việc tách FR riêng vẫn để ngỏ, xem INVEST bên dưới |
| C7, affects Q-012/Q-023, depends_on FR-006, sources | BACKLOG | **Đã hết.** Front matter `sources` của cả hai ticket trùng với backlog v2 |
| BR-003 trong scenario biên của FR-006 | BACKLOG | **Đã hết theo nghĩa hẹp:** writer đã bỏ các scenario biên và nêu ở [OPEN] #19. Còn hệ quả, xem F6-4 |
| V1: lấy cả mã BR nằm trong lời BR khác | VALIDATOR | **Đã sửa.** Chỉ lấy mã ở đầu bullet |
| V2: dòng comment cũng làm đạt kiểm tra "BR có trong AC" | VALIDATOR | **Đã sửa phần lớn.** Chỉ tính dòng có `Scenario` hoặc dòng tag `@`. Còn hở nhỏ, xem V2' |
| V3: không so nguyên văn BR, sources, depends_on với backlog | VALIDATOR | **Còn.** Thêm một chỗ hở mới, xem V4 |

Lỗi mới ở vòng này: D1 (phụ thuộc FR-015 bị khai ngược), T1 và T2 (chi tiết nằm ngoài nguồn của ticket), F6-3 (lập luận sai về số bản lưu vết từ chối), F6-4 (scenario BR-021 không tách được hai nhánh).

---

## (a) BR có nguyên văn backlog không; có dòng ghi chú lách validator không
- Đã so tự động 18 BR (9 BR mỗi ticket) với `business_rules.text` của backlog v2, sau khi bỏ dấu chấm cuối câu. **Cả 18 BR trùng nguyên văn.** Phần thêm vào chỉ là `(src: …)` và `[OPEN #n]`, đặt sau câu BR. Cách này chấp nhận được.
- Ở mục 8 của cả hai ticket, **không có dòng ghi chú hay comment nào chứa mã BR mà không phải dòng `Scenario:`**. Không có dấu hiệu lách validator.
- BR-043 được chép nguyên văn, kể cả tiền tố `[ASSUMPTION]`, và có [ASSUMPTION] #2 nêu rõ "không có nguồn". Cách xử lý này trung thực.

## (b) Đồng bộ giữa hai ticket
- **Thông báo:** đã so tự động năm câu E1–E5 và cột "Thông báo lỗi" của các dòng (1)–(5) ở mục 6. Hai ticket trùng nguyên văn. Câu "Bạn đang xử lý yêu cầu <mã yêu cầu>." cũng trùng, và cả hai đều gắn [ASSUMPTION #4].
- **Thứ tự ưu tiên:** hai ticket dùng cùng thứ tự (1) vai trò, (2) đã có quyết định hoặc đã hủy, (3) chờ Quản lý, (4) CSKH khác xử lý, (5) chưa nhận. Thứ tự này ghi giống nhau ở bước 4 và bước 6, ở đoạn đầu mục 4 và ở mục 6.
- **Đánh số chung:** #1–#12 dùng cùng số cho cùng chủ đề ở cả hai ticket (#2 BR-043, #3 thứ tự, #4 thông báo, #5 gom trạng thái E2, #6 trường hiển thị, #7 số chữ số, #8 A-006/A-015, #9 NFR, #10 BR-043 còn hở, #11 BR-006 so với BR-033, #12 vai trò Quản lý). Các mục riêng của FR-006 bắt đầu từ #13. Không thấy lệch số.
- Những chỗ còn lệch:
  - [WRITER, gợi ý] FR-005 bước 2 có cảnh báo tên chủ tài khoản (BR-017), còn FR-006 bước 2 mô tả cùng màn hình nhưng không nhắc tới. Lý do là rules của FR-006 không có BR-017. Nên thêm một câu vào mục 10 của FR-006: "cảnh báo tên chủ tài khoản thuộc FR-005", để tester không hiểu là màn từ chối không có cảnh báo.
  - [WRITER, gợi ý] Vòng 1 đã thống nhất gắn [ASSUMPTION #3] cho các scenario kiểm thứ tự ưu tiên. Nay cả hai ticket đều đã bỏ tag này: các scenario "vai trò được kiểm tra trước…", "trạng thái được kiểm tra trước…" và "chờ Quản lý… kiểm tra trước…" chỉ còn tag BR. Hai ticket vẫn khớp nhau, nhưng mất liên kết từ AC về giả định #3.
  - [WRITER, gợi ý] Thao tác "Nhận xử lý" được kiểm thử trùng lặp ở cả hai ticket (scenario nhận thành công, scenario "CSKH khác đang xử lý, chọn Nhận xử lý"). Backlog đã cho FR-006 phụ thuộc FR-005, vậy nên để FR-005 sở hữu các scenario này, còn FR-006 chỉ giữ các scenario chặn tại "Từ chối" và "Xác nhận từ chối".

## (c) Scenario có gắn đúng BR không
- Đã duyệt từng scenario. Tag BR khớp với điều mà Then kiểm chứng. Cụ thể:
  - BR-003 nằm ở hai ca biên và ở scenario đơn lớn.
  - BR-006 kiểm "đúng một bản lưu vết"; BR-033 kiểm nội dung lưu vết.
  - BR-017 có hai scenario (khác tên và trùng tên). BR-018 kiểm phần hiển thị dạng che.
  - BR-020 dùng cho E2 và E3; BR-023 cho E1; BR-043 cho E4, E5 và thao tác nhận.
  - FR-006: BR-007 và BR-024 dùng cho E6; BR-024 cho trường hợp có và không có diễn giải.
- Điểm còn yếu:
  - [WRITER, gợi ý] FR-005, scenario happy đầu tiên chỉ gắn BR-021, nhưng Then cũng dựa vào BR-003 (3.200.000đ ≤ 5.000.000đ). Nên thêm BR-003 vào tag.
  - [WRITER, gợi ý] FR-005, "Duyệt lần thứ hai": Then "chỉ có đúng một bản lưu vết duyệt" kiểm cả BR-006, và Given "chưa từng bị Kế toán trả về" dựa trên [OPEN #10]. Tag mới chỉ có BR-020 và [ASSUMPTION #5].
  - F6-4 (lỗi vừa, xem FR-006): scenario BR-021 không phân biệt được nhánh "CSKH từ chối thì kết thúc" của đơn lớn.

## (d) Chi tiết bịa
- Không phát hiện chi tiết bịa nào mà không gắn nhãn. Những chỗ sau đều có nhãn:
  - trường hiển thị (#6), thông báo (#4, #13), gom trạng thái E2 (#5);
  - kiểm tra lại ở bước 8 (#15), tên lý do mẫu (#14), BR-043 (#2).
- Ngưỡng và ca biên khớp A-003. Mục NFR không còn đưa số của A-017 vào, đúng theo ghi chú trong backlog.
- Có hai suy diễn không có nguồn trong phạm vi ticket. Chúng không phải bịa nhưng làm hụt điểm Truy vết:
  - **T1 [WRITER], FR-005 mục 6, dòng "Số tiền hoàn":** "Số nguyên, VND" và "hệ thống cấp, CSKH chỉ xem". Ý "không có phần lẻ" là của BR-015 (A-008). Ý "khách không chọn được số tiền" là của BR-014. Cả hai BR không nằm trong rules của FR-005, và A-008 không có trong sources. Cách sửa: dẫn BR-014, BR-015 (FR-001) làm tham chiếu, hoặc gắn [ASSUMPTION].
  - **T2 [WRITER/BACKLOG], FR-006 bước 2:** hiển thị "tên ngân hàng, tên chủ tài khoản". Hai trường này có nguồn ở A-010 (BR-016), nhưng A-010 không nằm trong sources của FR-006, và [ASSUMPTION] #6 của FR-006 ghi "nguồn (A-012) chỉ nêu thông tin tài khoản ngân hàng". A-012 chỉ nói về số tài khoản. Cách sửa: thêm A-010 vào #6 và vào backlog sources của FR-006, hoặc bỏ hai trường này khỏi bước 2.

---

## FR-005 — REVISE (13/16)
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- [NHẤT QUÁN][WRITER] **D1: khai phụ thuộc ngược với backlog.** Mục 10 ghi "Phụ thuộc: … FR-015 (thời hạn xử lý và nhắc quá hạn của bước duyệt)". Backlog thì có `FR-015.depends_on: [FR-005, …]` và `FR-005.depends_on: [FR-001]`. Nếu khai FR-005 phụ thuộc FR-015, hai ticket phụ thuộc vòng vào nhau. Mặt khác, FR-015 đã nằm ở "Ngoài phạm vi" của chính ticket. Cách sửa: bỏ FR-015 khỏi "Phụ thuộc", chỉ giữ ở "Ngoài phạm vi" (hoặc ghi thành "Liên quan").
- [TRUY VẾT][WRITER] T1: "Số nguyên, VND" và "hệ thống cấp, CSKH chỉ xem" ở mục 6 không có nguồn trong ticket.
- [INVEST][BACKLOG] Ticket vẫn gồm hai hành vi: "Nhận xử lý" (BR-043) và "Duyệt". Backlog v2 gán BR-043 vào FR-005 thay vì tách thành FR riêng, còn quyết định tách thì để ngỏ ở open_items L-01. Nếu giữ cách này, cần ghi rõ trong backlog rằng FR-005 sở hữu "Nhận xử lý" và FR-006 chỉ dùng lại.
### Gợi ý
- [WRITER] Thêm BR-003 vào tag của scenario happy đầu tiên. Thêm BR-006 và [OPEN #10] vào tag của "Duyệt lần thứ hai".
- [WRITER] Gắn lại [ASSUMPTION #3] cho ba scenario kiểm thứ tự ưu tiên.
- [WRITER] Chưa có scenario cho E1 tại bước 4 (người không phải CSKH chọn "Nhận xử lý"). Nên thêm, vì bước 4 có kiểm tra vai trò.

## FR-006 — REVISE (12/16)
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- [NHẤT QUÁN][WRITER] D1: mục 10 khai "Phụ thuộc … FR-015", nhưng backlog không có quan hệ này (FR-015 chỉ phụ thuộc FR-005, 007, 009, 010). Sửa như FR-005.
- [NHẤT QUÁN][WRITER] **F6-3: lập luận sai về số bản lưu vết từ chối.** [OPEN] #10 ghi: "Yêu cầu từng bị trả về rồi bị từ chối có thể có nhiều hơn một bản lưu vết từ chối". Scenario "Từ chối lần thứ hai" cũng có Given "chưa từng bị Kế toán trả về". Điều này không đúng:
  - "Bị từ chối" là trạng thái cuối (BR-020).
  - Kế toán chỉ trả về yêu cầu **đã duyệt** (BR-031).
  - Vậy một yêu cầu chỉ bị từ chối được tối đa một lần, kể cả khi trước đó đã bị trả về.

  Câu này được chép theo mẫu "duyệt lần thứ hai" của FR-005, nơi nó đúng. Cách sửa: bỏ Given "chưa từng bị Kế toán trả về" và bỏ câu cuối của #10 trong FR-006.
- [ĐẦY ĐỦ][WRITER/BACKLOG] **F6-4: scenario BR-021 không tách được hai nhánh.** Scenario "CSKH từ chối thì yêu cầu kết thúc, không sang Quản lý hay Kế toán" dùng số tiền 2.700.000đ. Đơn này dù được duyệt cũng không bao giờ sang "Chờ quản lý duyệt", nên vế "không phải Chờ quản lý duyệt" không kiểm chứng được gì. Điểm nghiệp vụ chính của A-005/Q-005 là **đơn lớn** bị CSKH từ chối thì không chuyển lên Quản lý, và điểm này chưa được kiểm thử. Writer đã nêu nguyên nhân ở [OPEN] #19: BR-003 không thuộc rules của FR-006. Cách sửa:
  - [BACKLOG] thêm BR-003 vào rules của FR-006, hoặc ghi rõ đơn lớn bị từ chối được kiểm thử ở đâu;
  - sau đó [WRITER] thêm một scenario với số tiền 8.500.000đ.
- [TRUY VẾT][WRITER/BACKLOG] T2: tên ngân hàng và tên chủ tài khoản ở bước 2 không có nguồn trong ticket. [ASSUMPTION] #6 ghi sai là nguồn A-012.
- [INVEST][BACKLOG] Giống FR-005: ticket lặp lại thao tác "Nhận xử lý" và kiểm thử trùng với FR-005.
### Gợi ý
- [WRITER] Bỏ các scenario "Nhận xử lý" bị trùng (xem (b)) hoặc ghi rõ đó là kiểm thử hồi quy của FR-005.
- [WRITER] [OPEN] #19 đang để chủ sở hữu là "Decomposer", tức một agent. Open Question phải có người chịu trách nhiệm, nên chuyển cho PO (Hùng).
- [WRITER] Mục 10 nên ghi "cảnh báo tên chủ tài khoản (BR-017) thuộc FR-005".

---

## Lỗi của validator
- **V2' — [VALIDATOR, nhỏ]** `scenario_lines` lấy mọi dòng chứa chuỗi `Scenario` (phân biệt hoa thường). Vì vậy một dòng comment như `# Scenario này không kiểm BR-0xx` vẫn được tính là có tham chiếu BR. Lần này không ticket nào dùng cách đó. Cách sửa: chỉ khớp `^\s*Scenario( Outline)?:` và chỉ lấy phần sau dấu `#`.
- **V3 — [VALIDATOR]** Validator vẫn không so nội dung BR với `business_rules.text`, và không so front matter `sources` với backlog. Lần này nội dung khớp là nhờ writer làm đúng chứ không phải nhờ validator kiểm.
- **V4 — [VALIDATOR, mới]** Validator không đối chiếu "Phụ thuộc" ở mục 10 với `depends_on` của backlog, nên D1 (khai FR-005 phụ thuộc FR-015, tạo vòng ngầm) lọt qua. Cách sửa: tách các mã FR trong dòng "Phụ thuộc", so với `depends_on`, rồi chạy `find_cycle` trên tập phụ thuộc đã gộp.

## Lỗi do backlog (còn lại)
- C6/INVEST: chưa quyết định tách "Nhận xử lý" thành FR riêng (L-01). Nếu không tách, cần ghi rõ FR nào sở hữu scenario của BR-043.
- BR-003 không thuộc rules của FR-006, nên không kiểm thử được nhánh đơn lớn bị CSKH từ chối (F6-4).
- Sources của FR-006 thiếu A-010 nếu giữ tên ngân hàng và tên chủ tài khoản ở màn chi tiết (T2).

## Chuyển thành Open Question (đã quá 2 vòng, người xử lý quyết định)
| # | Nội dung | Ticket | Nguồn lỗi | Người xử lý |
|---|----------|--------|-----------|-------------|
| OQ-R1 | Bỏ FR-015 khỏi "Phụ thuộc" ở mục 10 (D1) | FR-005, FR-006 | WRITER | BA |
| OQ-R2 | Sửa lập luận "nhiều bản lưu vết từ chối" ở #10 và Given của "Từ chối lần thứ hai" (F6-3) | FR-006 | WRITER | BA |
| OQ-R3 | Nhánh đơn lớn bị CSKH từ chối: thêm BR-003 vào FR-006 hoặc chỉ định FR kiểm thử nhánh này (F6-4) | FR-006, backlog | BACKLOG + WRITER | Decomposer, duyệt ở CHECKPOINT 2 |
| OQ-R4 | Nguồn cho "Số nguyên, VND, hệ thống cấp" (T1) và tên ngân hàng/tên chủ tài khoản (T2) | FR-005, FR-006 | WRITER (+ BACKLOG cho A-010) | BA |
| OQ-R5 | Tách "Nhận xử lý" thành FR riêng hoặc chỉ định FR-005 sở hữu; trả lời L-01 | FR-005, FR-006 | BACKLOG | PO (Hùng) |
| OQ-R6 | Sửa validator: V2' (khớp chặt dòng Scenario), V3 (so nguyên văn BR và sources), V4 (so mục "Phụ thuộc" với depends_on) | scripts/validate_fr.py | VALIDATOR | Người bảo trì pipeline |
