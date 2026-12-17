# Open Questions — refund-case1

> **LƯU Ý QUAN TRỌNG:** `answers.md` của run này là **GIẢ ĐỊNH ĐỂ TEST PIPELINE**. Các A-xxx được dùng trong ticket không phải quyết định nghiệp vụ đã được stakeholder xác nhận. **Không nhập các ticket của run này vào dự án thật.**

Phạm vi: FR-002, FR-012, FR-013 (3 ticket đã xuất trong `jira.csv`).
Nguồn gom: mục 11 của từng FR (nguyên văn), các thẻ `[ASSUMPTION]` trong thân ticket (đều trỏ về mục 11), `review.md` (OQ-R1..R6), `consistency.md` (C-01..C-03).

Chủ sở hữu ghi trong mục 11 của cả ba ticket: **Lan Nguyen (Trưởng CSKH)**, trừ dòng "Kế toán/Tài chính" của FR-002 #12.

---

## A. FR-002 — mục 11

| # | Loại | Nội dung | Chủ sở hữu |
|---|------|----------|------------|
| 1 | [ASSUMPTION] | Nội dung nguyên văn của thông báo thành công và mọi thông báo lỗi ở mục 3, 4, 6, 8 | Lan Nguyen (Trưởng CSKH) |
| 2 | [ASSUMPTION] | Tên nút "Yêu cầu hoàn tiền" và "Gửi" | Lan Nguyen (Trưởng CSKH) |
| 3 | [ASSUMPTION] | Khách chỉ gửi được yêu cầu cho đơn thuộc tài khoản của mình | Lan Nguyen (Trưởng CSKH) |
| 4 | [ASSUMPTION] | Số tiền hoàn được hiển thị cho khách trên biểu mẫu trước khi gửi | Lan Nguyen (Trưởng CSKH) |
| 5 | [ASSUMPTION] | Rời biểu mẫu không gửi thì không tạo yêu cầu (không lưu nháp) | Lan Nguyen (Trưởng CSKH) |
| 6 | [ASSUMPTION] | Khi đơn không còn đủ điều kiện lúc bấm "Gửi", FR-002 hiển thị một thông báo chung; lý do cụ thể do FR-005 quy định, cần đối chiếu khi viết FR-005 | Lan Nguyen (Trưởng CSKH) |
| 7 | [ASSUMPTION] | Khi đơn vừa không còn đủ điều kiện vừa đã có yêu cầu, chỉ hiển thị thông báo đã có yêu cầu | Lan Nguyen (Trưởng CSKH) |
| 8 | [ASSUMPTION] | Khi dữ liệu bị lỗi, hệ thống giữ nguyên dữ liệu khách đã nhập | Lan Nguyen (Trưởng CSKH) |
| 9 | [ASSUMPTION] | Khi hệ thống không ghi nhận được yêu cầu, khách được báo gửi lại và không còn yêu cầu dở dang | Lan Nguyen (Trưởng CSKH) |
| 10 | [ASSUMPTION] | Phải chọn ít nhất 1 sản phẩm; số lượng từ 1 đến số lượng đã mua | Lan Nguyen (Trưởng CSKH) |
| 11 | [ASSUMPTION] | Ghi chú bắt buộc mà chỉ gồm khoảng trắng được coi là chưa nhập | Lan Nguyen (Trưởng CSKH) |
| 12 | [OPEN] | Đơn thanh toán khi nhận hàng được coi là "đã thanh toán" từ thời điểm nào | Kế toán/Tài chính |
| 13 | [OPEN] | Chỉ tiêu có số đo cho thời gian hiển thị biểu mẫu, thời gian gửi yêu cầu và mức độ sẵn sàng | Lan Nguyen (Trưởng CSKH) |
| 14 | [OPEN] | Cách xử lý thời điểm gửi trong khoảng từ sau 23:59:00 đến trước 00:00 của ngày thứ 7 | Lan Nguyen (Trưởng CSKH) |
| 15 | [OPEN] | Đơn hàng đã hoàn một phần hoặc đã đổi trả ngoài hệ thống (không có yêu cầu trong hệ thống) có được gửi yêu cầu không | Lan Nguyen (Trưởng CSKH) |

---

## B. FR-012 — mục 11

