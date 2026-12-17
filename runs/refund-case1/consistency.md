# Consistency — refund-case1

Lần kiểm: chạy lại sau khi `review.md` được chấm lại (BA review, validator nâng cấp). Bản trước: `consistency.before-ba-review.md`.
Phạm vi: FR-002, FR-012, FR-013. Đối chiếu với `backlog.yaml` (sửa 2026-12-17 23:45), `model.yaml`, `answers.md` và glossary (`.claude/skills/fr-standard/glossary.md`).
Lưu ý: answers.md là GIẢ ĐỊNH ĐỂ TEST PIPELINE; việc dùng A-xxx không bị tính là lỗi.

Thang mức: **Nghiêm trọng** (chặn export hoặc làm sai hành vi giữa các FR) / **Vừa** (lệch giữa các FR hoặc giữa FR với glossary, cần sửa trước khi viết các FR còn lại) / **Nhẹ** (chưa đồng bộ về hình thức hoặc truy vết) / **Gợi ý** (không tính lỗi).

## Tổng hợp

| Mức | Số lỗi | Mã |
|-----|--------|----|
| Nghiêm trọng | 0 | - |
| Vừa | 3 | C-01, C-02, C-03 |
| Nhẹ | 7 | C-04 đến C-10 (C-10 đã thu hẹp, xem mục 7) |
| Gợi ý | 4 | G-1, G-2, G-3, G-4 (mới) |

Đã biết từ `review.md`, không đếm lại: OQ-R1 (FR-002 E2 thông báo chung, lệch A-022/BR-049), OQ-R2 (BR-009 nằm ở Given), OQ-R3 (bước 1 vs E1, hết phiên tại bước 8), OQ-R4, OQ-R5 (nghĩa của "lý do" trong BR-046: FR-002 hiểu là lý do hoàn tiền, FR-012 để OPEN, FR-013 là lý do từ chối), OQ-R6 (chuyển "Chờ quản lý duyệt" có báo khách không).

### Khác bản trước

| Mục | Bản trước | Bản này |
|-----|-----------|---------|
| Nội dung 3 FR | - | Không đổi (file sửa lần cuối 2026-12-16 23:35–23:36) |
| Backlog | - | Thêm `open_items` Q-011 (Trưởng CSKH = Quản lý CSKH?); comment ranh giới FR-012..015 / FR-016; `FR-002.sources` đã có S-003, S-010, A-010 |
| C-10 | FR-002 khai báo nguồn nhiều hơn backlog + model.yaml lệch backlog | Vế FR-002 đã hết (backlog khớp, validator mới kiểm `sources`). Chỉ còn vế model.yaml |
| C-06 | Chưa có câu hỏi chính thức | Đã có trong backlog `open_items`; glossary vẫn chưa cập nhật nên vẫn giữ mức nhẹ |
| Gợi ý | G-1..G-3 | Thêm G-4 (glossary "Ngày giao" chưa phản ánh BR-053) |
| Số lỗi | 0 / 3 / 7 | 0 / 3 / 7 (không đổi) |

## Kiểm tra tất định

- `python D:/Study/Teach/agents/scripts/validate_fr.py D:/Study/Teach/agents/runs/refund-case1` → `OK — tất cả ticket đạt kiểm tra tất định.` (validator mới: so tập BR, BR chép nguyên văn, `sources`, dòng "Phụ thuộc" với backlog; kiểm mã S-/A- trong thân ticket).
- `... --all` → FAIL 20 lỗi, tất cả dạng "Backlog có FR-xxx nhưng chưa có file". Không có ID trùng, không có phụ thuộc vòng.

FR cố ý chưa viết (không tính lỗi): FR-001, FR-003..FR-011, FR-014..FR-019, FR-021, FR-023, FR-024, FR-025. FR-020, FR-022 `deprecated` (gộp vào FR-021).

Kiểm thêm trên backlog: cả 53 BR (BR-001..BR-053) đều được gán cho ít nhất một FR không deprecated; không FR nào tham chiếu BR không tồn tại; actor của mọi FR thuộc ACT-01..ACT-04. `export/traceability.csv` khớp front matter của 3 FR.

---

## 1. Phủ

