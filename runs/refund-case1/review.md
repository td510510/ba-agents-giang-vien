# Review — refund-case1

Vòng review: 2/2 (vòng cuối). Phạm vi: FR-002, FR-012, FR-013, đã viết lại theo backlog.yaml mới. Các FR khác chưa viết, không tính là lỗi.
Lưu ý: answers.md là giả định để test, việc dùng A-xxx không bị tính là lỗi. Chỉ chấm việc ticket bám đúng A-xxx hay không.
Bản vòng 1 được lưu tại `review.round1.md`.

Kiểm tra tất định (`python D:/Study/Teach/agents/scripts/validate_fr.py D:/Study/Teach/agents/runs/refund-case1`):
```
OK — tất cả ticket đạt kiểm tra tất định.
```

## Tổng quan
| FR | Điểm /16 | Rõ ràng | Đầy đủ | Nhất quán | Kiểm thử | Truy vết | Trung thực | Đúng tầng | INVEST | Kết luận |
|----|----------|---------|--------|-----------|----------|----------|------------|-----------|--------|----------|
| FR-002 | 15/16 (94%) | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | PASS |
| FR-012 | 15/16 (94%) | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | PASS |
| FR-013 | 15/16 (94%) | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | PASS |

Kết quả: 3 PASS / 0 REVISE (vòng 1: 0 PASS / 3 REVISE). Không ticket nào có lỗi nghiêm trọng:
- Không thấy chi tiết bịa. Mọi suy diễn đều có [ASSUMPTION] hoặc nằm trong mục 11.
- Không có ngưỡng nào lệch answers. Đã đối chiếu 3.000.000đ/3.000.001đ (A-001), 500 ký tự (A-024), hạn 7 ngày với ngày giao là ngày 0 và hết hạn 23:59 (A-007), ngày giao mới nhất (A-028).
- Mọi BR trong mục 5 đều có ít nhất một scenario.
- Không có tên bảng, API hay framework.

Ngày trong scenario đã kiểm tra:
- Giao 2026-03-01 thì hạn cuối là 23:59 ngày 2026-03-08.
- Ngày giao cập nhật thành 2026-03-03 thì ngày 2026-03-10 còn hạn. Nếu tính theo ngày giao cũ thì đơn đã quá hạn, nên scenario phân biệt được hai cách tính.
- Giao 01/12/2026, gửi 08/12/2026 là đúng hạn; duyệt ngày 10/12/2026 là sau hạn.

Vì đây là vòng cuối, mọi lỗi còn lại bên dưới được chuyển thành Open Question cho người xử lý (mục "Open Question chuyển cho người xử lý" ở cuối file). Writer không phải sửa thêm vòng nữa.

---

## So sánh với vòng 1

### Lỗi backlog (BACKLOG-1..6)
| Mã | Vòng 1 | Vòng 2 | Bằng chứng |
|----|--------|--------|-----------|
| BACKLOG-1 (gộp FR) | Lỗi | ĐÃ HẾT | FR-003/004/014/015 đã tách riêng. FR-012 và FR-013 mỗi ticket chỉ còn một actor (CSKH) và một cấp duyệt. |
| BACKLOG-2 (BR-025/026 ở FR-012/013) | Lỗi | ĐÃ HẾT | BR-025/026/027 chỉ còn ở FR-016 (backlog.yaml dòng 168). |
| BACKLOG-3 (Trưởng CSKH / Quản lý CSKH) | Lỗi | ĐÃ HẾT | BR-027 có nhãn [ASSUMPTION], `open_items` có Q-011. |
| BACKLOG-4 (BR-018 vế sau) | Lỗi | ĐÃ HẾT | BR-018 đã gán cho FR-012 và FR-013, mỗi ticket có một scenario duyệt sau hạn. |
| BACKLOG-5 (ranh giới FR-002/FR-005) | Lỗi | ĐÃ HẾT phần ranh giới, nhưng PHÁT SINH BACKLOG-7 | Comment ranh giới có ở dòng 56. |
| BACKLOG-6 (BR-040/046/024) | Lỗi | ĐÃ HẾT | BR-040 và BR-046 có trong FR-012/013. BR-046 có trong FR-002. BR-024 chuyển sang FR-017/018. BR-007 có trong FR-013. |

