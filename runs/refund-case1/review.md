# Review — refund-case1

Lần chấm: chấm lại độc lập sau BA review (validator đã nâng cấp). Phạm vi: FR-002, FR-012, FR-013. Các FR khác cố ý chưa viết, không tính lỗi.
Số vòng review của ba ticket đã đủ 2/2. Lỗi còn lại không trả về writer mà chuyển thành Open Question (cuối file).
Lưu ý: answers.md là giả định để test. Việc ticket dùng A-xxx không bị tính là lỗi; chỉ chấm việc ticket có bám đúng A-xxx hay không.
Bản trước: `review.before-ba-review.md`.

Kiểm tra tất định:
```
> python D:/Study/Teach/agents/scripts/validate_fr.py D:/Study/Teach/agents/runs/refund-case1
OK — tất cả ticket đạt kiểm tra tất định.
```
Validator đã nâng cấp gồm hai phần: so ticket với backlog (tập BR, BR chép nguyên văn, `sources`, dòng "Phụ thuộc") và kiểm mã S-/A- trong thân ticket phải có trong front matter. Cả ba ticket đều đạt.
Chạy thêm `--all` thì báo 20 lỗi, tất cả cùng dạng "Backlog có FR-xxx nhưng chưa có file". Đây là các FR cố ý chưa viết nên không tính.

Đối chiếu nguồn:
- Nội dung ba file `fr/FR-*.md` không đổi so với lần chấm trước (sửa lần cuối ngày 2026-12-16 lúc 23:35–23:36, trước bản review cũ lúc 23:39).
- So với `backlog.v2.yaml`, `backlog.yaml` chỉ khác ở các phần đã có trong bản trước: comment ranh giới FR-002/FR-005 ở dòng 56, việc tách FR-003/004/014/015, và BR-046 được thêm vào các FR liên quan.
- Ngưỡng và số liệu đã đối chiếu lại, không lệch:
  - 3.000.000đ / 3.000.001đ (A-001).
  - 500 ký tự cho ghi chú và cho lý do từ chối (A-024).
  - 7 ngày lịch, ngày giao là ngày 0, hết hạn 23:59 giờ Việt Nam, chỉ xét lúc khách gửi (A-007).
  - Tính theo ngày giao mới nhất (A-028).
  - Danh sách lý do cố định gồm Hàng lỗi, Sai mô tả, Giao thiếu, Khác (A-013).
  - Chỉ có hai kết quả Chấp thuận / Từ chối (A-003).
  - Lấy yêu cầu đầu tiên khi gửi trùng (A-026).
  - Không đổi quyết định (A-027).
- Ngày trong scenario đều đúng:
  - Giao 2026-03-01 thì hạn cuối là 23:59 ngày 2026-03-08.
  - Ngày giao được cập nhật thành 2026-03-03 thì ngày 2026-03-10 vẫn còn hạn.
  - Giao 01/12/2026, gửi lúc 22:00 ngày 08/12/2026 là đúng hạn.

## Tổng quan
| FR | Điểm /16 | Rõ ràng | Đầy đủ | Nhất quán | Kiểm thử | Truy vết | Trung thực | Đúng tầng | INVEST | Kết luận |
|----|----------|---------|--------|-----------|----------|----------|------------|-----------|--------|----------|
| FR-002 | 15/16 (94%) | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | PASS |
| FR-012 | 15/16 (94%) | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | PASS |
| FR-013 | 15/16 (94%) | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | PASS |

Kết quả: 3 PASS / 0 REVISE. Điểm và kết luận giống hệt bản trước. Không có lỗi nghiêm trọng:
- Không có chi tiết bịa mà không gắn nhãn.
- Không có ngưỡng nào lệch answers.
- Mọi BR trong mục 5 đều có ít nhất một scenario gắn tag.
- Không có tên bảng, API hay framework.

PASS ở đây chỉ có nghĩa là ticket bám đúng answers.md giả định. Ticket chưa được stakeholder duyệt và không đưa vào dự án thật.

---