### 1.1 BR → FR / scenario (các BR gán cho FR-002, FR-012, FR-013)

| BR | FR | Scenario (tag trong comment) |
|----|----|------------------------------|
| BR-001 | FR-002 | "Gửi vào phút cuối của hạn"; "Mở biểu mẫu trong hạn nhưng gửi khi đã hết hạn" |
| BR-002 | FR-002 | outline "Không gửi thêm sau khi ... từ chối hoặc đã hủy"; "Đơn vừa quá hạn vừa đã có yêu cầu"; "Gửi gần đồng thời trên hai thiết bị" |
| BR-003 | FR-002 | happy; "Chưa chọn lý do, dữ liệu đã nhập được giữ lại" |
| BR-004 | FR-012, FR-013 | happy của cả hai |
| BR-005 | FR-012 | "3.000.001đ chuyển sang Chờ quản lý duyệt"; "CSKH không chấp thuận thay quản lý" |
| BR-007 | FR-012, FR-013 | FR-012 "Đúng 3.000.000đ ...", "3.000.001đ ..."; FR-013 outline ngưỡng (YC-202/203) |
| BR-008 | FR-012, FR-013 | FR-012 YC-103, YC-107; FR-013 outline ngưỡng, YC-210 |
| BR-009 | FR-012, FR-013 | happy (chỉ ở Given, OQ-R2) |
| BR-010 | FR-013 | happy; outline "Không nhập lý do từ chối" (vế "gửi kèm thông báo" chuyển FR-021) |
| BR-011 | FR-002 | happy; "Nhiều sản phẩm trong một yêu cầu" |
| BR-012 | FR-012 | "CSKH không sửa được số tiền hoàn" |
| BR-016 | FR-002 | outline "Đơn không còn đủ trạng thái hoặc thanh toán lúc gửi" |
| BR-017 | FR-002 | "Gửi vào phút cuối của hạn"; "Mở biểu mẫu trong hạn nhưng gửi khi đã hết hạn" |
| BR-018 | FR-002, FR-012, FR-013 | FR-002 DH-103, DH-104; FR-012 YC-105; FR-013 YC-204 |
| BR-019 | FR-002 | outline "Không gửi thêm sau khi ... từ chối hoặc đã hủy" |
| BR-021 | FR-002 | "Không sửa được yêu cầu đã gửi" |
| BR-022 | FR-002, FR-012, FR-013 | FR-002 happy; FR-012/FR-013 "Chưa nhận xử lý thì không ..." |
| BR-023 | FR-013 | happy ("khách thấy trạng thái Từ chối") |
| BR-031 | FR-002 | "Danh sách lý do cố định, chọn đúng một" |
| BR-032 | FR-002 | outline "Lý do Khác nhưng ghi chú không đạt" |
| BR-035 | FR-002, FR-013 | FR-002 500/501 ký tự ghi chú; FR-013 500/501 ký tự lý do từ chối |
| BR-036 | FR-002 | "Chưa đăng nhập" |
| BR-040 | FR-012, FR-013 | "CSKH khác không ... được"; "Chưa nhận xử lý thì không ..." |
| BR-046 | FR-002, FR-012, FR-013 | happy của cả ba; FR-012 YC-103 |
| BR-051 | FR-002 | "Bấm Gửi hai lần liên tiếp"; "Gửi gần đồng thời trên hai thiết bị" |
| BR-052 | FR-012, FR-013 | FR-012 YC-108; FR-013 YC-211, outline YC-213 |
| BR-053 | FR-002 | "Hạn tính theo ngày giao mới nhất" |

Kết quả: 27/27 BR trong phạm vi có FR và scenario. Các BR còn lại (BR-006, BR-013..015, BR-020, BR-024..030, BR-033, BR-034, BR-037..039, BR-041..045, BR-047..050) đều đã được gán FR trong backlog, chờ viết.

### 1.2 Goal / actor trong model.yaml

