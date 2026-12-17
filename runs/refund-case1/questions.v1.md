# Questions — refund-case1
Hướng dẫn: điền đáp án vào runs/refund-case1/answers.md theo mẫu "Q-001: <đáp án>". Gõ "OK" để chấp nhận đề xuất mặc định.

> Ghi chú rà soát: toàn bộ yêu cầu đến từ một email duy nhất (S-001..S-012), nên không có mâu thuẫn trực tiếp giữa các nguồn (`conflicts: []`). model.yaml có nhắc tới "glossary" (ACT-03, T-02, T-05) nhưng glossary không có trong sources.md, vì vậy mọi suy luận dựa trên glossary đều được coi là giả định và cần xác nhận.

## Q-001 [HIGH][AMBIGUITY] Ngưỡng "đơn lớn" cần quản lý duyệt
- Nguồn: S-009 ("Với đơn lớn thì phải có quản lý duyệt"); BR-005, T-01
- Vì sao quan trọng: quyết định luồng phê duyệt 1 cấp hay 2 cấp, không có ngưỡng thì không code và không test được.
- Câu hỏi: "Đơn lớn" là đơn có giá trị từ bao nhiêu trở lên, tính theo tổng thanh toán (sau giảm giá, gồm phí ship) hay theo số tiền đề nghị hoàn? Ngưỡng cố định hay cấu hình được?
- Đề xuất mặc định: số tiền đề nghị hoàn >= 5.000.000 VNĐ (bao gồm cả mức bằng); ngưỡng do admin cấu hình được.
- Hỏi ai: Trưởng CSKH (Lan Nguyen) / Product Owner

## Q-002 [HIGH][MISSING] Thứ tự duyệt giữa CSKH và Quản lý
- Nguồn: S-008, S-009; PR-02 note
- Vì sao quan trọng: quyết định state machine và ai thấy yêu cầu khi nào.
- Câu hỏi: Với đơn lớn, CSKH duyệt trước rồi chuyển Quản lý, hay chuyển thẳng cho Quản lý? Nếu CSKH từ chối thì có cần Quản lý xem lại không?
- Đề xuất mặc định: tuần tự, CSKH duyệt trước rồi chuyển Quản lý duyệt cuối; CSKH từ chối thì kết thúc luôn, không qua Quản lý.
- Hỏi ai: Trưởng CSKH

## Q-003 [HIGH][MISSING] Các trạng thái và kết quả của yêu cầu hoàn tiền
- Nguồn: S-008, S-011; E-01, T-04
- Vì sao quan trọng: thiếu trạng thái cuối thì không thiết kế được DB, màn hình hay thông báo.
- Câu hỏi: Danh sách trạng thái đầy đủ là gì? Có cho "duyệt một phần" hoặc "yêu cầu bổ sung thông tin" không?
- Đề xuất mặc định: Chờ CSKH duyệt, Chờ Quản lý duyệt, Đã duyệt, Từ chối, Đã hoàn tiền, Hoàn tiền thất bại, Đã hủy. Không có "duyệt một phần" và "yêu cầu bổ sung" ở phiên bản đầu.
- Hỏi ai: Trưởng CSKH / Product Owner

## Q-004 [HIGH][MISSING] Phạm vi và số tiền hoàn: cả đơn hay từng sản phẩm
- Nguồn: S-004, S-007 (lý do "giao thiếu" ngụ ý chỉ thiếu một phần)
- Vì sao quan trọng: quyết định UI chọn sản phẩm, cách tính số tiền và ngưỡng "đơn lớn" (Q-001).
- Câu hỏi: Khách yêu cầu hoàn cho cả đơn hay chọn từng sản phẩm/số lượng? CSKH có được sửa số tiền hoàn không? Phí ship và voucher xử lý thế nào?
- Đề xuất mặc định: khách chọn sản phẩm và số lượng; số tiền = giá thực trả của các dòng đó (đã phân bổ giảm giá); phí ship chỉ hoàn khi hoàn toàn bộ đơn; CSKH không sửa được số tiền.
- Hỏi ai: Product Owner / Kế toán

