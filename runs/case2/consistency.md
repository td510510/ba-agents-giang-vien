# Consistency — case2

Phạm vi: chỉ FR-005 và FR-006 (đã viết, đã PASS ở review vòng 5). Đối chiếu với `backlog.yaml`, `model.yaml`, `answers.md`, glossary.
Các lỗi đã ghi ở `review.md` (OQ-R4'', OQ-R5, OQ-R7, V5 và các gợi ý) không lặp lại chi tiết; chỉ nhắc khi phát hiện ở đây mở rộng chúng.

Mức nghiêm trọng: **Nghiêm trọng** = làm hỏng quy trình hoặc mâu thuẫn dữ kiện, phải xử lý trước khi giao dev. **Vừa** = gây hiểu sai giữa các ticket hoặc sai lệch file nguồn, cần sửa trước khi viết các FR còn lại. **Nhẹ** = câu chữ, trùng lặp chấp nhận được.

## Tổng hợp
| Mức | Số lỗi | Mã |
|-----|--------|----|
| Nghiêm trọng | 1 | S1 |
| Vừa | 5 | M1, M2, M3, M4, M5 |
| Nhẹ | 4 | L1, L2, L3, L4 |

## Kiểm tra tất định
- `python D:/Study/Teach/agents/scripts/validate_fr.py D:/Study/Teach/agents/runs/case2` → OK.
- `... --all` → FAIL 17 lỗi, **toàn bộ** là "Backlog có FR-xxx nhưng chưa có file" (FR-001 đến FR-004, FR-007 đến FR-019). Cố ý chưa viết, **không tính là lỗi**. Không có ID trùng, không có phụ thuộc vòng.

## 1. Phủ

### BR → FR / scenario (trong phạm vi rules của FR-005, FR-006)
`rules` ở front matter / mục 5 / mục 12 của cả hai ticket khớp đúng `rules` trong backlog.

| BR | FR-005 (scenario) | FR-006 (scenario) | Kết luận |
|----|-------------------|-------------------|----------|
| BR-003 | YC-2008, YC-2002 (biên 5.000.000đ), YC-2003 (5.000.001đ) | YC-3004 | Phủ |
| BR-006 | YC-2011 | YC-3005 | Phủ |
| BR-007 | (không gán) | YC-3009 | Phủ |
| BR-017 | YC-2004, YC-2005 | (không gán, xem L2) | Phủ |
| BR-018 | YC-2004 (che số TK) | YC-3008 | Phủ (trùng, xem L3) |
| BR-020 | YC-2006, 2009, 2013, 2001 (lần 2), 2014, 2003 | YC-3012 đến YC-3018, YC-3022 | Phủ |
| BR-021 | YC-2001, YC-2008 | YC-3004 | Phủ (nhánh duyệt ở FR-005, nhánh từ chối ở FR-006) |
| BR-023 | 2 scenario Kế toán Minh | YC-3010, YC-3011 | Phủ |
| BR-024 | (không gán) | YC-3001, YC-3003 | Phủ |
| BR-033 | YC-2012 | YC-3006 | Phủ |
| BR-043 | YC-2010, quay lại, YC-2001 (Hoa x2), YC-2007 | YC-3002, 3007, 3019, 3020, 3021 | Phủ (trùng, xem M4) |

### Goal / actor (trong phạm vi)
- G-02 (CSKH duyệt) → FR-005. G-06 (khách hiểu lý do từ chối) → FR-006 ghi nhận lý do; phần khách nhìn thấy thuộc FR-003, FR-014 (chưa viết).
- ACT-02 CSKH là actor chính của cả hai. ACT-03 Kế toán chỉ xuất hiện như vai trò bị chặn (E1). ACT-04 chỉ được nhắc.
- Goal/actor khác (G-01, G-03 đến G-05, G-07, G-08, ACT-01, ACT-05) thuộc các FR chưa viết, không đánh giá.