| Mục | FR | Ghi chú |
|-----|----|---------|
| G-01 (khách tự gửi) | FR-002 | Đủ |
| G-02 (báo kết quả) | FR-021 | Chưa viết |
| G-03 (giảm tải hotline) | FR-002 mục 1 | Chỉ ở bối cảnh; NFR-02 chưa có chỉ tiêu |
| G-04 (CSKH xem và duyệt) | FR-012, FR-013 (FR-010, FR-011 chưa viết) | Đủ trong phạm vi |
| G-05 / NFR-01 ("xử lý nhanh") | FR-016 (BR-025/026); FR-002 #13, FR-012 #7, FR-013 #8 để OPEN | Nhất quán |
| G-06 (Quản lý CSKH duyệt đơn lớn) | FR-012 (chuyển bước); FR-014/015 chưa viết | Đủ trong phạm vi |
| ACT-01..ACT-04 | FR-002; FR-012, FR-013; FR-012/013 (tham chiếu ACT-03); cả ba | Đủ |

---

## 2. Mâu thuẫn

### C-02 [Vừa] FR-012 không nói khách thấy trạng thái mới, khác FR-013 (còn nguyên)
- **Vị trí:** FR-012 mục 2 (hậu điều kiện), mục 5, mục 8 (YC-101, YC-103); backlog `FR-012.rules`.
- **Vấn đề:** FR-013 gán BR-023 và có Then "khách thấy trạng thái Từ chối"; FR-002 cũng có hậu điều kiện "khách thấy Mới". FR-012 là ticket song sinh nhưng không gán BR-023 và không có hậu điều kiện / Then nào về việc khách thấy "Đã duyệt" hoặc "Chờ quản lý duyệt". Theo BR-023 khách thấy mọi trạng thái, kể cả "Chờ quản lý duyệt".
- **Đề xuất:** Decomposer thêm BR-023 vào `FR-012.rules` (validator mới bắt buộc sửa ở backlog trước), rồi FR-012 thêm hậu điều kiện và Then tương ứng. Nếu không muốn khách thấy "Chờ quản lý duyệt" thì đặt câu hỏi sửa BR-023 (gắn với OQ-R6).

### C-03 [Vừa] Lịch sử ghi cùng kết quả "Chấp thuận" cho hai chuyển trạng thái khác nhau (còn nguyên)
- **Vị trí:** FR-012 bước 6, mục 7, scenario YC-101 và YC-103.
- **Vấn đề:** "Đang xử lý → Đã duyệt" và "Đang xử lý → Chờ quản lý duyệt" đều ghi kết quả "Chấp thuận". FR-021 (thông báo "kết quả duyệt", BR-030) và FR-023 (lịch sử) không phân biệt được duyệt cuối với chuyển cấp.
- **Đề xuất:** FR-012 ghi thêm trạng thái sau thao tác trong bản ghi lịch sử; chuẩn hóa từ vựng sự kiện BR-046 trong backlog, dùng chung cho FR-014/015/021/023.

### C-09 [Nhẹ] Tag BR ở E2 của hai FR song sinh không khớp (còn nguyên)
- **Vị trí:** FR-012 mục 4 E2 và YC-107 ghi (BR-005, BR-008); FR-013 mục 4 E2 và YC-210 ghi (BR-008).
- **Đề xuất:** Dùng cùng bộ tag (BR-005, BR-008) cho cả hai. FR-013 hiện không có BR-005 trong `rules`, nên hoặc thêm BR-005 vào `FR-013.rules`, hoặc bỏ BR-005 khỏi E2 của FR-012.

Đã kiểm tra và thấy khớp: ngưỡng 3.000.000đ / 3.000.001đ (FR-012, FR-013, BR-007); 500 ký tự (FR-002 ghi chú, FR-013 lý do từ chối, BR-035); năm thông báo E1–E5 giống hệt giữa FR-012 và FR-013; thứ tự ưu tiên E3 > E2 > E4 > E1; danh sách lý do khớp BR-031; hạn 7 ngày (ngày 0, 23:59, ngày giao mới nhất) khớp BR-017/BR-053; thông báo "Đơn hàng này đã có yêu cầu hoàn tiền." dùng thống nhất trong FR-002.

---

## 3. Trùng lặp

Không có hai FR đã viết nào mô tả cùng hành vi. FR-020, FR-022 đã gộp đúng vào FR-021; FR-003/004/014/015 đã được tách lại khỏi FR-002/012/013 trong backlog và ba FR đã viết đều đẩy phần đó ra ngoài phạm vi đúng cách.

