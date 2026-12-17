# Review — case2

Vòng chấm: 5. Đây là lần chấm lại sau khi backlog thêm BR-003, S-007 và A-003 vào FR-006, và writer cập nhật FR-006. Phạm vi gồm FR-005 (chỉ xác nhận) và FR-006 (chấm lại độc lập). Bản review trước lưu ở `review.round4.md`. Bản backlog trước lưu ở `backlog.v2.yaml`.

Kiểm tra tất định: lệnh `python D:\Study\Teach\agents\scripts\validate_fr.py D:\Study\Teach\agents\runs\case2` trả về "OK — tất cả ticket đạt kiểm tra tất định."

Nhãn nguồn lỗi: **[WRITER]** do fr-writer sửa. **[BACKLOG]** do decomposer sửa backlog.yaml, sau đó phải duyệt lại ở CHECKPOINT 2. **[VALIDATOR]** sửa ở scripts/validate_fr.py.

## Tổng quan
| FR | Điểm /16 | Kết luận |
|----|----------|----------|
| FR-005 | 15/16 (94%) | **PASS**, không bị ảnh hưởng. Ticket không đổi kể từ vòng 4 và mục FR-005 trong backlog cũng không đổi |
| FR-006 | 14/16 (88%, đạt ngưỡng ≥ 14/16) | **PASS**. Không có lỗi nghiêm trọng. Còn một lỗi nhất quán nhỏ (writer) và lỗi INVEST (backlog) |

Điểm từng tiêu chí, theo thứ tự Rõ ràng / Đầy đủ / Nhất quán / Kiểm thử / Truy vết / Trung thực / Đúng tầng / INVEST:
- FR-005: 2 / 2 / 2 / 2 / 2 / 2 / 2 / 1
- FR-006: 2 / 2 / 1 / 2 / 2 / 2 / 2 / 1

---

## Đối chiếu với review vòng 4
| Mục vòng 4 | Tình trạng |
|---|---|
| F6-4 / OQ-R3: không có scenario nào kiểm nhánh "đơn lớn bị CSKH từ chối" | **Đã đóng.** Backlog đã thêm BR-003, S-007 và A-003 vào FR-006. Ticket có scenario YC-3004 (8.500.000đ), gắn # BR-021, BR-003. Scenario 2.700.000đ có vế Then rỗng nghĩa đã bị bỏ |
| F6-3 / OQ-R2': vế "chưa từng bị Kế toán trả về" trong scenario "Từ chối lần thứ hai" | **Đã đóng.** Given nay chỉ còn "ở trạng thái "Bị từ chối" sau khi Lan từ chối" |
| Gợi ý: chủ sở hữu #19 là "Decomposer" | **Đã đóng.** Nay chỉ còn PO (Hùng) |
| OQ-R4': A-010 chưa có trong `sources` của FR-006 | **Còn nguyên** [BACKLOG] |
| OQ-R5: "Nhận xử lý" nằm chung ticket, có scenario trùng với FR-005 | **Còn nguyên** [BACKLOG] |
| Gợi ý: ghi trong mục 10 rằng cảnh báo tên chủ tài khoản (BR-017) thuộc FR-005 | **Chưa làm** [WRITER] |
| OQ-R6': V5 của validator | **Còn nguyên** [VALIDATOR] |

---