## Q-005 [HIGH][MISSING] Thực hiện chuyển tiền và tích hợp thanh toán
- Nguồn: không có nguồn (S-008 chỉ nói "duyệt")
- Vì sao quan trọng: "duyệt" chưa có nghĩa là đã trả tiền; chưa biết hệ thống có phải gọi cổng thanh toán hay không.
- Câu hỏi: Sau khi duyệt, ai/hệ thống nào chuyển tiền, theo phương thức nào (về phương thức gốc, ví, chuyển khoản), và nếu cổng thanh toán lỗi thì xử lý thế nào?
- Đề xuất mặc định: hệ thống tự gọi hoàn tiền về phương thức thanh toán gốc; đơn COD thì hoàn bằng chuyển khoản do Kế toán xử lý thủ công; lỗi thì tự thử lại 3 lần, sau đó chuyển "Hoàn tiền thất bại" và báo CSKH.
- Hỏi ai: Product Owner / Kế toán / Tech Lead

## Q-006 [HIGH][MISSING] Cách tính mốc 7 ngày
- Nguồn: S-005; BR-001, AS-04, T-05
- Vì sao quan trọng: là điều kiện chặn gửi yêu cầu, sai biên sẽ gây khiếu nại.
- Câu hỏi: 7 ngày lịch hay ngày làm việc? Tính từ thời điểm chuyển "Đã giao" hay từ ngày giao? Ngày thứ 7 có được tính không, và theo múi giờ nào? Kiểm tra lúc khách gửi hay lúc duyệt?
- Đề xuất mặc định: 7 ngày lịch tính từ thời điểm đơn chuyển "Đã giao", hạn cuối 23:59:59 ngày thứ 7 theo giờ GMT+7; chỉ kiểm tra lúc khách gửi; số ngày cấu hình được.
- Hỏi ai: Trưởng CSKH / Pháp chế

## Q-007 [HIGH][MISSING] Điều kiện đơn được phép yêu cầu hoàn tiền
- Nguồn: S-004, S-005; AS-05
- Vì sao quan trọng: quyết định khi nào hiện nút "Yêu cầu hoàn tiền" trên trang chi tiết đơn.
- Câu hỏi: Những trạng thái đơn nào được gửi yêu cầu (chỉ "Đã giao"? đơn giao một phần? đơn COD chưa đối soát? đơn đang đổi/trả)? Đơn giao trước ngày go-live có áp dụng không?
- Đề xuất mặc định: chỉ đơn "Đã giao", đã thanh toán, còn trong hạn 7 ngày và chưa có yêu cầu hoàn tiền nào; đơn giao trước go-live mà còn trong hạn vẫn áp dụng.
- Hỏi ai: Product Owner

## Q-008 [HIGH][AMBIGUITY] "Mỗi đơn chỉ một yêu cầu": bị từ chối hoặc hủy thì có gửi lại được không?
- Nguồn: S-006; BR-002, AS-02
- Vì sao quan trọng: ảnh hưởng ràng buộc unique trong DB và trải nghiệm khách.
- Câu hỏi: Nếu yêu cầu bị từ chối hoặc khách tự hủy, khách có được gửi yêu cầu mới cho cùng đơn không?
- Đề xuất mặc định: không được gửi lại sau khi bị từ chối (khách khiếu nại qua hotline); nếu khách tự hủy khi còn "Chờ CSKH duyệt" thì được gửi lại trong hạn 7 ngày.
- Hỏi ai: Trưởng CSKH

## Q-009 [MED][MISSING] Khách có được hủy hoặc sửa yêu cầu đã gửi không
- Nguồn: không có nguồn
- Vì sao quan trọng: cần thêm hành động, trạng thái và quyền tương ứng.
- Câu hỏi: Khách có được hủy hoặc sửa lý do/ghi chú sau khi gửi không, và đến thời điểm nào?
- Đề xuất mặc định: được hủy khi trạng thái còn "Chờ CSKH duyệt"; không được sửa (hủy rồi gửi lại).
- Hỏi ai: Trưởng CSKH

## Q-010 [MED][AMBIGUITY] Danh sách lý do hoàn tiền và dữ liệu đi kèm
- Nguồn: S-007 ("hàng lỗi, sai mô tả, giao thiếu..."); E-03
- Vì sao quan trọng: "..." để mở danh sách, dev không biết dropdown có những gì; thiếu bằng chứng thì CSKH khó duyệt.
- Câu hỏi: Danh sách lý do đầy đủ là gì? Có lý do "Khác" (bắt buộc ghi chú) không? Có bắt buộc/cho phép đính kèm ảnh không? Ghi chú tối đa bao nhiêu ký tự?
- Đề xuất mặc định: Hàng lỗi, Sai mô tả, Giao thiếu, Giao sai sản phẩm, Không còn nhu cầu, Khác (bắt buộc ghi chú); ghi chú tối đa 500 ký tự; cho phép tối đa 5 ảnh (mỗi ảnh <= 5MB), bắt buộc với "Hàng lỗi" và "Giao sai sản phẩm"; danh sách lý do cấu hình được.
- Hỏi ai: Trưởng CSKH

