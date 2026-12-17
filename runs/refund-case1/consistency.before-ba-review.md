# Consistency — refund-case1

Phạm vi: FR-002, FR-012, FR-013 (đã qua critic vòng 2, xem `review.md`). Đối chiếu với `backlog.yaml`, `model.yaml`, `answers.md` và glossary (`.claude/skills/fr-standard/glossary.md`).
Lưu ý: answers.md là GIẢ ĐỊNH ĐỂ TEST PIPELINE; việc dùng A-xxx không bị tính là lỗi.

Thang mức: **Nghiêm trọng** (chặn export hoặc làm sai hành vi giữa các FR) / **Vừa** (lệch giữa các FR hoặc giữa FR với glossary, cần sửa trước khi viết các FR còn lại) / **Nhẹ** (chưa đồng bộ về hình thức hoặc truy vết) / **Gợi ý** (không tính lỗi).

## Tổng hợp

| Mức | Số lỗi mới | Mã |
|-----|-----------|----|
| Nghiêm trọng | 0 | - |
| Vừa | 3 | C-01, C-02, C-03 |
| Nhẹ | 7 | C-04 đến C-10 |
| Gợi ý | 3 | G-1, G-2, G-3 |

Đã biết từ `review.md`, không đếm lại: OQ-R1 (FR-002 E2 thông báo chung, lệch A-022/BR-049), OQ-R2 (BR-009 nằm ở Given), OQ-R3, OQ-R4, OQ-R5 (nghĩa của "lý do" trong BR-046), OQ-R6 (chuyển "Chờ quản lý duyệt" có báo khách không).

## Kiểm tra tất định

`python D:/Study/Teach/agents/scripts/validate_fr.py D:/Study/Teach/agents/runs/refund-case1 --all` trả về FAIL với 20 lỗi. Cả 20 lỗi đều thuộc loại "Backlog có FR-xxx nhưng chưa có file". Không có ID trùng và không có phụ thuộc vòng.

FR cố ý chưa viết (không tính lỗi): FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-021, FR-023, FR-024, FR-025. FR-020 và FR-022 đã `deprecated` (gộp vào FR-021).

Danh sách `rules` trong backlog khớp đúng mục 5 và mục 12 của cả 3 FR.

---

## 1. Phủ

### 1.1 BR → FR / scenario (chỉ các BR gán cho FR-002, FR-012, FR-013)