- **G-1 [Gợi ý]** FR-012 và FR-013 chép cùng khối điều kiện chặn (E1–E5, mục 6, thứ tự ưu tiên); FR-014/015 sẽ cần khối tương tự. Nên định nghĩa một lần (BR mới hoặc ghi chú backlog) rồi tham chiếu. C-09 là ví dụ trôi đầu tiên.
- **G-2 [Gợi ý, theo dõi khi viết]** BR-007, BR-012 gán cho cả FR-001 và FR-012: FR-001 chỉ nên giữ phần tính tiền. `FR-008.rules` gần bao trọn `FR-002.rules`: FR-008 nên tham chiếu FR-002. Ranh giới FR-002/FR-005 xem OQ-R1.

---

## 4. Thuật ngữ

### C-01 [Vừa] Glossary thiếu hai trạng thái mà cả ba FR dùng (còn nguyên)
- **Vị trí:** glossary dòng 12: `Mới → Đang xử lý → Đã duyệt / Từ chối → Đã hoàn tiền`. BR-022/BR-023 và FR-002 mục 5, FR-012 A1/E2, FR-013 E2/YC-213 dùng thêm "Chờ quản lý duyệt" và "Đã hủy".
- **Ảnh hưởng:** FR-012, FR-013; sau này FR-007, FR-014, FR-015, FR-016.
- **Đề xuất:** Cập nhật glossary theo BR-022/BR-023. Không sửa ticket.

### C-04 [Nhẹ] "Số tiền hoàn" và "số tiền xin hoàn" (còn nguyên)
- **Vị trí:** FR-002 (mục 2, 6, Then) và FR-012 (mục 2, 6) dùng "số tiền hoàn"; BR-007, FR-012 mục 1 và mục 3, FR-013 (YC-201..203) dùng "số tiền xin hoàn".
- **Đề xuất:** Thêm "Số tiền hoàn" vào glossary (theo BR-011/BR-041, "Không dùng: số tiền xin hoàn"), chuẩn hóa ở lần sửa ticket kế tiếp.

### C-05 [Nhẹ] Cùng một hành động có nhiều tên (còn nguyên)
- **Vị trí:** BR-004, BR-046 "duyệt"; BR-008 "đồng ý"; BR-009, FR-012, FR-013 "Chấp thuận"; trạng thái "Đã duyệt". Gốc của C-03.
- **Đề xuất:** Glossary ghi: hành động "Chấp thuận"/"Từ chối"; trạng thái "Đã duyệt"/"Từ chối"; tránh "đồng ý".

### C-06 [Nhẹ] "Trưởng CSKH" chưa có trong glossary (đã có tiến triển)
- **Vị trí:** mục 11 của cả ba FR ghi chủ sở hữu "Lan Nguyen (Trưởng CSKH)"; BR-027 và backlog `open_items` Q-011 hiểu "Trưởng CSKH" là "Quản lý CSKH". Glossary chỉ cấm "trưởng nhóm".
- **Thay đổi:** backlog đã thêm `open_items` Q-011 nên câu hỏi đã được ghi chính thức. Glossary vẫn chưa phản ánh.
- **Đề xuất:** Khi có đáp án Q-011, thêm "Trưởng CSKH" vào cột "Không dùng" của Quản lý CSKH hoặc tạo actor riêng; trong ticket, "Trưởng CSKH" chỉ là chức danh stakeholder nên không cần sửa.

### C-07 [Nhẹ] Định dạng ngày không thống nhất (còn nguyên)
- **Vị trí:** FR-002 dùng `2026-03-01`; FR-012, FR-013 dùng `01/12/2026`.
- **Đề xuất:** Chọn một định dạng, ghi vào fr-standard.

- **G-4 [Gợi ý, mới]** Glossary định nghĩa "Ngày giao" là "ngày đơn chuyển sang Đã giao", chưa nói gì khi ngày giao được cập nhật. BR-053 và FR-002 scenario "Hạn tính theo ngày giao mới nhất" dùng khái niệm "ngày giao mới nhất". Nên bổ sung định nghĩa vào glossary. Tương tự, "Hoàn tiền toàn phần" trong glossary và "hoàn toàn bộ đơn" ở BR-042 cần thống nhất khi viết FR-001.