## 2. Mâu thuẫn

Giữa FR-005 và FR-006: **không có mâu thuẫn dữ kiện.** Ngưỡng 5.000.000đ, năm câu chặn, thứ tự ưu tiên (1) đến (5), câu "Bạn đang xử lý yêu cầu <mã yêu cầu>.", danh sách trạng thái E2, nội dung lưu vết (FR-005 không có lý do, FR-006 có lý do, đúng BR-033) đều khớp nguyên văn.

Giữa ticket và file nguồn:

- **M3 — Vừa — model.yaml lệch với answers/backlog về ngưỡng đơn lớn.**
  - Vị trí: `model.yaml` AS-03 ("ngưỡng tính theo **giá trị đơn hàng**, không phải số tiền hoàn"), EN-01 thuộc tính "giá trị đơn (đơn lớn, tầm trên 5 triệu)", T-02 "ngưỡng chưa chốt", CF-02 vẫn mở, rules chỉ có BR-001 đến BR-008.
  - Mâu thuẫn với A-003 / BR-003 ("**số tiền hoàn** trên 5.000.000đ"), mà FR-005, FR-006 đang dùng. Theo BR-015 số tiền hoàn khác giá trị đơn (gồm phí vận chuyển, trừ giảm giá), nên đây là hai ngưỡng khác nhau thật.
  - Ảnh hưởng: FR-005, FR-006 hiện đúng; FR-007, FR-008 (chưa viết) có nguy cơ lấy AS-03 nếu writer đọc model.yaml theo quy tắc tiết kiệm quota.
  - Đề xuất: Extractor cập nhật model.yaml: đánh dấu AS-03 bị thay bởi A-003, đóng CF-02 và BR-004, cập nhật T-02 và EN-01; hoặc ghi rõ trong CLAUDE.md/backlog rằng backlog.yaml là nguồn rule chuẩn sau CHECKPOINT 1.

## 3. Trùng lặp

- **M4 — Vừa — Hành vi "Nhận xử lý" bị đặc tả và kiểm thử ở cả hai FR** (mở rộng OQ-R5 của review).
  - Review chỉ nêu 2 cặp (YC-2010/YC-3002, YC-2001 Hoa/YC-3019). Thực tế còn **3 cặp nữa** cùng When "Nhận xử lý": YC-2009/YC-3013 ("Khách đã hủy"), YC-2013/YC-3014 ("Đã hoàn tiền"), YC-2014/YC-3017 ("Hoàn tiền lỗi"). Ở FR-006 tiêu đề ghi "không từ chối được" nhưng thao tác kiểm thử là "Nhận xử lý", nên scenario không kiểm thao tác "Từ chối" ở các trạng thái đó.
  - Thêm nữa, bước 3-4, E1 đến E4 tại bước 4, và dòng (1) đến (4) mục 6 được chép nguyên văn ở cả hai ticket. Sửa một bên mà quên bên kia sẽ sinh mâu thuẫn.
  - Đề xuất: chốt OQ-R5. Nếu FR-005 sở hữu "Nhận xử lý" thì ở FR-006 đổi When của 3 scenario trên thành "Từ chối" (đã nhận xử lý trước khi trạng thái đổi), hoặc bỏ và tham chiếu FR-005.
- **L3 — Nhẹ — Scenario che số tài khoản (BR-018) lặp ở FR-005 (YC-2004) và FR-006 (YC-3008)**, trong khi FR-019 là ticket sở hữu. Chấp nhận được vì cùng phụ thuộc [OPEN] #7. Đề xuất: khi Q-012 có đáp án, cập nhật số chữ số ở FR-019 trước rồi đồng bộ cả hai.

## 4. Thuật ngữ

