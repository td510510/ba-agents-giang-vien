# Questions — refund-case1
Hướng dẫn: điền đáp án vào runs/refund-case1/answers.md theo mẫu "Q-001: <đáp án>". Gõ "OK" để chấp nhận đề xuất mặc định.

## Q-001 [HIGH][AMBIGUITY] Ngưỡng "đơn lớn" cần quản lý duyệt
- Nguồn: S-009 ("Với đơn lớn thì phải có quản lý duyệt"); model BR-005, T-01, C-03
- Vì sao quan trọng: quyết định yêu cầu nào đi qua bước duyệt thứ hai. Không có ngưỡng thì không viết được rule hay test case.
- Câu hỏi: "Đơn lớn" là đơn có giá trị từ bao nhiêu VND trở lên (so sánh >= hay >)? Tính theo tổng giá trị đơn hay theo số tiền yêu cầu hoàn? Có tính phí ship không?
- Đề xuất mặc định: số tiền yêu cầu hoàn >= 5.000.000 VND (không tính phí ship), lưu thành tham số cấu hình được.
- Hỏi ai: Trưởng CSKH (Lan Nguyen) + Product Owner

## Q-002 [HIGH][MISSING] Thứ tự và cách kết hợp giữa bước CSKH duyệt và quản lý duyệt
- Nguồn: S-008, S-009; model PR-02 (note: thứ tự chưa rõ)
- Vì sao quan trọng: quyết định state machine của yêu cầu và người xử lý ở từng bước.
- Câu hỏi: Với đơn lớn, quản lý duyệt sau khi CSKH đã duyệt (tuần tự), hay quản lý duyệt thay cho CSKH? Nếu CSKH từ chối thì yêu cầu có còn chuyển lên quản lý không?
- Đề xuất mặc định: tuần tự. CSKH duyệt trước, rồi chuyển quản lý duyệt cuối. CSKH từ chối thì yêu cầu kết thúc luôn, không chuyển lên quản lý.
- Hỏi ai: Trưởng CSKH

## Q-003 [HIGH][MISSING] Sau khi duyệt, việc hoàn tiền thực tế diễn ra thế nào
- Nguồn: S-008, S-011; model T-04 (chưa rõ việc hoàn tiền thực tế)
- Vì sao quan trọng: quyết định phạm vi tích hợp với thanh toán/kế toán và trạng thái cuối của yêu cầu.
- Câu hỏi: Khi được duyệt, hệ thống tự gọi cổng thanh toán để hoàn hay chuyển cho Kế toán làm tay? Hoàn về phương thức thanh toán gốc hay hình thức khác (ví/voucher/chuyển khoản)? Nếu cổng thanh toán lỗi thì xử lý ra sao?
- Đề xuất mặc định: ngoài phạm vi giai đoạn 1. Duyệt xong thì tạo lệnh hoàn chuyển Kế toán xử lý, hoàn về phương thức gốc. Yêu cầu chỉ đổi sang "Đã hoàn tiền" khi Kế toán xác nhận.
- Hỏi ai: Product Owner + Kế toán/Tài chính

## Q-004 [HIGH][MISSING] Hoàn toàn bộ đơn hay hoàn một phần/theo sản phẩm
- Nguồn: S-007 (lý do "giao thiếu", "hàng lỗi" thường chỉ liên quan một phần đơn), S-006
- Vì sao quan trọng: quyết định form gửi yêu cầu (có cho chọn sản phẩm/số lượng không) và cách tính số tiền hoàn.
- Câu hỏi: Khách được chọn từng sản phẩm và số lượng cần hoàn, hay mỗi yêu cầu luôn là hoàn toàn bộ đơn? Ai chốt số tiền hoàn cuối cùng, và CSKH có được sửa số tiền không?
- Đề xuất mặc định: khách chọn sản phẩm và số lượng trong đơn, hệ thống tự tính số tiền theo giá đã thanh toán. CSKH được giảm số tiền nhưng không được tăng, và phải ghi lý do.
- Hỏi ai: Trưởng CSKH + Product Owner

## Q-005 [HIGH][AMBIGUITY] Cách tính mốc "7 ngày kể từ ngày giao"
- Nguồn: S-005; model BR-001, AS-04, T-05
- Vì sao quan trọng: đây là rule chặn chính, test giá trị biên phụ thuộc trực tiếp vào câu trả lời.
- Câu hỏi: 7 ngày tính theo ngày lịch hay ngày làm việc? Ngày giao có tính là ngày 0 không? Hạn chót là 23:59:59 ngày thứ 7 theo giờ Việt Nam (UTC+7)? Mốc này áp dụng lúc khách gửi hay lúc duyệt?
- Đề xuất mặc định: ngày lịch. Ngày giao (lúc đơn chuyển sang "Đã giao") là ngày 0, được gửi đến hết 23:59:59 ngày thứ 7, giờ UTC+7. Chỉ kiểm tra lúc khách gửi.
- Hỏi ai: Trưởng CSKH