| BR | FR | Scenario (tag trong comment) |
|----|----|------------------------------|
| BR-001 | FR-002 | "Gửi vào phút cuối của hạn"; "Mở biểu mẫu trong hạn nhưng gửi khi đã hết hạn" |
| BR-002 | FR-002 | "Không gửi thêm sau khi ... từ chối hoặc đã hủy"; "Đơn vừa quá hạn vừa đã có yêu cầu"; "Gửi gần đồng thời trên hai thiết bị" |
| BR-003 | FR-002 | happy; "Chưa chọn lý do, dữ liệu đã nhập được giữ lại" |
| BR-004 | FR-012, FR-013 | FR-012 happy; FR-013 happy |
| BR-005 | FR-012 | "3.000.001đ chuyển sang Chờ quản lý duyệt"; "CSKH không chấp thuận thay quản lý" |
| BR-007 | FR-012, FR-013 | FR-012 "Đúng 3.000.000đ ...", "3.000.001đ ..."; FR-013 outline ngưỡng (YC-202/203) |
| BR-008 | FR-012, FR-013 | FR-012 "3.000.001đ ...", "CSKH không chấp thuận thay quản lý"; FR-013 outline ngưỡng, "Yêu cầu đang chờ quản lý duyệt" |
| BR-009 | FR-012, FR-013 | happy của cả hai FR (đang nằm ở Given, xem OQ-R2) |
| BR-010 | FR-013 | happy; "Không nhập lý do từ chối" |
| BR-011 | FR-002 | happy; "Nhiều sản phẩm trong một yêu cầu"; outline sản phẩm/số lượng (không có tag) |
| BR-012 | FR-012 | "CSKH không sửa được số tiền hoàn" |
| BR-016 | FR-002 | outline "Đơn không còn đủ trạng thái hoặc thanh toán lúc gửi" |
| BR-017 | FR-002 | "Gửi vào phút cuối của hạn"; "Mở biểu mẫu trong hạn nhưng gửi khi đã hết hạn" |
| BR-018 | FR-002, FR-012, FR-013 | FR-002 DH-103, DH-104; FR-012 YC-105; FR-013 YC-204 |
| BR-019 | FR-002 | outline "Không gửi thêm sau khi ... từ chối hoặc đã hủy" |
| BR-021 | FR-002 | "Không sửa được yêu cầu đã gửi" |
| BR-022 | FR-002, FR-012, FR-013 | FR-002 happy (Mới); FR-012/FR-013 "Chưa nhận xử lý thì không ..." |
| BR-023 | FR-013 | happy ("khách thấy trạng thái Từ chối") |
| BR-031 | FR-002 | "Danh sách lý do cố định, chọn đúng một" |
| BR-032 | FR-002 | outline "Lý do Khác nhưng ghi chú không đạt" |
| BR-035 | FR-002, FR-013 | FR-002 500/501 ký tự ghi chú; FR-013 500/501 ký tự lý do từ chối |
| BR-036 | FR-002 | "Chưa đăng nhập" |
| BR-040 | FR-012, FR-013 | "CSKH khác không ... được"; "Chưa nhận xử lý thì không ..." |
| BR-046 | FR-002, FR-012, FR-013 | happy của cả ba FR; FR-012 YC-103 |
| BR-051 | FR-002 | "Bấm Gửi hai lần liên tiếp"; "Gửi gần đồng thời trên hai thiết bị" |
| BR-052 | FR-012, FR-013 | FR-012 YC-108; FR-013 YC-211, outline YC-213 |
| BR-053 | FR-002 | "Hạn tính theo ngày giao mới nhất" |

Kết quả: cả 27 BR trong phạm vi đều có ít nhất một FR và một scenario. Không thiếu.

### 1.2 Goal / actor trong model.yaml (trong phạm vi 3 FR)

| Mục | FR | Ghi chú |
|-----|----|---------|
| G-01 (khách tự gửi) | FR-002 | Đủ |
| G-03 (giảm tải hotline) | FR-002 mục 1 | Chỉ nêu ở phần bối cảnh. Chưa có chỉ tiêu đo (NFR-02 `measured: false`) |
| G-04 (CSKH xem và duyệt) | FR-012, FR-013 | Đủ |
| G-06 (Quản lý CSKH duyệt đơn lớn) | FR-012 (chuyển bước) | Phần quyết định nằm ở FR-014/015, chưa viết |
| G-05 / NFR-01 ("xử lý nhanh") | FR-002 #13, FR-012 #7, FR-013 #8 | Cả ba FR đều để OPEN, nhất quán. Hạn quyết định (BR-025/026) nằm ở FR-016 |
| G-02 (báo kết quả) | FR-021 | Ngoài phạm vi (chưa viết) |
| ACT-01, ACT-02 | FR-002; FR-012, FR-013 | Đủ |
| ACT-03 | FR-012, FR-013 (tham chiếu) | Actor chính ở FR-014/015 |
| ACT-04 | cả ba (hệ thống) | Đủ |

---

## 2. Mâu thuẫn

### C-02 [Vừa] FR-012 không nói khách thấy trạng thái mới, khác với FR-013
- **Vị trí:** FR-012 mục 2 (hậu điều kiện), mục 5 và mục 8; backlog `FR-012.rules`.
- **Vấn đề:** FR-013 gán BR-023 ("khách thấy mọi trạng thái trên trang chi tiết đơn") và có bước Then "khách thấy trạng thái Từ chối". FR-012 là ticket song sinh nhưng không gán BR-023 và không có hậu điều kiện hay Then nào về việc khách thấy "Đã duyệt" hoặc "Chờ quản lý duyệt". Theo BR-023 thì khách thấy cả "Chờ quản lý duyệt", nghĩa là trạng thái nội bộ này lộ ra cho khách. Điểm này nối với OQ-R6 nhưng là một vấn đề khác: OQ-R6 hỏi về thông báo, còn đây là việc hiển thị trạng thái.
- **Đề xuất:** Decomposer thêm BR-023 vào `FR-012.rules`. FR-012 bổ sung hậu điều kiện và Then "khách thấy trạng thái 'Đã duyệt' / 'Chờ quản lý duyệt' trên trang chi tiết đơn". Nếu không muốn khách thấy "Chờ quản lý duyệt" thì đưa thành câu hỏi để sửa BR-023.