- **M1 — Vừa — Glossary dùng vòng đời trạng thái cũ.**
  - Vị trí: `.claude/skills/fr-standard/glossary.md` dòng cuối: `Mới → Đang xử lý → Đã duyệt / Từ chối → Đã hoàn tiền`.
  - FR-005, FR-006 dùng BR-020 (A-006, A-015): "Chờ CSKH duyệt", "Chờ quản lý duyệt", "Chờ hoàn tiền", "Hoàn tiền lỗi", "Bị từ chối", "Khách đã hủy". Không có trạng thái nào trong glossary khớp, ngoài "Đã hoàn tiền"; "Từ chối" khác "Bị từ chối".
  - Đề xuất: cập nhật glossary theo BR-020. Ticket không cần sửa.
- **M2 — Vừa — "xử lý" có bốn nghĩa khác nhau.**
  - Glossary: trạng thái "Đang xử lý". BR-043 (FR-005, FR-006): "người xử lý", "nhận xử lý", "đang được CSKH khác xử lý" (khóa, không phải trạng thái). BR-010: "yêu cầu đang xử lý" (chưa ở trạng thái cuối). BR-025: "chưa được CSKH xử lý" (điều kiện hủy của khách). [OPEN] #10 của hai ticket đã thấy một phần của vấn đề (BR-025).
  - Đề xuất: thêm vào glossary "Người xử lý" (CSKH đã nhận xử lý, không phải trạng thái); diễn đạt BR-010 thành "chưa ở trạng thái cuối"; khi trả lời L-01 thì định nghĩa BR-025 theo trạng thái hoặc theo người xử lý.
- **L1 — Nhẹ — Tên actor.** `model.yaml` ACT-04 tên "Quản lý"; FR-005, FR-006, BR-022 và glossary dùng "Quản lý CSKH"; BR-018 trong cả hai ticket vẫn ghi "Quản lý". Đề xuất: đổi tên ACT-04 thành "Quản lý CSKH" (AS-01 đã được A-004 xác nhận qua BR-022), sửa câu chữ BR-018 trong backlog rồi đồng bộ mục 5 của hai ticket.
- **L4 — Nhẹ — Nhãn trạng thái "Chờ quản lý duyệt"** dùng "quản lý" chung, trong khi câu E3 ở cả hai ticket ghi "đang chờ Quản lý CSKH duyệt". Không sai nghĩa, nhưng khác thuật ngữ chuẩn. Đề xuất: giữ tên trạng thái theo A-006 (đã chốt), ghi chú trong glossary rằng "quản lý" trong tên trạng thái là Quản lý CSKH.

## 5. Vòng đời trạng thái

| Trạng thái do FR tạo | FR tạo | FR tiêu thụ (theo backlog) | Kết luận |
|----|----|----|----|
| Chờ hoàn tiền | FR-005 | FR-009, FR-010, FR-013 | Có nơi tiêu thụ |
| Chờ quản lý duyệt | FR-005 | FR-007, FR-008 | Có nơi tiêu thụ |
| Bị từ chối (cuối) | FR-006 | FR-003 (xem), FR-014 (thông báo), FR-001 qua BR-011 (gửi lại) | Có nơi tiêu thụ |
| "Người xử lý" / khóa (BR-043, không phải trạng thái) | FR-005, FR-006 | **Không FR nào nhả hoặc chuyển giao** | **Mồ côi, xem S1** |