## Q-006 [HIGH][MISSING] Đơn nào đủ điều kiện gửi yêu cầu hoàn tiền
- Nguồn: S-004, S-005; model AS-05
- Vì sao quan trọng: quyết định khi nào hiển thị nút "Yêu cầu hoàn tiền" và rule validate.
- Câu hỏi: Chỉ đơn có trạng thái "Đã giao" mới được gửi? Đơn COD, đơn trả bằng voucher/điểm, đơn đã hủy, đơn đang đổi trả có được gửi không?
- Đề xuất mặc định: chỉ đơn "Đã giao", đã thanh toán (gồm COD đã thu tiền), không có yêu cầu đổi trả đang mở. Phần trả bằng voucher/điểm thì hoàn lại dưới dạng voucher/điểm.
- Hỏi ai: Trưởng CSKH + Kế toán

## Q-007 [HIGH][MISSING] Phạm vi rule "mỗi đơn chỉ một yêu cầu"
- Nguồn: S-006; model BR-002, AS-02
- Vì sao quan trọng: quyết định ràng buộc dữ liệu và việc khách có bị khóa vĩnh viễn sau một lần bị từ chối hay không.
- Câu hỏi: Nếu yêu cầu bị từ chối hoặc khách tự hủy thì có được gửi lại không? Yêu cầu do CSKH tạo hộ qua hotline có tính vào giới hạn này không?
- Đề xuất mặc định: tính mọi yêu cầu từ mọi kênh. Bị từ chối thì không được gửi lại trên web (phải liên hệ CSKH). Khách tự hủy khi còn "Chờ duyệt" thì được gửi lại nếu vẫn trong hạn 7 ngày.
- Hỏi ai: Trưởng CSKH

## Q-008 [HIGH][UNTESTABLE] SLA cho "xử lý nhanh, khách không phải chờ lâu"
- Nguồn: S-010; model G-05, NFR-01, T-03
- Vì sao quan trọng: không có con số thì không viết được acceptance criteria và không cấu hình được cảnh báo quá hạn.
- Câu hỏi: Thời gian tối đa từ lúc khách gửi đến khi có kết quả duyệt là bao lâu (giờ làm việc hay giờ lịch)? Có tách SLA riêng cho bước CSKH và bước quản lý không?
- Đề xuất mặc định: 95% yêu cầu có kết quả trong 24 giờ làm việc (CSKH 8 giờ, quản lý 16 giờ).
- Hỏi ai: Trưởng CSKH

## Q-009 [MED][CONFLICT] Yêu cầu "xử lý nhanh" va chạm với bước duyệt thêm của quản lý
- Nguồn: S-010 ("xử lý nhanh") với S-009 ("đơn lớn phải có quản lý duyệt")
- Vì sao quan trọng: bước duyệt thứ hai có thể làm vỡ SLA. Cần biết khi quản lý chưa xử lý kịp thì làm gì.
- Câu hỏi: Khi yêu cầu chờ quản lý quá SLA thì có nhắc/escalate (lên ai) hoặc cho quản lý khác duyệt thay không? Có trường hợp tự động duyệt không?
- Đề xuất mặc định: không bao giờ tự động duyệt. Quá SLA thì gửi nhắc cho quản lý và Trưởng CSKH, và bất kỳ ai có vai trò Quản lý CSKH đều được duyệt.
- Hỏi ai: Trưởng CSKH

## Q-010 [MED][MISSING] Vai trò và phân quyền duyệt
- Nguồn: S-008, S-009; model ACT-03, AS-01, T-02
- Vì sao quan trọng: quyết định ma trận quyền (RBAC) và cách chặn tự duyệt.
- Câu hỏi: "Quản lý" có đúng là vai trò Quản lý CSKH không? CSKH nào cũng được duyệt mọi yêu cầu, hay yêu cầu được phân công cho từng người? Quản lý có được làm luôn bước CSKH của cùng một yêu cầu không?
- Đề xuất mặc định: đúng là Quản lý CSKH. Mọi CSKH đều thấy và nhận xử lý được yêu cầu chưa ai nhận. Một người không được duyệt cả hai bước của cùng một yêu cầu.
- Hỏi ai: Trưởng CSKH