### FR-002
| Lỗi vòng 1 | Vòng 2 |
|-----------|--------|
| Outline BR-016 thiếu ngày giao/thời điểm gửi | ĐÃ HẾT: có ngày giao 2026-03-01, gửi 2026-03-03, chưa có yêu cầu |
| Validate ở mục 6, E5 và E6 không có scenario | ĐÃ HẾT: có outline sản phẩm/số lượng (0, 3), scenario chưa chọn lý do có giữ dữ liệu, scenario hệ thống không ghi nhận được. Phần tài khoản ngân hàng đã chuyển sang FR-004 |
| BR-051 thiếu trường hợp bấm hai lần trên cùng thiết bị | ĐÃ HẾT |
| Thứ tự ưu tiên khi nhiều điều kiện cùng sai | ĐÃ HẾT: E3 ưu tiên hơn E2 [ASSUMPTION #7], có scenario DH-109 |
| DH-101/DH-102 (thanh toán khi nhận hàng) khẳng định "đã thanh toán" | ĐÃ HẾT: scenario dùng thanh toán trực tuyến, phần thanh toán khi nhận hàng để ở Open #12 |
| BR-046 có ở mục 12 nhưng thiếu ở mục 5 | ĐÃ HẾT: mục 5 có BR-046, happy scenario kiểm tra lịch sử |
| Front-matter thiếu nguồn, tiêu đề lệch backlog | ĐÃ HẾT |
| Gợi ý: BR-022/BR-035 bị sửa văn bản | ĐÃ HẾT: giữ nguyên văn, phần giới hạn phạm vi ghi ngoài |
| Gợi ý: mốc 23:59 | ĐÃ HẾT: dùng 23:59:00, khoảng 23:59:00–23:59:59 để ở Open #14 |

### FR-012
| Lỗi vòng 1 | Vòng 2 |
|-----------|--------|
| Gherkin giả BR-025/BR-026 | ĐÃ HẾT: đã bỏ, chỉ còn tham chiếu FR-016 |
| BR-009 không có bước Then | CÒN (một phần): đã có câu kiểm tra nhưng đặt trong Given, vẫn chưa có Then |
| BR-027 "Quản lý CSKH" không gắn nhãn | ĐÃ HẾT: BR-027 đã bỏ khỏi FR-012 |
| Thông báo "Vui lòng chọn Chấp thuận hoặc Từ chối" không bao giờ xuất hiện | ĐÃ HẾT |
| Thông báo lệch với FR-013 | ĐÃ HẾT: bốn thông báo E1–E4 và E5 giống hệt nhau, thứ tự ưu tiên giống nhau |
| INVEST (gộp FR-014) | ĐÃ HẾT |
| Gợi ý: hậu điều kiện A1 chưa phải "kết quả duyệt" theo BR-030 | CÒN (gợi ý) |
| Gợi ý: lặp nội dung lưu 5 năm | ĐÃ HẾT |

### FR-013
| Lỗi vòng 1 | Vòng 2 |
|-----------|--------|
| Gherkin giả BR-025/BR-026, nhãn @boundary sai | ĐÃ HẾT |
| Scenario ngưỡng không phân biệt được | ĐÃ HẾT: outline 3.000.000đ / 3.000.001đ, cả hai đều "Từ chối" và không chuyển quản lý |
| Then "lý do được chuyển cho chức năng thông báo" | ĐÃ HẾT: thay bằng tham chiếu FR-021 ngoài Gherkin |
| E4 thiếu nhánh "Chờ quản lý duyệt" và "Mới" | ĐÃ HẾT: có YC-210, YC-212, outline YC-213 |
| Front-matter thiếu nguồn, thông báo lệch FR-012 | ĐÃ HẾT |
| INVEST (gộp FR-015) | ĐÃ HẾT |
| (mới) Câu kiểm tra BR-009 | MỚI PHÁT SINH (thụt lùi): vòng 1 đặt ở Then, vòng 2 chuyển lên Given |

---

## Lỗi bắt nguồn từ backlog
- **[BACKLOG-7][NHẤT QUÁN với A-022] (mới)** Comment ranh giới ở backlog dòng 56 giao việc hiển thị lý do cụ thể (BR-049) cho FR-005. Vì vậy FR-002 E2 gộp ba trường hợp (quá hạn, không ở "Đã giao", chưa thanh toán) vào một thông báo chung "đơn hàng không còn đủ điều kiện hoàn tiền". A-022 lại nói khách **luôn** thấy lý do cụ thể, và với trường hợp quá hạn phải kèm ngày hết hạn. Khi khách bấm "Gửi" ở FR-002 và bị chặn, khách không thấy lý do cụ thể. Ticket đã gắn [ASSUMPTION] #6 nên không bị tính là bịa, nhưng vẫn lệch đáp án. Rubric gọi đây là lỗi "mọi ngoại lệ đều gộp thành một". Đề xuất: backlog quy định một bộ thông báo lý do dùng chung cho FR-002 (bước 8) và FR-005 (khi mở trang), rồi FR-002 tách E2 thành E2a quá hạn (kèm ngày hết hạn) và E2b chưa giao hoặc chưa thanh toán.

## FR-002 — PASS (15/16)
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- **[NHẤT QUÁN][BACKLOG-7]** Mục 4 E2 và outline "Đơn không còn đủ trạng thái hoặc thanh toán lúc gửi": thông báo chung, không có lý do cụ thể và không có ngày hết hạn, trái với A-022. Xem BACKLOG-7.
### Lỗi nhẹ
- **[ĐẦY ĐỦ]** E1 áp dụng "tại bước 1 hoặc 8", nhưng chỉ có scenario cho bước 1 (chưa đăng nhập). Chưa có scenario cho trường hợp khách hết phiên đăng nhập trong lúc đang điền biểu mẫu rồi bấm "Gửi".
- **[RÕ RÀNG]** Scenario "Chưa đăng nhập": người dùng chưa đăng nhập "mở chức năng yêu cầu hoàn tiền của đơn DH-107". Trong khi đó, theo giả định #3, chỉ chủ đơn đã đăng nhập mới xem được đơn. Ticket chưa nói người chưa đăng nhập đến được nút này bằng cách nào (ví dụ qua link trực tiếp).
### Gợi ý
- Scenario "Yêu cầu gửi đúng hạn vẫn còn hiệu lực sau khi hết hạn" (DH-104) chỉ kiểm tra yêu cầu không bị hủy sau hạn. Vế "vẫn được xử lý" của BR-018 nay đã được kiểm thử ở FR-012 và FR-013. Có thể giữ lại làm kiểm tra phủ định, nhưng nên đổi tên scenario cho đúng ý.
- Outline BR-016 đưa đơn từ "Đã giao" về "Đang giao" hoặc "chưa thanh toán" trong lúc khách đang mở biểu mẫu. Dữ liệu này hiếm gặp trong thực tế, nên cần xác nhận với đội đơn hàng là trạng thái có thể đổi ngược như vậy. Nếu không thể, chỉ giữ dòng quá hạn.
- Happy scenario ghi lịch sử "với lý do 'Giao thiếu'". BR-046 nói "lý do" nhưng không rõ đó là lý do hoàn tiền hay lý do của thao tác. Câu hỏi này giống Open #6 của FR-012, nên gom làm một câu hỏi chung.

## FR-012 — PASS (15/16)
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- **[KIỂM THỬ] (còn từ vòng 1)** Happy scenario (YC-101) kiểm tra BR-009 ("đúng hai lựa chọn... không có Yêu cầu bổ sung thông tin") trong bước `And` thuộc **Given**. Given là bước dựng dữ liệu, không phải bước kiểm chứng, nên công cụ tự động và tester sẽ không coi đây là điều kiện đạt hay không đạt. Cần chuyển thành bước Then, hoặc viết scenario riêng: "When Hoa mở YC-101 / Then chỉ có 'Chấp thuận', 'Từ chối'".
### Lỗi nhẹ
- **[KIỂM THỬ]** Thứ tự ưu tiên thông báo E3 > E2 > E4 > E1 [ASSUMPTION #4] không có scenario nào trong FR-012. FR-013 đã có outline YC-213 cho trường hợp CSKH khác thao tác trên yêu cầu "Chờ quản lý duyệt", nên FR-012 cần một scenario tương tự.
### Gợi ý
- (còn từ vòng 1) Hậu điều kiện đơn lớn nên ghi rõ: việc chuyển sang "Chờ quản lý duyệt" chưa phải "kết quả duyệt" theo BR-030 và chưa kích hoạt thông báo kết quả cho khách (FR-021). Nếu không chắc thì đưa vào mục 11.
- Open #9 (yêu cầu "Đã hủy") và Open #8 (Quản lý CSKH làm bước của CSKH) trùng với Open #9 và #10 của FR-013, nên gom thành một câu hỏi chung.

## FR-013 — PASS (15/16)
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- **[KIỂM THỬ] (mới, thụt lùi so với vòng 1)** Happy scenario (YC-201) kiểm tra BR-009 trong bước Given. Ở vòng 1, câu này nằm trong Then. Cần chuyển lại sang Then, giống cách sửa ở FR-012.
### Lỗi nhẹ
- **[RÕ RÀNG]** Mục 3 bước 6 ghi "Hạn gửi yêu cầu không được xét lại (BR-018, BR-052)". BR-052 không liên quan đến hạn gửi; ở bước 6 nó liên quan đến việc kiểm tra lại trạng thái. Cần tách tag BR-052 về vế "kiểm tra lại trạng thái".
- **[KIỂM THỬ]** Giả định "điều kiện chặn được xét trước việc kiểm tra lý do" (#4) chưa có scenario. Ví dụ: CSKH Nam xác nhận từ chối với lý do để trống trên yêu cầu do Hoa nhận thì phải hiện E1, không hiện E6.
### Gợi ý
- Mục 7 nhắc lại quyền xem lịch sử (A-020), vốn thuộc FR-023. Nên chỉ để tham chiếu.
- Outline ngưỡng có dòng 3.000.000đ ít giá trị kiểm thử, vì cả hai phía ngưỡng cho cùng kết quả. Dòng 3.000.001đ mới là dòng quyết định, nên có thể giữ dòng 3.000.000đ làm kiểm tra hồi quy.

---

## Open Question chuyển cho người xử lý (sau vòng 2)
| # | Ticket | Nội dung | Gốc | Người xử lý đề xuất |
|---|--------|----------|-----|---------------------|
| OQ-R1 | FR-002, FR-005 | Khi khách bấm "Gửi" và đơn không còn đủ điều kiện, khách thấy thông báo chung hay lý do cụ thể kèm ngày hết hạn như A-022? Nếu là lý do cụ thể, cần quy định một bộ thông báo dùng chung cho FR-002 và FR-005. | BACKLOG-7 | Lan Nguyen (Trưởng CSKH) + decomposer |
| OQ-R2 | FR-012, FR-013 | Chuyển bước kiểm tra BR-009 từ Given sang Then (sửa nhỏ, có thể sửa khi chỉnh sửa ticket sau này mà không cần thêm vòng review). | Critic vòng 2 | fr-writer / người duyệt ticket |
| OQ-R3 | FR-002 | Bổ sung scenario hết phiên đăng nhập tại bước 8, và làm rõ người chưa đăng nhập đến được chức năng bằng cách nào. | Critic vòng 2 | Lan Nguyen (Trưởng CSKH) |
| OQ-R4 | FR-012, FR-013 | Bổ sung scenario cho thứ tự ưu tiên thông báo (FR-012), và cho việc xét điều kiện chặn trước khi kiểm tra lý do (FR-013). Sửa tag BR-052 ở FR-013 bước 6. | Critic vòng 2 | fr-writer |
| OQ-R5 | FR-002, FR-012, FR-013 | "Lý do" trong BR-046 với thao tác tạo và chấp thuận là gì: lý do hoàn tiền, lý do thao tác, hay để trống? | FR-012 Open #6, FR-002 | Lan Nguyen (Trưởng CSKH) |
| OQ-R6 | FR-012, FR-021 | Việc chuyển sang "Chờ quản lý duyệt" có kích hoạt thông báo cho khách không? | Gợi ý còn từ vòng 1 | Lan Nguyen (Trưởng CSKH) |