| # | Loại | Nội dung | Chủ sở hữu |
|---|------|----------|------------|
| 1 | [OPEN] | (Ghi chú chung) answers.md của run này là GIẢ ĐỊNH ĐỂ TEST PIPELINE, không phải quyết định nghiệp vụ; mọi chi tiết dẫn nguồn A-xxx chưa được stakeholder xác nhận, không đưa ticket vào dự án thật | Lan Nguyen (Trưởng CSKH) |
| 2 | [ASSUMPTION] | Nội dung bốn thông báo dùng chung: CSKH khác đang xử lý (E1), đang chờ quản lý duyệt (E2), đã có quyết định (E3), chưa nhận xử lý (E4) | Lan Nguyen (Trưởng CSKH) |
| 3 | [ASSUMPTION] | Thao tác "Chấp thuận" vẫn chọn được khi yêu cầu không còn hợp lệ (người khác nhận, chưa nhận, đang chờ quản lý, đã có quyết định) và hệ thống chặn tại lúc chọn | Lan Nguyen (Trưởng CSKH) |
| 4 | [ASSUMPTION] | Khi nhiều điều kiện chặn cùng đúng, thứ tự ưu tiên thông báo là: đã có quyết định, đang chờ quản lý duyệt, chưa nhận xử lý, CSKH khác đang xử lý | Lan Nguyen (Trưởng CSKH) |
| 5 | [ASSUMPTION] | Cách xử lý và nội dung thông báo khi không lưu được quyết định (E5) | Lan Nguyen (Trưởng CSKH) |
| 6 | [OPEN] | BR-046 yêu cầu lưu lý do, nhưng chưa nguồn nào nêu CSKH có phải nhập lý do khi chấp thuận; ticket này không có ô lý do chấp thuận | Lan Nguyen (Trưởng CSKH) |
| 7 | [OPEN] | Chỉ tiêu thời gian phản hồi và tải đồng thời của thao tác chấp thuận | Lan Nguyen (Trưởng CSKH) |
| 8 | [OPEN] | Quản lý CSKH có được làm bước xem trước của CSKH không; nếu có, với đơn lớn một người có được duyệt cả hai bước không | Lan Nguyen (Trưởng CSKH) |
| 9 | [OPEN] | Thông báo khi CSKH chọn "Chấp thuận" trên yêu cầu đã "Đã hủy" chưa được xác định | Lan Nguyen (Trưởng CSKH) |

---

## C. FR-013 — mục 11

| # | Loại | Nội dung | Chủ sở hữu |
|---|------|----------|------------|
| 1 | [OPEN] | (Ghi chú chung) answers.md của run này là GIẢ ĐỊNH ĐỂ TEST PIPELINE, không phải quyết định nghiệp vụ; mọi chi tiết dẫn nguồn A-xxx chưa được stakeholder xác nhận, không đưa ticket vào dự án thật | Lan Nguyen (Trưởng CSKH) |
| 2 | [ASSUMPTION] | Nội dung bốn thông báo dùng chung với FR-012: CSKH khác đang xử lý (E1), đang chờ quản lý duyệt (E2), đã có quyết định (E3), chưa nhận xử lý (E4) | Lan Nguyen (Trưởng CSKH) |
| 3 | [ASSUMPTION] | Thao tác "Từ chối" vẫn chọn được khi yêu cầu không còn hợp lệ; hệ thống chặn khi chọn và khi xác nhận | Lan Nguyen (Trưởng CSKH) |
| 4 | [ASSUMPTION] | Thứ tự ưu tiên thông báo (giống FR-012): đã có quyết định, đang chờ quản lý duyệt, chưa nhận xử lý, CSKH khác đang xử lý; điều kiện chặn được xét trước việc kiểm tra lý do | Lan Nguyen (Trưởng CSKH) |
| 5 | [ASSUMPTION] | Lý do chỉ gồm khoảng trắng được coi là để trống; nội dung thông báo lỗi của ô lý do (E6, E7) | Lan Nguyen (Trưởng CSKH) |
| 6 | [ASSUMPTION] | CSKH được bỏ thao tác trước khi xác nhận (A2); thao tác thất bại không tạo bản ghi từ chối | Lan Nguyen (Trưởng CSKH) |
| 7 | [ASSUMPTION] | Cách xử lý khi không lưu được quyết định (E5): thông báo giống FR-012, giữ lại lý do đã nhập | Lan Nguyen (Trưởng CSKH) |
| 8 | [OPEN] | Chỉ tiêu thời gian phản hồi và tải đồng thời của thao tác từ chối | Lan Nguyen (Trưởng CSKH) |
| 9 | [OPEN] | Thông báo khi CSKH chọn "Từ chối" trên yêu cầu đã "Đã hủy" chưa được xác định | Lan Nguyen (Trưởng CSKH) |
| 10 | [OPEN] | Quản lý CSKH có được làm bước xem trước của CSKH (nhận xử lý và từ chối) hay không | Lan Nguyen (Trưởng CSKH) |