## FR-005 — PASS (15/16), xác nhận không bị ảnh hưởng
- File `fr/FR-005.md` không thay đổi kể từ vòng 4. Mục FR-005 trong backlog.yaml cũng giống hệt backlog.v2.yaml. Thay đổi duy nhất của backlog nằm ở `rules` và `sources` của FR-006.
- Mục 10 của FR-005 ghi "nhánh 'CSKH từ chối thì kết thúc' của BR-021 (FR-006)". Nay FR-006 đã có scenario cho nhánh này, nên câu đó vẫn đúng.
- Các mục còn lại giữ nguyên như vòng 4: INVEST bị trừ do backlog; các Gợi ý của writer (nguồn của "đơn vị VND" ở #6, tag BR-003 cho scenario 3.200.000đ, tag BR-006/[OPEN #10] cho "Duyệt lần thứ hai", tag [ASSUMPTION #3], chưa có E1 tại bước 4) vẫn chưa làm. Không trừ điểm.

## FR-006 — PASS (14/16)
### Lỗi nghiêm trọng
- Không có. Ngưỡng ở BR-003 và ở Given của YC-3004 ("trên 5.000.000đ nên là đơn lớn") khớp A-003. BR-003 và BR-021 nguyên văn khớp backlog. Mọi BR trong rules đều có ít nhất một scenario: BR-003 và BR-021 (YC-3004), BR-006 (YC-3005), BR-007 (YC-3009), BR-018 (YC-3008), BR-020 (YC-3012 đến YC-3018), BR-023 (YC-3010, YC-3011), BR-024 (YC-3001, YC-3003), BR-033 (YC-3006), BR-043 (YC-3002, YC-3007, YC-3019 đến YC-3021). Không có giải pháp kỹ thuật nào lẫn vào.

### Kiểm tra riêng theo yêu cầu
**1. Scenario đơn lớn bị CSKH từ chối (YC-3004, # BR-021, BR-003): đạt.**
- Given nêu 8.500.000đ, ghi rõ đó là đơn lớn theo ngưỡng của BR-003, trạng thái "Chờ CSKH duyệt" và CSKH đã nhận xử lý. Nhờ vậy scenario độc lập với các scenario khác.
- Then khẳng định "Bị từ chối", không phải "Chờ quản lý duyệt" và không phải "Chờ hoàn tiền". Khác với scenario 2.700.000đ cũ, ở đây vế "không phải Chờ quản lý duyệt" có giá trị phân biệt thật: nếu hệ thống chuyển đơn lớn bị từ chối lên Quản lý thì scenario này fail. Như vậy scenario kiểm được đúng câu "CSKH từ chối thì kết thúc" của A-005/BR-021.
- Phần "không sang Kế toán" được kiểm gián tiếp qua vế "không phải Chờ hoàn tiền". Cách này chấp nhận được vì BR-020 không có trạng thái nào khác ứng với "đã chuyển Kế toán".

**2. Không có scenario biên 5.000.000đ / 5.000.001đ: hợp lý.**
- Ở FR-006, kết quả từ chối là "Bị từ chối" ở cả hai phía ngưỡng (BR-021: "CSKH từ chối thì kết thúc", không phân biệt đơn lớn hay nhỏ). Scenario biên chỉ có ý nghĩa khi hai phía ngưỡng cho kết quả khác nhau, mà ở đây kết quả giống nhau nên scenario biên không phân biệt được hành vi nào.
- Phía "không lớn" đã có YC-3001 (1.200.000đ) và YC-3003. Phía "lớn" đã có YC-3004. Biên của ngưỡng đã được FR-005 kiểm ở hai scenario 5.000.000đ và 5.000.001đ.
- Không trừ điểm Đầy đủ vì lý do này.

**3. [OPEN] #19: lập luận đúng nhưng xếp sai loại** (xem Lỗi vừa, mục N1).

### Lỗi vừa
- **N1 — [NHẤT QUÁN][WRITER]** Ticket lệch nội bộ quanh BR-003 sau khi backlog thêm rule này.
  - Mục 10 vẫn ghi "Ngoài phạm vi: CSKH duyệt yêu cầu và **ngưỡng đơn lớn** (FR-005)", trong khi mục 5 có BR-003 và scenario YC-3004 dùng ngưỡng đó. Cách sửa: đổi câu thành "CSKH duyệt yêu cầu và kiểm thử biên ngưỡng đơn lớn 5.000.000đ / 5.000.001đ (FR-005)".
  - Ở mục 5, BR-021 bị gắn [OPEN #19]. BR-021 không có điểm nào đang mở: nó khớp nguyên văn backlog và có nguồn S-003, A-005. Người đọc sẽ hiểu sai rằng rule này chưa chốt. Cách sửa: gỡ "[OPEN #19]" khỏi dòng BR-021.
  - [OPEN] #19 nhờ PO "xác nhận cách làm này", nhưng việc có viết scenario biên hay không là quyết định thiết kế kiểm thử của BA/QA, không phải câu hỏi nghiệp vụ. Hơn nữa, việc thêm BR-003 đã được người dùng duyệt (chú thích trong backlog.yaml ghi "theo quyết định người dùng"). Giữ #19 dưới dạng OPEN sẽ tạo một mục chờ PO không cần thiết. Cách sửa: đóng #19; chuyển lập luận "ngưỡng không quyết định kết quả từ chối, biên kiểm ở FR-005" vào mục 10 như ghi chú ở trên, hoặc đổi #19 thành [ASSUMPTION] nếu muốn giữ dấu vết.
- **[INVEST][BACKLOG]** Giống vòng 4 (OQ-R5). FR-006 vẫn kiểm lại "Nhận xử lý" qua hai scenario "CSKH nhận xử lý yêu cầu thành công" (YC-3002) và "CSKH khác đang xử lý, chọn Nhận xử lý" (YC-3019). Hai scenario này trùng với FR-005, trong khi FR-006 đã khai phụ thuộc FR-005. Việc tách hay không phụ thuộc vào L-01. Lỗi này không chặn PASS.

### Lỗi nhỏ
- **[TRUY VẾT][BACKLOG]** A-010 (nguồn của tên ngân hàng và tên chủ tài khoản ở bước 2) vẫn chưa có trong `sources` của FR-006. Writer đã ghi rõ điều này ở #6 nên không trừ điểm. Backlog vòng này chỉ thêm S-007 và A-003 mà bỏ sót A-010.
- **[RÕ RÀNG][WRITER]** Given của scenario YC-3020 ("Hoa đang xem chi tiết YC-3020 chưa có người xử lý") không nêu trạng thái, nhưng Then lại khẳng định "vẫn là 'Chờ CSKH duyệt'". Nên thêm "ở 'Chờ CSKH duyệt'" vào Given. Không trừ điểm vì có thể suy ra trạng thái từ ngữ cảnh.

### Gợi ý (không trừ điểm)
- [WRITER] Scenario "Từ chối lần thứ hai" có Then "chỉ có đúng một bản lưu vết từ chối", tức là đang kiểm BR-006, nhưng tag mới chỉ có BR-020 và [ASSUMPTION #5]. Nên gắn thêm BR-006.
- [WRITER] Mục 10 nên ghi "Cảnh báo tên chủ tài khoản khác tên khách (BR-017) thuộc FR-005". Bước 2 có hiển thị tên chủ tài khoản, nên tester có thể hiểu nhầm là màn từ chối không có cảnh báo.
- [WRITER] Mục 11 #1 liệt kê các giá trị giả định đang dùng. Nên thêm "ngưỡng đơn lớn 5.000.000đ (A-003)", vì answers.md đánh dấu riêng Q-003 là [GIẢ ĐỊNH TEST].
- [BACKLOG] Dòng chú thích đầu backlog.yaml vẫn ghi "Bản v2 ... bản trước lưu ở backlog.v1.yaml". Thực tế bản trước giờ là backlog.v2.yaml, nên cần cập nhật số phiên bản.

---

## Lỗi của validator (còn lại)
- **V5 — [VALIDATOR]** Giữ nguyên như vòng 4. Validator chưa so mã S-/A- xuất hiện trong thân ticket với `sources` (ví dụ A-010 ở #6 của FR-006), và chưa so mục 12 với front matter. Lần này mục 12 khớp front matter nên không gây lỗi.
- Hai lỗi N1 (mục 10 lệch với rules, nhãn OPEN gắn sai lên BR) là lỗi cần phán đoán, không nên đưa vào validator.

## Chuyển thành Open Question (đã quá 2 vòng, người xử lý quyết định)
| # | Nội dung | Ticket | Nguồn lỗi | Người xử lý |
|---|----------|--------|-----------|-------------|
| OQ-R7 | N1: sửa câu ngoài phạm vi về "ngưỡng đơn lớn" ở mục 10; gỡ [OPEN #19] khỏi BR-021; đóng #19 hoặc đổi thành ghi chú/[ASSUMPTION] | FR-006 | WRITER | BA |
| OQ-R4'' | Thêm A-010 vào `sources` của FR-006 trong backlog; bổ sung nguồn cho "đơn vị VND" ở #6 của FR-005 | FR-005, FR-006 | BACKLOG (A-010), WRITER (#6) | Decomposer, BA |
| OQ-R5 | Tách "Nhận xử lý" thành FR riêng, hoặc ghi rõ trong backlog rằng FR-005 sở hữu thao tác này và bỏ các scenario trùng ở FR-006. Trả lời L-01 | FR-005, FR-006 | BACKLOG | PO (Hùng) |
| OQ-R6' | V5: so mã nguồn trong thân ticket với `sources`, và mục 12 với front matter | scripts/validate_fr.py | VALIDATOR | Người bảo trì pipeline |

Các mục đã đóng so với vòng 4: OQ-R3 (F6-4) và OQ-R2' (F6-3).

Nếu làm xong OQ-R7 thì FR-006 lên 15/16, vì Nhất quán sẽ lên 2. Điểm INVEST còn lại của cả hai ticket phụ thuộc vào quyết định ở OQ-R5.