### C-03 [Vừa] Lịch sử ghi cùng kết quả "Chấp thuận" cho hai chuyển trạng thái khác nhau
- **Vị trí:** FR-012 happy (YC-101) và scenario YC-103; mục 7.
- **Vấn đề:** Cả "Đang xử lý → Đã duyệt" và "Đang xử lý → Chờ quản lý duyệt" đều được ghi với kết quả "Chấp thuận". BR-046 liệt kê thao tác "duyệt". Khi đọc lịch sử (FR-023) và khi FR-021 quyết định gửi thông báo "kết quả duyệt" (BR-030), không phân biệt được duyệt cuối với chuyển cấp. Kết hợp với C-01 về thuật ngữ, các FR-014/015/021/023 sẽ dễ hiểu khác nhau.
- **Đề xuất:** FR-012 ghi thêm trạng thái kết quả vào bản ghi lịch sử (ví dụ: kết quả "Chấp thuận", trạng thái sau "Chờ quản lý duyệt"). Chuẩn hóa từ vựng sự kiện của BR-046 trong backlog, dùng chung cho FR-014/015/023.

### C-09 [Nhẹ] Tag BR ở E2 của hai FR song sinh không khớp nhau
- **Vị trí:** FR-012 mục 4 E2 ghi (BR-005, BR-008); FR-013 mục 4 E2 ghi (BR-008).
- **Đề xuất:** Thống nhất một bộ tag cho cùng một điều kiện chặn, ví dụ BR-005 và BR-008 cho cả hai.

Đã kiểm tra và thấy khớp:
- Ngưỡng 3.000.000đ / 3.000.001đ giống nhau ở FR-012, FR-013 và BR-007.
- Giới hạn 500 ký tự giống nhau ở FR-002 (ghi chú), FR-013 (lý do từ chối) và BR-035.
- Năm thông báo E1–E5 giống hệt nhau giữa FR-012 và FR-013.
- Thứ tự ưu tiên E3 > E2 > E4 > E1 giống nhau.
- Danh sách lý do (Hàng lỗi, Sai mô tả, Giao thiếu, Khác) khớp với BR-031.
- Hạn 7 ngày (ngày 0, 23:59, ngày giao mới nhất) khớp với BR-017 và BR-053.

---

## 3. Trùng lặp

Không có hai FR đã viết nào mô tả cùng một hành vi. FR-020 và FR-022 đã được gộp đúng vào FR-021.

- **G-1 [Gợi ý]** FR-012 và FR-013 chép lại cùng một khối điều kiện chặn (E1–E5, mục 6, thứ tự ưu tiên). FR-014 và FR-015 sẽ cần một khối tương tự. Nên định nghĩa khối này một lần, ở backlog hoặc trong một BR mới về điều kiện chặn thao tác quyết định, rồi để các FR tham chiếu, tránh mỗi FR trôi đi một kiểu (C-09 là ví dụ đầu tiên).
- **G-2 [Gợi ý, theo dõi khi viết]**
  - BR-007 và BR-012 được gán cho cả FR-001 và FR-012. Khi viết FR-001, chỉ nên giữ phần tính số tiền, còn việc định tuyến đơn lớn và cấm sửa số tiền để ở FR-012/014.
  - `FR-008.rules` gần như bao trọn `FR-002.rules`. Khi viết FR-008 nên tham chiếu FR-002 thay vì chép lại.
  - Ranh giới FR-002/FR-005 đã có ở OQ-R1.

---

## 4. Thuật ngữ