## Q-011 [MED][UNTESTABLE] SLA xử lý "nhanh, không phải chờ lâu"
- Nguồn: S-010; NFR-01, T-03. Có xung đột ngầm với S-009 vì thêm cấp Quản lý duyệt sẽ làm chậm.
- Vì sao quan trọng: không có số đo thì không viết được acceptance criteria hay cảnh báo quá hạn.
- Câu hỏi: Thời hạn tối đa cho CSKH duyệt, Quản lý duyệt và tiền về tài khoản khách là bao lâu? Quá hạn thì làm gì?
- Đề xuất mặc định: CSKH xử lý trong 1 ngày làm việc, Quản lý trong 1 ngày làm việc tiếp theo; quá hạn thì hiện cảnh báo trên hàng đợi và gửi email cho Trưởng CSKH; không tự động duyệt.
- Hỏi ai: Trưởng CSKH

## Q-012 [MED][MISSING] Kênh và thời điểm thông báo cho khách
- Nguồn: S-011; BR-006, AS-03
- Vì sao quan trọng: ảnh hưởng tích hợp email/SMS/push và nội dung template.
- Câu hỏi: Báo qua kênh nào? Báo ở những thời điểm nào (gửi thành công, duyệt/từ chối, tiền đã hoàn)? Có báo lý do từ chối không?
- Đề xuất mặc định: email + thông báo trong ứng dụng; báo khi gửi thành công, khi Đã duyệt/Từ chối (kèm lý do) và khi Đã hoàn tiền; gửi email lỗi thì thử lại, không chặn luồng duyệt.
- Hỏi ai: Trưởng CSKH / Marketing

## Q-013 [MED][MISSING] Lý do từ chối của CSKH/Quản lý
- Nguồn: S-008 (không nêu)
- Vì sao quan trọng: cần trường dữ liệu bắt buộc và nội dung báo khách.
- Câu hỏi: Khi từ chối, người duyệt có bắt buộc nhập lý do không? Chọn từ danh sách hay nhập tự do? Khách có xem được không?
- Đề xuất mặc định: bắt buộc chọn từ danh sách (Quá hạn, Không đủ bằng chứng, Không đúng chính sách, Khác) kèm ghi chú; khách xem được lý do đã chọn, không xem được ghi chú nội bộ.
- Hỏi ai: Trưởng CSKH

## Q-014 [MED][MISSING] Phân quyền, phân công và xử lý đồng thời
- Nguồn: S-008, S-009; ACT-02, ACT-03, AS-01
- Vì sao quan trọng: tránh 2 CSKH cùng xử lý một yêu cầu; cần xác định đúng vai trò duyệt cấp 2.
- Câu hỏi: "Quản lý" trong S-009 có phải là Quản lý CSKH không? Yêu cầu được chia theo hàng đợi chung hay giao cho từng CSKH? Khi Quản lý vắng thì ai duyệt thay?
- Đề xuất mặc định: "quản lý" = vai trò Quản lý CSKH; hàng đợi chung, CSKH bấm "Nhận xử lý" để khóa yêu cầu; Trưởng CSKH có quyền duyệt thay Quản lý; người đã duyệt cấp 1 không được duyệt cấp 2.
- Hỏi ai: Trưởng CSKH

## Q-015 [MED][MISSING] Kênh hotline sau khi go-live
- Nguồn: S-003; PR-01
- Vì sao quan trọng: quyết định CSKH có cần chức năng tạo yêu cầu thay khách và luật "một yêu cầu" áp dụng chéo kênh hay không.
- Câu hỏi: Sau khi có tính năng tự phục vụ, hotline có còn nhận yêu cầu hoàn tiền không? Nếu có, CSKH tạo yêu cầu thay khách trên cùng hệ thống và có tính chung giới hạn một yêu cầu/đơn không?
- Đề xuất mặc định: hotline vẫn nhận (cho khách không dùng được web/app); CSKH tạo thay khách trên cùng hệ thống, ghi nhận kênh = "Hotline", áp dụng chung mọi rule (7 ngày, một yêu cầu/đơn).
- Hỏi ai: Trưởng CSKH