## FR-002 — PASS (15/16)
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- **[NHẤT QUÁN với A-022 / BR-049]** Mục 4 E2 và outline "Đơn không còn đủ trạng thái hoặc thanh toán lúc gửi" gộp ba trường hợp vào một thông báo chung "đơn hàng không còn đủ điều kiện hoàn tiền": quá hạn, không ở "Đã giao", chưa thanh toán. A-022 yêu cầu khách **luôn** thấy lý do cụ thể, và với trường hợp quá hạn phải kèm ngày hết hạn. Ticket có gắn [ASSUMPTION] #6 và làm đúng comment ranh giới ở backlog dòng 56, nên không tính là bịa. Tuy vậy, kết quả vẫn lệch đáp án và rơi vào lỗi "mọi ngoại lệ gộp thành một" trong rubric. Gốc lỗi nằm ở backlog (OQ-R1).
### Lỗi nhẹ
- **[KIỂM THỬ]** E1 áp dụng "tại bước 1 hoặc 8", nhưng chỉ có scenario cho bước 1. Chưa có scenario cho trường hợp khách hết phiên đăng nhập trong lúc điền biểu mẫu rồi bấm "Gửi".
- **[RÕ RÀNG]** Bước 1 của Main flow đã ghi "Khách hàng đã đăng nhập", trong khi E1 lại xảy ra "tại bước 1" với người chưa đăng nhập. Scenario DH-107 cũng không nói người chưa đăng nhập đến được chức năng bằng cách nào (link trực tiếp?), trong khi giả định #3 nói chỉ chủ đơn mới thấy đơn.
- **[TRUNG THỰC, nhẹ]** Happy scenario kiểm tra lịch sử "với lý do 'Giao thiếu'", tức là hiểu "lý do" trong BR-046 là lý do hoàn tiền. Đây là một cách hiểu chưa được gắn nhãn. FR-012 đã đưa đúng câu hỏi này vào Open #6, còn FR-002 thì chưa. Mức độ này chưa đủ để trừ điểm Trung thực, nhưng cần gom chung (OQ-R5).
### Gợi ý
- Scenario DH-104 "Yêu cầu gửi đúng hạn vẫn còn hiệu lực sau khi hết hạn" chỉ kiểm tra rằng yêu cầu không bị hủy. Vế "vẫn được xử lý" đã được kiểm ở FR-012 và FR-013, nên nên đổi tên scenario cho đúng ý.
- Outline BR-016 cho đơn đổi ngược từ "Đã giao" về "Đang giao" hoặc "chưa thanh toán". Cần xác nhận với đội đơn hàng là trạng thái có thể đổi ngược như vậy.
- Dòng BR-035 và BR-046 ở mục 5 có câu giới hạn phạm vi viết liền sau `(src: ...)`. Validator vẫn cho qua, nhưng nên tách xuống dòng riêng để không ai nhầm câu đó là một phần của rule.