## Q-011 [MED][MISSING] Từ chối yêu cầu: lý do và nội dung hiển thị cho khách
- Nguồn: S-008, S-011; model E-01 (kết quả chưa nêu)
- Vì sao quan trọng: quyết định form từ chối và nội dung thông báo gửi khách.
- Câu hỏi: Khi từ chối, CSKH/quản lý có bắt buộc nhập lý do không? Lý do chọn từ danh sách hay nhập tự do? Khách có xem được lý do không?
- Đề xuất mặc định: bắt buộc. Chọn từ danh sách có sẵn kèm ô ghi chú tùy chọn, và khách xem được lý do trên trang đơn hàng cũng như trong thông báo.
- Hỏi ai: Trưởng CSKH

## Q-012 [MED][MISSING] Kênh và thời điểm thông báo cho khách
- Nguồn: S-011; model G-02, BR-006, AS-03
- Vì sao quan trọng: quyết định phần tích hợp email/SMS/push và template thông báo.
- Câu hỏi: Báo qua kênh nào? Chỉ báo khi có kết quả cuối, hay báo cả lúc gửi thành công, lúc chuyển quản lý, lúc đã hoàn tiền? Gửi thông báo lỗi thì có thử lại không?
- Đề xuất mặc định: email + thông báo trong app. Báo 3 lần: gửi thành công, có kết quả duyệt/từ chối, đã hoàn tiền. Gửi lỗi thì thử lại 3 lần, mỗi lần cách 5 phút.
- Hỏi ai: Product Owner

## Q-013 [MED][AMBIGUITY] Danh sách lý do hoàn tiền đầy đủ
- Nguồn: S-007 ("hàng lỗi, sai mô tả, giao thiếu..."); model E-03
- Vì sao quan trọng: "..." không chốt được danh sách giá trị cho dropdown và dữ liệu báo cáo.
- Câu hỏi: Danh sách lý do chính thức gồm những gì? Có mục "Khác" không, và nếu có thì ghi chú có thành bắt buộc không?
- Đề xuất mặc định: Hàng lỗi/hỏng; Sai mô tả; Giao thiếu; Giao sai sản phẩm; Khác. Chọn "Khác" thì ghi chú bắt buộc.
- Hỏi ai: Trưởng CSKH

## Q-014 [MED][MISSING] Ghi chú và bằng chứng đính kèm
- Nguồn: S-007 ("có thể ghi chú thêm")
- Vì sao quan trọng: quyết định validate form và có cần lưu trữ file hay không.
- Câu hỏi: Ghi chú dài tối đa bao nhiêu ký tự? Khách có được (hoặc bắt buộc) đính kèm ảnh/video, nhất là với lý do "hàng lỗi"? Giới hạn số file, dung lượng, định dạng?
- Đề xuất mặc định: ghi chú tối đa 1000 ký tự. Ảnh tùy chọn, tối đa 5 ảnh JPG/PNG, mỗi ảnh <= 5MB.
- Hỏi ai: Trưởng CSKH

## Q-015 [MED][MISSING] Khách hủy hoặc sửa yêu cầu đã gửi
- Nguồn: không có nguồn (thiếu luồng hủy/hoàn tác)
- Vì sao quan trọng: thêm trạng thái và hành động mới, đồng thời ảnh hưởng rule ở Q-007.
- Câu hỏi: Khách có được hủy hoặc sửa yêu cầu sau khi gửi không, và đến thời điểm nào?
- Đề xuất mặc định: được hủy khi yêu cầu còn "Chờ duyệt" và chưa có CSKH nhận xử lý. Không được sửa.
- Hỏi ai: Trưởng CSKH

## Q-016 [MED][MISSING] Xử lý đồng thời và chống gửi trùng
- Nguồn: S-006 ("tránh khách gửi trùng")
- Vì sao quan trọng: không chặn thì bấm đúp hoặc hai CSKH thao tác cùng lúc sẽ tạo dữ liệu sai.
- Câu hỏi: Khi hai CSKH mở cùng một yêu cầu thì xử lý ra sao? Hai lần gửi gần như đồng thời cho cùng một đơn thì xử lý thế nào?
- Đề xuất mặc định: ràng buộc duy nhất theo mã đơn ở tầng DB. Lần gửi thứ hai nhận thông báo "Đơn đã có yêu cầu hoàn tiền". CSKH phải "Nhận xử lý" (khóa) trước khi duyệt, ai thao tác sau thì báo lỗi xung đột.
- Hỏi ai: Tech Lead

## Q-017 [MED][MISSING] Audit log
- Nguồn: không có nguồn
- Vì sao quan trọng: hoàn tiền là nghiệp vụ tài chính, cần truy vết khi có khiếu nại hoặc kiểm toán.
- Câu hỏi: Cần ghi log những hành động nào (gửi, nhận xử lý, duyệt, từ chối, sửa số tiền, hủy), lưu bao lâu, và ai được xem?
- Đề xuất mặc định: ghi mọi thay đổi trạng thái và số tiền (người, thời điểm, giá trị cũ/mới), lưu 5 năm. Quản lý CSKH và Kế toán được xem.
- Hỏi ai: Trưởng CSKH + Kế toán