## Q-016 [MED][MISSING] Audit log
- Nguồn: không có nguồn
- Vì sao quan trọng: nghiệp vụ liên quan tiền cần truy vết được ai duyệt, khi nào.
- Câu hỏi: Cần ghi log những gì, lưu trong bao lâu, và ai được xem?
- Đề xuất mặc định: ghi mọi lần chuyển trạng thái (người thực hiện, thời gian, giá trị trước/sau, lý do); lưu 5 năm; Quản lý CSKH và Kế toán được xem; log không sửa/xóa được.
- Hỏi ai: Trưởng CSKH / Kế toán / Bảo mật

## Q-017 [MED][MISSING] Hiển thị khi đơn không đủ điều kiện và thông báo lỗi
- Nguồn: S-004, S-005, S-006
- Vì sao quan trọng: tester cần nội dung và hành vi cụ thể cho từng trường hợp bị chặn.
- Câu hỏi: Khi đơn quá hạn, đã có yêu cầu hoặc chưa giao, thì ẩn nút hay hiện nút bị vô hiệu kèm lý do? Nội dung thông báo là gì?
- Đề xuất mặc định: hiện nút bị vô hiệu kèm dòng lý do ("Đơn đã quá 7 ngày kể từ ngày giao", "Đơn đã có yêu cầu hoàn tiền – xem trạng thái", "Đơn chưa giao"); nếu đã có yêu cầu thì hiện trạng thái yêu cầu thay cho nút; backend vẫn kiểm tra lại mọi rule và chống gửi trùng (double-click).
- Hỏi ai: Product Owner / UX

## Q-018 [MED][UNTESTABLE] Chỉ tiêu thành công của dự án
- Nguồn: S-003 ("khoảng 400 cuộc/tuần ... rất quá tải"); NFR-02, G-03
- Vì sao quan trọng: không có mục tiêu đo được thì không nghiệm thu được giá trị kinh doanh.
- Câu hỏi: Mục tiêu giảm số cuộc gọi hotline về hoàn tiền là bao nhiêu và trong thời gian nào? Có cần báo cáo theo dõi không?
- Đề xuất mặc định: giảm >= 50% (còn <= 200 cuộc/tuần) sau 3 tháng go-live; có báo cáo tuần về số yêu cầu theo kênh, tỷ lệ duyệt và thời gian xử lý trung bình.
- Hỏi ai: Trưởng CSKH

## Q-019 [MED][MISSING] Nền tảng áp dụng
- Nguồn: S-004 ("trang chi tiết đơn hàng")
- Vì sao quan trọng: ảnh hưởng phạm vi effort (web, app iOS/Android).
- Câu hỏi: Tính năng áp dụng trên web, mobile app hay cả hai? Khách vãng lai (không có tài khoản) có gửi được không?
- Đề xuất mặc định: web và mobile app ở phiên bản đầu; chỉ khách đã đăng nhập và là chủ đơn mới được gửi.
- Hỏi ai: Product Owner

## Các câu LOW (rút gọn, đề xuất mặc định trong ngoặc)
- L-01 [LOW][MISSING] Làm tròn tiền tệ khi phân bổ giảm giá theo dòng hàng (VNĐ, làm tròn đến đồng, phần lệch dồn vào dòng cuối).
- L-02 [LOW][MISSING] Ngôn ngữ của thông báo và màn hình (tiếng Việt; tiếng Anh nếu app có sẵn).
- L-03 [LOW][MISSING] Khách có xem được lịch sử/tiến trình yêu cầu trên trang chi tiết đơn không (có, hiện timeline trạng thái).
- L-04 [LOW][MISSING] Thay đổi chính sách 7 ngày áp dụng cho yêu cầu cũ ra sao (chỉ áp dụng cho yêu cầu gửi sau thời điểm thay đổi).
- L-05 [LOW][MISSING] CSKH có lọc/tìm kiếm hàng đợi theo trạng thái, lý do, giá trị, ngày gửi không (có).
- L-06 [LOW][MISSING] Đơn có hoàn tiền thì xử lý hàng trả về/thu hồi thế nào (ngoài phạm vi phiên bản đầu, xử lý theo quy trình kho hiện tại).

## Tóm tắt

| Loại \ Mức | HIGH | MED | LOW | Tổng |
|------------|------|-----|-----|------|
| CONFLICT   | 0    | 0   | 0   | 0    |
| AMBIGUITY  | 2    | 1   | 0   | 3    |
| MISSING    | 6    | 8   | 6   | 20   |
| UNTESTABLE | 0    | 2   | 0   | 2    |
| **Tổng**   | **8**| **11**| **6** | **25** |