## FR-012 — PASS (15/16)
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- **[KIỂM THỬ] (còn từ vòng 1 và vòng 2)** BR-009 ("đúng hai lựa chọn... không có Yêu cầu bổ sung thông tin") chỉ được khẳng định ở bước `And` thuộc **Given** của YC-101. Given là bước dựng dữ liệu, không phải bước kiểm chứng. Vì vậy thực chất BR-009 chưa có bước Then nào. Tôi không xếp đây là lỗi nghiêm trọng "BR không có scenario" vì scenario đã có tag và dữ liệu cụ thể, nhưng đây là ca sát ngưỡng. Nếu sửa thì chuyển câu đó sang Then.
### Lỗi nhẹ
- **[KIỂM THỬ]** Thứ tự ưu tiên thông báo E3 > E2 > E4 > E1 ([ASSUMPTION] #4) chưa có scenario nào kiểm. FR-013 đã có outline YC-213 cho trường hợp này, còn FR-012 thì chưa.
### Gợi ý
- Hậu điều kiện cho đơn lớn nên ghi rõ: chuyển sang "Chờ quản lý duyệt" chưa phải "kết quả duyệt" theo BR-030 / A-012, nên chưa kích hoạt thông báo kết quả cho khách (OQ-R6).
- Open #8 và #9 trùng với Open #10 và #9 của FR-013, nên gom thành một câu hỏi.

## FR-013 — PASS (15/16)
### Lỗi nghiêm trọng
- Không có.
### Lỗi vừa
- **[KIỂM THỬ] (còn từ vòng 2)** BR-009 cũng chỉ nằm ở Given của YC-201, giống lỗi của FR-012. Cần chuyển sang Then.
### Lỗi nhẹ
- **[RÕ RÀNG]** Mục 3 bước 6: "Hạn gửi yêu cầu không được xét lại (BR-018, BR-052)". BR-052 không liên quan đến hạn gửi; nó thuộc vế "kiểm tra lại trạng thái".
- **[KIỂM THỬ]** Giả định "điều kiện chặn được xét trước việc kiểm tra lý do" (#4) chưa có scenario. Ví dụ cần kiểm: Nam xác nhận từ chối với lý do để trống trên yêu cầu do Hoa nhận, thì hệ thống phải hiện E1 chứ không hiện E6.
- **[ĐẦY ĐỦ, nhẹ]** BR-010 có hai vế. Vế sau ("lý do được gửi kèm thông báo cho khách") chỉ được chuyển sang FR-021 bằng một dòng tham chiếu và không có scenario trong ticket này. Cách làm này chấp nhận được vì đúng ranh giới, nhưng tag BR-010 ở happy scenario mới chỉ phủ vế đầu.
### Gợi ý
- Mục 7 nhắc lại quyền xem lịch sử (A-020), vốn thuộc FR-023. Nên chỉ để tham chiếu.
- Outline ngưỡng có dòng 3.000.000đ ít giá trị phân biệt. Có thể giữ dòng này làm kiểm tra hồi quy.

---

## So với bản trước (`review.before-ba-review.md`)
| Mục | Bản trước | Bản này |
|-----|-----------|---------|
| Kết quả validator | OK | OK (với validator mới: so backlog, kiểm mã nguồn trong thân ticket) |
| FR-002 | PASS 15/16 | PASS 15/16, không đổi |
| FR-012 | PASS 15/16 | PASS 15/16, không đổi |
| FR-013 | PASS 15/16 | PASS 15/16, không đổi |
| Lỗi nghiêm trọng | 0 | 0 |
| Phát hiện mới (đều nhẹ hoặc gợi ý, không đổi điểm) | — | FR-002: bước 1 mâu thuẫn với E1, lý do trong lịch sử chưa gắn nhãn, câu phạm vi viết liền dòng BR. FR-013: vế sau của BR-010 chưa có scenario. |

## Open Question chuyển cho người xử lý (giữ từ vòng 2, cập nhật)
| # | Ticket | Nội dung | Gốc | Người xử lý đề xuất |
|---|--------|----------|-----|---------------------|
| OQ-R1 | FR-002, FR-005 | Khi khách bấm "Gửi" mà đơn không còn đủ điều kiện, khách thấy thông báo chung hay lý do cụ thể kèm ngày hết hạn (A-022/BR-049)? Nếu là lý do cụ thể thì cần quy định một bộ thông báo dùng chung cho FR-002 và FR-005, và sửa comment ở backlog dòng 56. | Backlog | Lan Nguyen (Trưởng CSKH) + decomposer |
| OQ-R2 | FR-012, FR-013 | Chuyển câu kiểm BR-009 từ Given sang Then. | Critic vòng 1–2 | fr-writer / người duyệt ticket |
| OQ-R3 | FR-002 | Thêm scenario hết phiên đăng nhập tại bước 8. Làm rõ người chưa đăng nhập đến được chức năng bằng cách nào, và sửa mâu thuẫn giữa bước 1 và E1. | Critic | Lan Nguyen (Trưởng CSKH) |
| OQ-R4 | FR-012, FR-013 | Thêm scenario thứ tự ưu tiên thông báo cho FR-012, và scenario xét điều kiện chặn trước khi kiểm lý do cho FR-013. Sửa tag BR-052 ở FR-013 bước 6. | Critic | fr-writer |
| OQ-R5 | FR-002, FR-012, FR-013 | "Lý do" trong BR-046 với thao tác tạo và chấp thuận là gì: lý do hoàn tiền, lý do thao tác, hay để trống? | FR-012 Open #6, FR-002 | Lan Nguyen (Trưởng CSKH) |
| OQ-R6 | FR-012, FR-021 | Việc chuyển sang "Chờ quản lý duyệt" có kích hoạt thông báo cho khách không? | Gợi ý từ vòng 1 | Lan Nguyen (Trưởng CSKH) |