### C-01 [Vừa] Glossary thiếu hai trạng thái mà cả ba FR đang dùng
- **Vị trí:** glossary dòng 12 ghi `Mới → Đang xử lý → Đã duyệt / Từ chối → Đã hoàn tiền`. Trong khi đó BR-022 và BR-023 (FR-002 mục 5, FR-012 mục 4 A1/E2, FR-013 E2 và YC-213) dùng thêm "Chờ quản lý duyệt" và "Đã hủy".
- **Ảnh hưởng:** FR-012, FR-013 (và FR-007, FR-014, FR-015, FR-016 sau này). Agent viết FR mới hoặc exporter đọc glossary sẽ thấy một vòng đời sai.
- **Đề xuất:** Cập nhật glossary theo BR-022/BR-023. Không sửa ticket.

### C-04 [Nhẹ] "Số tiền hoàn" và "số tiền xin hoàn" cùng chỉ một khái niệm
- **Vị trí:** FR-002 (mục 2, mục 6, Then) và FR-012 (mục 2, 3, 6) dùng "số tiền hoàn". BR-007, FR-012 mục 1 và mục 3, FR-013 (mục 8) dùng "số tiền xin hoàn".
- **Vấn đề:** Theo BR-012 thì số tiền không bị sửa, nên hai từ cùng một giá trị. Tuy vậy cách gọi khác nhau dễ làm người đọc hiểu là có hai số (xin và được duyệt).
- **Đề xuất:** Thêm "Số tiền hoàn" vào glossary (định nghĩa theo BR-011/BR-041, "Không dùng: số tiền xin hoàn"), rồi chuẩn hóa ở lần chỉnh sửa ticket kế tiếp.

### C-05 [Nhẹ] Cùng một hành động được gọi bằng nhiều tên
- **Vị trí:** BR-004 và BR-046 dùng "duyệt"; BR-008 dùng "đồng ý"; BR-009, FR-012 và FR-013 dùng "Chấp thuận"; trạng thái là "Đã duyệt". Đây là gốc của C-03.
- **Đề xuất:** Glossary ghi rõ: hành động là "Chấp thuận" / "Từ chối"; trạng thái là "Đã duyệt" / "Từ chối"; tránh dùng "đồng ý".

### C-06 [Nhẹ] Vai trò "Trưởng CSKH" chưa có trong glossary
- **Vị trí:** cột Chủ sở hữu ở mục 11 của cả ba FR ghi "Lan Nguyen (Trưởng CSKH)". A-011 và backlog `open_items` Q-011 hiểu "Trưởng CSKH" là "Quản lý CSKH". Glossary chỉ cấm "trưởng nhóm".
- **Vấn đề:** Trong ticket, "Trưởng CSKH" là chức danh của stakeholder (S-001..S-012), không phải actor, nên không sai. Nhưng nếu Q-011 được xác nhận thì "Trưởng CSKH" sẽ thành tên thứ ba của ACT-03.
- **Đề xuất:** Khi trả lời Q-011, thêm "Trưởng CSKH" vào cột "Không dùng" (nếu là cùng vai trò) hoặc tạo một actor riêng.

### C-07 [Nhẹ] Định dạng ngày không thống nhất
- **Vị trí:** FR-002 dùng `2026-03-01`; FR-012 và FR-013 dùng `01/12/2026`.
- **Đề xuất:** Thống nhất một định dạng ngày trong scenario, nên ghi vào fr-standard.

---

## 5. Trạng thái (vòng đời)

| Trạng thái | FR tạo ra | FR tiêu thụ | Kết luận |
|-----------|-----------|-------------|----------|
| Mới | FR-002 (và FR-008, FR-009 chưa viết) | FR-011 (nhận xử lý), FR-007 (hủy); FR-012/013 E4 chặn | OK |
| Đang xử lý | FR-011 | FR-012, FR-013 | OK |
| Chờ quản lý duyệt | FR-012 A1 | FR-014, FR-015, FR-016; FR-012/013 E2 chặn | OK |
| Đã duyệt | FR-012 (và FR-014) | FR-017, FR-018; FR-019 giữ trạng thái khi trả tiền lỗi (BR-015) | OK |
| Từ chối | FR-013 (và FR-015) | Trạng thái cuối (BR-023); FR-002 E3 chặn gửi lại | OK |
| Đã hủy | FR-007 | Trạng thái cuối; FR-002 E3 chặn gửi lại | Xem C-08 |
| Đã hoàn tiền | FR-017, FR-018 | Trạng thái cuối | OK |