---

## D. Từ review.md (OQ-R1..R6, vòng 2)

| # | Ticket | Nội dung | Gốc | Người xử lý đề xuất |
|---|--------|----------|-----|---------------------|
| OQ-R1 | FR-002, FR-005 | Khi khách bấm "Gửi" và đơn không còn đủ điều kiện, khách thấy thông báo chung hay lý do cụ thể kèm ngày hết hạn như A-022? Nếu là lý do cụ thể, cần một bộ thông báo dùng chung cho FR-002 và FR-005. | BACKLOG-7 | Lan Nguyen (Trưởng CSKH) + decomposer |
| OQ-R2 | FR-012, FR-013 | Chuyển bước kiểm tra BR-009 từ Given sang Then (sửa nhỏ). | Critic vòng 2 | fr-writer / người duyệt ticket |
| OQ-R3 | FR-002 | Bổ sung scenario hết phiên đăng nhập tại bước 8; làm rõ người chưa đăng nhập đến được chức năng bằng cách nào. | Critic vòng 2 | Lan Nguyen (Trưởng CSKH) |
| OQ-R4 | FR-012, FR-013 | Bổ sung scenario thứ tự ưu tiên thông báo (FR-012) và scenario xét điều kiện chặn trước kiểm tra lý do (FR-013); sửa tag BR-052 ở FR-013 bước 6. | Critic vòng 2 | fr-writer |
| OQ-R5 | FR-002, FR-012, FR-013 | "Lý do" trong BR-046 với thao tác tạo và chấp thuận là gì: lý do hoàn tiền, lý do thao tác, hay để trống? | FR-012 mục 11 #6, FR-002 | Lan Nguyen (Trưởng CSKH) |
| OQ-R6 | FR-012, FR-021 | Việc chuyển sang "Chờ quản lý duyệt" có kích hoạt thông báo cho khách không? | Gợi ý còn từ vòng 1 | Lan Nguyen (Trưởng CSKH) |

---

## E. Từ consistency.md (lỗi vừa C-01..C-03)

| # | Ticket | Nội dung | Gốc | Người xử lý đề xuất |
|---|--------|----------|-----|---------------------|
| C-01 | FR-002, FR-012, FR-013 (và FR-007, FR-014, FR-015, FR-016 sau này) | Glossary chưa có "Chờ quản lý duyệt" và "Đã hủy" trong vòng đời yêu cầu, dù BR-022/BR-023 và ba FR đang dùng. Đề xuất cập nhật glossary, không sửa ticket. | consistency.md C-01 | Người duyệt glossary / decomposer (consistency.md không ghi chủ sở hữu) |
| C-02 | FR-012 | FR-012 không gán BR-023 và không có hậu điều kiện/Then về việc khách thấy trạng thái "Đã duyệt" hoặc "Chờ quản lý duyệt", trong khi FR-013 có. Cần quyết định có cho khách thấy "Chờ quản lý duyệt" không (nếu không, sửa BR-023). | consistency.md C-02 | Decomposer; Lan Nguyen (Trưởng CSKH) quyết định nội dung (đề xuất) |
| C-03 | FR-012 | Lịch sử ghi cùng kết quả "Chấp thuận" cho hai chuyển trạng thái khác nhau ("Đang xử lý → Đã duyệt" và "Đang xử lý → Chờ quản lý duyệt"). Cần ghi thêm trạng thái sau vào bản ghi lịch sử và chuẩn hóa từ vựng sự kiện của BR-046. | consistency.md C-03 | Decomposer; Lan Nguyen (Trưởng CSKH) xác nhận (đề xuất) |

---

## Tổng kết

- FR-002: 11 [ASSUMPTION], 4 [OPEN] (mục 11 #1–#15).
- FR-012: 4 [ASSUMPTION], 4 [OPEN] (mục 11 #2–#9), kèm 1 ghi chú chung ở #1.
- FR-013: 6 [ASSUMPTION], 3 [OPEN] (mục 11 #2–#10), kèm 1 ghi chú chung ở #1.
- Tổng: **21 [ASSUMPTION]**, **11 [OPEN]** trong mục 11; cộng 6 mục OQ-R, 3 mục C-01..C-03.
- Chưa đưa vào file này: lỗi nhẹ và gợi ý của `consistency.md` (C-04..C-10, G-1..G-3) và gợi ý của `review.md`, vì yêu cầu chỉ gồm assumption và mục 11.