- **S1 — Nghiêm trọng — Khóa "Nhận xử lý" không có lối ra trong toàn backlog.**
  - Vị trí: FR-005 bước 4 và A1; FR-006 bước 4 và A1; cả hai ghi "CSKH vẫn là người xử lý" và đẩy cách nhả sang [OPEN] #10.
  - Vấn đề: sau khi CSKH A nhận xử lý mà không duyệt hoặc từ chối (nghỉ, chuyển việc, bỏ dở), mọi CSKH khác bị chặn bởi E4, và không có FR nào trong 19 FR của backlog cho phép nhả, hết hạn hay chuyển giao. FR-015 chỉ **nhắc** Quản lý CSKH (BR-040 "không tự động duyệt"), còn Quản lý CSKH bị chặn ở bước này bởi E1 (BR-023, [OPEN] #12). Kết quả: yêu cầu kẹt vĩnh viễn ở "Chờ CSKH duyệt", vi phạm thời hạn 1 ngày làm việc (BR-039) mà không ai xử lý được. Cùng lỗ hổng ảnh hưởng FR-013 (trả về: người xử lý giữ hay nhả, Q-023) và FR-004 (BR-025).
  - Đây không chỉ là câu hỏi mở cục bộ mà là thiếu một chuyển tiếp trong quy trình; ghi [OPEN] ở hai ticket không đủ vì không có backlog item nào sở hữu.
  - Đề xuất: PO trả lời L-01 trước khi giao dev FR-005/FR-006. Decomposer thêm một FR (hoặc mở rộng FR-015) cho "nhả / chuyển giao yêu cầu đang có người xử lý" với actor và điều kiện cụ thể (ví dụ người xử lý tự nhả; Quản lý CSKH chuyển giao khi quá hạn). Sau đó cập nhật A1 và [OPEN] #10 ở cả hai ticket. Phải qua lại CHECKPOINT 2.

- **M5 — Vừa — FR-006 giả định trước hành vi của FR-004 mà không khai phụ thuộc.**
  - Vị trí: FR-006 mục 8, scenario cuối (YC-3022): khách hủy yêu cầu **sau khi** Lan đã nhận xử lý.
  - Vấn đề: BR-025 (FR-004) chỉ cho hủy khi "chưa được CSKH xử lý". Scenario này mặc nhiên coi "Nhận xử lý" không tính là "được xử lý". FR-006 đã ghi [OPEN] #18, nhưng scenario vẫn ở dạng khẳng định và `depends_on` của FR-006 không có FR-004. Khi viết FR-004 rất dễ ra quyết định ngược lại mà không ai thấy xung đột.
  - Đề xuất: gắn tag `@pending` hoặc ghi chú trên scenario cho đến khi L-01/#18 được trả lời; thêm vào open_items L-01 dòng "FR-004 phải chốt cùng lúc với scenario YC-3022 của FR-006".

## 6. Phân quyền
- Vai trò xuất hiện trong FR-005, FR-006: CSKH (ACT-02), Kế toán (ACT-03, như vai trò bị chặn), khách hàng (ACT-01, bị chặn), Quản lý CSKH (ACT-04, xem L1). Tất cả có trong `actors`.
- "Pháp chế" chỉ xuất hiện ở cột Chủ sở hữu của mục 11, không phải vai trò thao tác, nên không phải lỗi. (Ngoài phạm vi, để tham khảo: BR-035 cho Pháp chế xem lưu vết và backlog dùng actor `SYSTEM` cho FR-016, FR-019; cả hai không có trong `actors` của model.yaml, cần xử lý khi viết FR-016, FR-017, FR-019.)
- Quyền của Quản lý CSKH ở bước đầu (E1) đang mở ở [OPEN] #12, nhất quán giữa hai ticket.

## 7. Đã ghi ở review.md (không tính lại)
OQ-R4'' (A-010 thiếu trong sources FR-006, nguồn "đơn vị VND"), OQ-R5 (tách "Nhận xử lý", mở rộng ở M4), OQ-R7 (N1 của FR-006), OQ-R6' (V5 validator), gợi ý BR-017 ở mục 10 FR-006 (L2 dưới đây chỉ nêu tác động liên ticket).

- **L2 — Nhẹ — Cùng màn chi tiết nhưng chỉ FR-005 có cảnh báo BR-017.** FR-006 bước 2 hiển thị tên chủ tài khoản mà không nhắc cảnh báo; nếu tester dùng FR-006 sẽ kết luận màn từ chối không có cảnh báo, trái với FR-005. Đề xuất như gợi ý của review: thêm một dòng tham chiếu FR-005 ở mục 10 FR-006.