## Q-018 [MED][MISSING] Kênh hotline sau khi có tính năng mới
- Nguồn: S-003, S-004; model PR-01, G-03
- Vì sao quan trọng: quyết định CSKH có còn cần màn hình tạo yêu cầu hộ khách hay không.
- Câu hỏi: Hotline có tiếp tục nhận yêu cầu hoàn tiền không? Nếu có, CSKH tạo hộ trên cùng hệ thống và áp dụng cùng rule (7 ngày, 1 yêu cầu/đơn) không?
- Đề xuất mặc định: vẫn giữ hotline cho khách không tự thao tác được. CSKH tạo hộ trên cùng luồng và cùng rule, có ghi nhận kênh "Hotline".
- Hỏi ai: Trưởng CSKH

## Q-019 [MED][MISSING] Khách theo dõi trạng thái yêu cầu
- Nguồn: S-004, S-011
- Vì sao quan trọng: quyết định UI trên trang chi tiết đơn và các trạng thái được hiển thị ra ngoài.
- Câu hỏi: Trên trang chi tiết đơn, khách thấy những trạng thái nào (vd: Chờ duyệt, Chờ quản lý duyệt, Đã duyệt, Từ chối, Đã hoàn tiền)? Có lộ cho khách thấy bước "chờ quản lý" không?
- Đề xuất mặc định: chỉ hiển thị 4 trạng thái: Đang xử lý, Đã duyệt, Từ chối, Đã hoàn tiền. Không lộ bước quản lý.
- Hỏi ai: Product Owner

## Q-020 [MED][MISSING] Hành vi và thông báo lỗi khi đơn không đủ điều kiện
- Nguồn: S-005, S-006
- Vì sao quan trọng: tester cần biết nội dung chính xác và cách hiển thị.
- Câu hỏi: Khi quá 7 ngày, đơn đã có yêu cầu, hoặc đơn chưa giao, nút gửi bị ẩn hay hiện nhưng vô hiệu kèm lý do? Nội dung thông báo là gì?
- Đề xuất mặc định: hiện nút ở trạng thái vô hiệu kèm dòng giải thích, ví dụ "Đã quá hạn 7 ngày kể từ ngày giao (dd/mm/yyyy)" hoặc "Đơn này đã có yêu cầu hoàn tiền". Backend cũng kiểm tra lại.
- Hỏi ai: Product Owner

## Q-021 [MED][MISSING] Ai được gửi yêu cầu trên web
- Nguồn: S-004
- Vì sao quan trọng: quyết định yêu cầu xác thực và kiểm tra quyền sở hữu đơn.
- Câu hỏi: Chỉ chủ tài khoản đặt đơn (đã đăng nhập) mới được gửi? Đơn mua không đăng nhập (guest) thì sao?
- Đề xuất mặc định: chỉ chủ đơn đã đăng nhập. Đơn guest đi qua hotline.
- Hỏi ai: Product Owner

## Q-022 [LOW][UNTESTABLE] Chỉ tiêu giảm tải hotline
- Nguồn: S-003 (~400 cuộc/tuần); model G-03, NFR-02
- Vì sao quan trọng: không có chỉ tiêu thì không đo được tính năng thành công hay chưa.
- Câu hỏi: Mục tiêu giảm số cuộc gọi hoàn tiền xuống bao nhiêu, và sau bao lâu kể từ khi go-live?
- Đề xuất mặc định: giảm ít nhất 60% (còn <= 160 cuộc/tuần) sau 3 tháng.
- Hỏi ai: Trưởng CSKH

### LOW khác (rút gọn, dùng đề xuất mặc định nếu không có ý kiến)
- Định dạng ngày/tiền hiển thị: dd/mm/yyyy, VND không có phần thập phân.
- Ngôn ngữ giao diện và thông báo: chỉ tiếng Việt.
- Báo cáo thống kê cho CSKH (số yêu cầu theo lý do/trạng thái): để giai đoạn sau.
- Thời gian lưu ảnh đính kèm: giữ bằng thời gian lưu audit log.

## Tóm tắt

| Loại | HIGH | MED | LOW | Tổng |
|------|------|-----|-----|------|
| CONFLICT | 0 | 1 | 0 | 1 |
| AMBIGUITY | 2 | 1 | 0 | 3 |
| MISSING | 5 | 11 | 0 | 16 |
| UNTESTABLE | 1 | 0 | 1 | 2 |
| **Tổng** | **8** | **13** | **1** | **22** |