Không có trạng thái mồ côi.

### C-08 [Nhẹ] FR-012 và FR-013 chưa xử lý trạng thái "Đã hủy"
- **Vị trí:** FR-012 mục 4 E3 và FR-013 mục 4 E3 định nghĩa "đã có quyết định" gồm Đã duyệt, Từ chối, Đã hoàn tiền, nhưng không có Đã hủy. Cả hai FR đều để OPEN #9.
- **Vấn đề:** Có thể xảy ra tranh chấp thời điểm: CSKH đang mở yêu cầu "Mới" thì khách hủy (BR-020), sau đó CSKH thao tác. Với trạng thái cuối này, chưa có thông báo nào được định nghĩa. Hai FR vẫn nhất quán với nhau, nhưng vòng đời còn hở.
- **Đề xuất:** Gom OPEN #9 của hai FR thành một câu hỏi chung. Sau khi có đáp án, thêm "Đã hủy" vào E3 hoặc tạo một điều kiện chặn riêng, áp dụng cho cả FR-011, FR-014 và FR-015.

---

## 6. Phân quyền

Các vai trò xuất hiện trong FR là Khách hàng, CSKH, Quản lý CSKH và Hệ thống. Tất cả đều có trong `actors` (ACT-01..04). "Người dùng chưa đăng nhập" (FR-002 E1) chỉ là trường hợp ngoại lệ, không phải vai trò. "Kế toán/Tài chính" (FR-002 #12) là chủ sở hữu câu hỏi, không phải actor. Không có lỗi.

Đã kiểm tra:
- Mục 7 của FR-012 và FR-013 nhất quán: chỉ CSKH đã nhận xử lý mới được thao tác; quyết định của Quản lý CSKH thuộc FR-014/015.
- ACT-03 vẫn dựa trên giả định AS-01 (confidence low). Câu hỏi Quản lý CSKH có được làm bước của CSKH hay không (FR-012 #8, FR-013 #10) là cùng một câu hỏi và đã được review đề nghị gom.

---

## 7. Truy vết (model và backlog)

### C-10 [Nhẹ] FR-002 khai báo nguồn nhiều hơn backlog; model.yaml chưa đồng bộ với backlog
- **FR-002 front-matter** có thêm S-003, S-010 và A-010, không có trong `backlog.yaml FR-002.sources`. Các nguồn này đều hợp lệ (bối cảnh, NFR, ngoài phạm vi). Nhưng `export/traceability.csv` sẽ khác đi tùy việc exporter lấy nguồn từ đâu. FR-012 và FR-013 khớp backlog. **Đề xuất:** decomposer bổ sung ba nguồn này vào backlog.
- **model.yaml** chỉ có BR-001..BR-006. Trong đó:
  - BR-003 và BR-005 cùng ID nhưng khác văn bản với backlog (backlog thêm "trừ BR-032" và "Quản lý CSKH (định nghĩa tại BR-007)").
  - BR-005 vẫn `vague: true`, dù BR-007 đã định nghĩa ngưỡng.
  - BR-007..BR-053 chỉ có trong backlog.

  Đây không phải lỗi của ticket. **Đề xuất:** ghi rõ trong model.yaml rằng danh mục BR có hiệu lực là `backlog.yaml business_rules`, hoặc đồng bộ lại. Không đổi ID (quy tắc 5).

- **G-3 [Gợi ý]** `FR-012.depends_on` chỉ có FR-011, trong khi FR-012 dùng số tiền do FR-001 tính. Phụ thuộc này vẫn có qua chuỗi FR-011 → FR-010 → FR-002 → FR-001 nên không sai, nhưng có thể ghi trực tiếp cho rõ.