---

## 5. Trạng thái (vòng đời)

| Trạng thái | FR tạo ra | FR tiêu thụ | Kết luận |
|-----------|-----------|-------------|----------|
| Mới | FR-002 (FR-008, FR-009 chưa viết) | FR-011 (nhận xử lý), FR-007 (hủy); FR-012/013 E4 chặn | OK |
| Đang xử lý | FR-011 | FR-012, FR-013 | OK |
| Chờ quản lý duyệt | FR-012 A1 | FR-014, FR-015, FR-016; FR-012/013 E2 chặn | OK |
| Đã duyệt | FR-012 (và FR-014) | FR-017, FR-018; FR-019 giữ trạng thái khi trả tiền lỗi (BR-015) | OK |
| Từ chối | FR-013 (và FR-015) | Cuối (BR-023); FR-002 E3 chặn gửi lại | OK |
| Đã hủy | FR-007 | Cuối; FR-002 E3 chặn gửi lại | Xem C-08 |
| Đã hoàn tiền | FR-017, FR-018 | Cuối | OK |

Không có trạng thái mồ côi.

### C-08 [Nhẹ] FR-012 và FR-013 chưa xử lý trạng thái "Đã hủy" (còn nguyên)
- **Vị trí:** E3 của FR-012 và FR-013 liệt kê Đã duyệt, Từ chối, Đã hoàn tiền, không có Đã hủy; cả hai để OPEN #9.
- **Vấn đề:** Trên lý thuyết yêu cầu "Mới" chỉ bị khách hủy trước khi nhận xử lý (BR-020), nên E4 hay E3 sẽ được dùng chưa rõ; chưa có thông báo nào cho trường hợp này.
- **Đề xuất:** Gom OPEN #9 của hai FR thành một câu hỏi; sau khi có đáp án, thêm "Đã hủy" vào E3 hoặc tạo điều kiện chặn riêng, áp dụng chung cho FR-011, FR-014, FR-015.

---

## 6. Phân quyền

Vai trò xuất hiện trong FR: Khách hàng, CSKH, Quản lý CSKH, Hệ thống — đều có trong `actors` (ACT-01..04). "Người dùng chưa đăng nhập" (FR-002 E1) là ngoại lệ, không phải vai trò; "Kế toán/Tài chính" (FR-002 #12) và "Trưởng CSKH" (chủ sở hữu câu hỏi) không phải actor. Không có lỗi.

Đã kiểm tra: mục 7 của FR-012 và FR-013 nhất quán (chỉ CSKH đã nhận xử lý được thao tác; quyết định của Quản lý CSKH thuộc FR-014/015). Câu hỏi Quản lý CSKH có được làm bước của CSKH (FR-012 #8, FR-013 #10) là một câu hỏi, nên gom. ACT-03 vẫn dựa trên AS-01 (confidence low).

---

## 7. Truy vết (model và backlog)

### C-10 [Nhẹ] model.yaml chưa đồng bộ với backlog (thu hẹp)
- **Đã hết:** FR-002 front matter khai báo S-003, S-010, A-010 nay đã có trong `backlog.yaml FR-002.sources`; validator mới kiểm khớp `sources`, và `export/traceability.csv` khớp ticket.
- **Còn lại:** `model.yaml` chỉ có BR-001..BR-006; BR-003 và BR-005 cùng ID nhưng khác văn bản với backlog; BR-005 và T-01 vẫn `vague: true` dù BR-007 đã có ngưỡng; AS-02 và AS-04 đã được A-008 / A-007 trả lời (BR-019, BR-018) nhưng vẫn ghi là giả định; BR-007..BR-053 chỉ có trong backlog.
- **Đề xuất:** Ghi rõ trong model.yaml rằng danh mục BR có hiệu lực là `backlog.yaml business_rules`, hoặc đồng bộ lại (không đổi ID, quy tắc 5).

- **G-3 [Gợi ý]** `FR-012.depends_on` chỉ có FR-011, trong khi FR-012 dùng số tiền do FR-001 tính. Phụ thuộc vẫn có qua chuỗi FR-011 → FR-010 → FR-002 → FR-001, có thể ghi trực tiếp cho rõ.
