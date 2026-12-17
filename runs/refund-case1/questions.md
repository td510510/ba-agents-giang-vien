# Questions — refund-case1
Hướng dẫn: điền đáp án vào runs/refund-case1/answers.md, mỗi dòng "Q-001: <đáp án>".
- Câu Loại D: có thể gõ "OK" để chấp nhận gợi ý.
- Câu Loại V: BẮT BUỘC ghi giá trị cụ thể ("OK" không được chấp nhận).

Ghi chú: nguồn chỉ có một email (S-001..S-012) nên không có mâu thuẫn giữa các nguồn. Phần lớn rủi ro thuộc loại thiếu thông tin và từ ngữ mơ hồ.

## Q-001 [HIGH][AMBIGUITY][Loại V] Ngưỡng "đơn lớn" cần quản lý duyệt
- Nguồn: S-009 ("Với đơn lớn thì phải có quản lý duyệt")
- Vì sao quan trọng: quyết định yêu cầu nào phải qua thêm một cấp duyệt; không có ngưỡng thì không thể viết quy tắc hay kịch bản kiểm thử.
- Câu hỏi: "Đơn lớn" là từ bao nhiêu tiền trở lên (đúng ngưỡng thì tính lớn hay không)? Tính theo tổng giá trị đơn hay theo số tiền khách xin hoàn?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chưa có cơ sở để đề xuất con số. Các phương án: một mức tiền cố định áp dụng cho mọi đơn / theo số tiền xin hoàn (hợp lý hơn nếu cho hoàn một phần) / mức khác nhau theo nhóm sản phẩm. Cần giá trị cụ thể và cách tính từ nghiệp vụ.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-002 [HIGH][MISSING][Loại D] Thứ tự duyệt giữa CSKH và quản lý với đơn lớn
- Nguồn: S-008, S-009
- Vì sao quan trọng: quyết định luồng xử lý, trạng thái trung gian và ai ra quyết định cuối cùng.
- Câu hỏi: Với đơn lớn, CSKH duyệt trước rồi chuyển quản lý, hay chuyển thẳng cho quản lý? Nếu CSKH đã từ chối thì có cần quản lý xem không? Quyết định của quản lý có phải là quyết định cuối không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] CSKH xem trước; nếu CSKH từ chối thì kết thúc luôn (không cần quản lý); nếu CSKH đồng ý và là đơn lớn thì chuyển Quản lý CSKH, quyết định của quản lý là quyết định cuối.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-003 [HIGH][AMBIGUITY][Loại D] Các kết quả có thể có của bước "duyệt"
- Nguồn: S-008, S-011
- Vì sao quan trọng: "duyệt" chưa nói rõ có từ chối, yêu cầu bổ sung thông tin hay không; ảnh hưởng nội dung thông báo cho khách.
- Câu hỏi: CSKH/quản lý có thể đưa ra những kết quả nào: chấp thuận, từ chối, yêu cầu khách bổ sung thông tin? Khi từ chối có bắt buộc ghi lý do và lý do đó có gửi cho khách không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chỉ hai kết quả: Chấp thuận hoặc Từ chối; từ chối bắt buộc ghi lý do và lý do được gửi kèm thông báo cho khách. Chưa hỗ trợ "yêu cầu bổ sung" ở giai đoạn này.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-004 [HIGH][MISSING][Loại D] Hoàn toàn bộ hay một phần đơn hàng
- Nguồn: S-007 (lý do "giao thiếu"), glossary ("Hoàn tiền toàn phần")
- Vì sao quan trọng: đơn có thể gồm nhiều sản phẩm; lý do "giao thiếu" ngụ ý chỉ hoàn một phần. Ảnh hưởng dữ liệu khách nhập, cách tính "đơn lớn" và quy tắc "mỗi đơn một yêu cầu".
- Câu hỏi: Khách xin hoàn cả đơn hay được chọn từng sản phẩm/số lượng? Số tiền hoàn do hệ thống tính, khách nhập, hay CSKH quyết định? CSKH có được duyệt số tiền thấp hơn số khách xin không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Khách chọn sản phẩm và số lượng muốn hoàn trong một yêu cầu duy nhất; hệ thống tự tính số tiền theo giá đã thanh toán của các sản phẩm đó; CSKH chỉ chấp thuận hoặc từ chối, không sửa số tiền.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-005 [HIGH][MISSING][Loại D] Việc hoàn tiền thực tế sau khi được chấp thuận
- Nguồn: S-008, S-011; glossary (trạng thái "Đã hoàn tiền")
- Vì sao quan trọng: chưa rõ tính năng chỉ dừng ở bước duyệt hay bao gồm cả việc trả tiền cho khách; quyết định trạng thái cuối và thông báo.
- Câu hỏi: Sau khi chấp thuận, tiền được trả về đâu (phương thức thanh toán ban đầu, ví/điểm, chuyển khoản)? Ai/bộ phận nào thực hiện việc trả tiền và hệ thống ghi nhận "Đã hoàn tiền" khi nào? Nếu việc trả tiền thất bại thì xử lý thế nào? Đơn thanh toán khi nhận hàng thì hoàn bằng cách nào?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Hoàn về phương thức thanh toán ban đầu; đơn thanh toán khi nhận hàng thì khách cung cấp tài khoản ngân hàng khi gửi yêu cầu; khi trả tiền thất bại, yêu cầu giữ trạng thái "Đã duyệt" và báo cho CSKH xử lý tay.
- Hỏi ai: Lan Nguyen (Trưởng CSKH) và Kế toán/Tài chính

## Q-006 [HIGH][MISSING][Loại D] Đơn nào được phép gửi yêu cầu hoàn tiền
- Nguồn: S-005; AS-05
- Vì sao quan trọng: điều kiện đủ để khách thấy và dùng được chức năng.
- Câu hỏi: Chỉ đơn ở trạng thái "Đã giao" mới được gửi? Đơn đang giao, đã hủy, đã đổi trả, thanh toán khi nhận hàng có được gửi không? Có nhóm sản phẩm nào không được hoàn không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chỉ đơn ở trạng thái "Đã giao", đã thanh toán, còn trong 7 ngày kể từ ngày giao (S-005) và chưa có yêu cầu hoàn tiền nào (S-006). Không có loại trừ theo nhóm sản phẩm trong giai đoạn này.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-007 [HIGH][AMBIGUITY][Loại D] Cách tính mốc "7 ngày kể từ ngày giao"
- Nguồn: S-005; T-05; AS-04
- Vì sao quan trọng: là giá trị biên kiểm thử chính; sai một ngày sẽ gây khiếu nại.
- Câu hỏi: 7 ngày lịch hay ngày làm việc? Ngày giao tính là ngày 0 hay ngày 1? Hết hạn vào thời điểm nào trong ngày, theo giờ nào? Mốc xét tại lúc khách gửi hay lúc CSKH duyệt?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] 7 ngày lịch, ngày giao là ngày 0, hạn chót hết 23:59 ngày thứ 7 sau ngày giao theo giờ Việt Nam; chỉ xét tại thời điểm khách gửi, yêu cầu đã gửi đúng hạn vẫn được xử lý dù CSKH duyệt sau mốc.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-008 [HIGH][AMBIGUITY][Loại D] "Mỗi đơn chỉ một yêu cầu" khi yêu cầu bị từ chối hoặc bị hủy
- Nguồn: S-006; AS-02
- Vì sao quan trọng: quyết định khách có cơ hội gửi lại hay không; ảnh hưởng trực tiếp lượng cuộc gọi hotline.
- Câu hỏi: Nếu yêu cầu bị từ chối (hoặc khách tự hủy), khách có được gửi yêu cầu mới cho cùng đơn không? Khách có được tự hủy hoặc sửa yêu cầu sau khi gửi không, và đến lúc nào?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Một đơn chỉ có một yêu cầu bất kể kết quả, không gửi lại sau khi bị từ chối (khách muốn khiếu nại thì liên hệ hotline). Khách được tự hủy khi yêu cầu còn ở trạng thái "Mới"; sau khi hủy cũng không được gửi lại. Không cho sửa sau khi gửi.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-009 [HIGH][MISSING][Loại D] Danh sách trạng thái và trạng thái cuối của yêu cầu
- Nguồn: S-008, S-009, S-011; glossary (Mới → Đang xử lý → Đã duyệt / Từ chối → Đã hoàn tiền)
- Vì sao quan trọng: glossary chưa có trạng thái cho bước chờ quản lý duyệt và cho trường hợp khách hủy.
- Câu hỏi: Có dùng danh sách trạng thái của glossary không? Có thêm trạng thái "Chờ quản lý duyệt" và "Đã hủy" không? Trạng thái nào là trạng thái cuối, và khách thấy được những trạng thái nào?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Mới → Đang xử lý → (Chờ quản lý duyệt, nếu là đơn lớn) → Đã duyệt / Từ chối → Đã hoàn tiền; thêm "Đã hủy". Trạng thái cuối: Từ chối, Đã hủy, Đã hoàn tiền. Khách thấy tất cả trạng thái trên trang chi tiết đơn.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-010 [HIGH][MISSING][Loại D] Khách có phải trả lại hàng không
- Nguồn: S-007 (lý do hàng lỗi, sai mô tả); chưa nguồn nào nêu
- Vì sao quan trọng: nếu phải trả hàng thì quy trình có thêm bước gửi trả/nhận hàng trước khi hoàn tiền, thay đổi đáng kể phạm vi.
- Câu hỏi: Với lý do hàng lỗi/sai mô tả, khách có phải gửi trả hàng trước khi được hoàn tiền không? Nếu có, việc trả hàng có nằm trong phạm vi tính năng này không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Giai đoạn này chỉ hoàn tiền, không bao gồm luồng trả hàng; nếu CSKH cần thu hồi hàng thì xử lý ngoài hệ thống như hiện nay.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-011 [HIGH][UNTESTABLE][Loại V] Thời hạn xử lý ("xử lý nhanh, không phải chờ lâu")
- Nguồn: S-010; NFR-01; T-03
- Vì sao quan trọng: không có thời hạn thì không kiểm thử được và không biết khi nào cần nhắc/chuyển cấp.
- Câu hỏi: CSKH phải ra quyết định trong bao lâu kể từ khi khách gửi? Quản lý phải duyệt trong bao lâu? Tính theo giờ làm việc hay giờ lịch? Quá hạn thì hệ thống làm gì (nhắc ai, chuyển cho ai)? Việc trả tiền sau duyệt mất tối đa bao lâu?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chưa có cơ sở để đề xuất con số. Các phương án: một thời hạn chung cho cả quy trình / thời hạn riêng cho từng cấp duyệt / chỉ theo dõi và báo cáo, không ràng buộc. Cần giá trị cụ thể từ nghiệp vụ.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-012 [MED][MISSING][Loại D] Thông báo cho khách: kênh, thời điểm, nội dung
- Nguồn: S-011; AS-03
- Vì sao quan trọng: "được báo khi có kết quả" chưa nói qua kênh nào và có báo các mốc khác không.
- Câu hỏi: Báo qua kênh nào? Chỉ báo kết quả cuối hay cả khi tiếp nhận yêu cầu và khi tiền đã được hoàn? Thông báo gồm những thông tin gì?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Email và cập nhật trạng thái trên trang chi tiết đơn; báo ở 3 mốc: đã tiếp nhận, kết quả duyệt (kèm lý do nếu từ chối và số tiền nếu chấp thuận), đã hoàn tiền.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-013 [MED][AMBIGUITY][Loại D] Danh sách lý do hoàn tiền đầy đủ
- Nguồn: S-007 ("hàng lỗi, sai mô tả, giao thiếu...")
- Vì sao quan trọng: "..." để mở danh sách; cần danh sách chốt để xây dựng và kiểm thử.
- Câu hỏi: Danh sách lý do chính thức gồm những gì? Có lựa chọn "Khác" không, và khi chọn "Khác" thì ghi chú có bắt buộc không? Khách chọn một hay nhiều lý do?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chọn đúng một lý do trong: Hàng lỗi, Sai mô tả, Giao thiếu, Khác; chọn "Khác" thì bắt buộc ghi chú. CSKH tự thêm/bớt lý do được mà không cần thay đổi hệ thống.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-014 [MED][MISSING][Loại D] Ảnh/bằng chứng kèm yêu cầu
- Nguồn: chưa nguồn nào nêu (S-007 chỉ nói lý do và ghi chú)
- Vì sao quan trọng: CSKH cần căn cứ để duyệt hàng lỗi/sai mô tả; nếu không có, có thể phải gọi lại khách, làm mất ý nghĩa giảm tải hotline.
- Câu hỏi: Khách có được (hoặc bắt buộc) đính kèm ảnh/video không? Bắt buộc với những lý do nào?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Cho phép đính kèm ảnh; bắt buộc với lý do "Hàng lỗi" và "Sai mô tả". (Nếu đồng ý, cần trả lời thêm giới hạn số lượng/dung lượng — xem mục LOW.)
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-015 [MED][MISSING][Loại D] Kênh sử dụng và yêu cầu tạo qua hotline
- Nguồn: S-003, S-004
- Vì sao quan trọng: chưa rõ áp dụng trên web, ứng dụng hay cả hai; hotline có còn nhận yêu cầu không và có chung quy tắc "một yêu cầu/đơn" không.
- Câu hỏi: Khách gửi được trên web, ứng dụng hay cả hai? Khách mua không đăng nhập có gửi được không? Hotline có còn tiếp nhận và CSKH có tạo yêu cầu thay khách trên cùng hệ thống không? Yêu cầu tạo qua hotline có tính vào giới hạn một yêu cầu/đơn không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Web và ứng dụng, chỉ khách đã đăng nhập; hotline vẫn nhận, CSKH tạo yêu cầu thay khách trong cùng hệ thống và áp dụng chung mọi quy tắc (7 ngày, một yêu cầu/đơn).
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-016 [MED][AMBIGUITY][Loại D] Vai trò "quản lý" và phân quyền duyệt
- Nguồn: S-009; AS-01; T-02
- Vì sao quan trọng: cần biết ai được duyệt đơn lớn, và nếu quản lý vắng mặt thì yêu cầu có bị tắc không.
- Câu hỏi: "Quản lý" là Quản lý CSKH hay vai trò khác (ví dụ kế toán)? Bất kỳ quản lý nào cũng duyệt được hay phải đúng người phụ trách? Có ủy quyền khi vắng mặt không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Là Quản lý CSKH (theo glossary); bất kỳ Quản lý CSKH nào cũng duyệt được; không cần cơ chế ủy quyền riêng.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-017 [MED][MISSING][Loại D] Phân công giữa các nhân viên CSKH và xử lý trùng
- Nguồn: S-008
- Vì sao quan trọng: nhiều CSKH cùng làm có thể xử lý trùng một yêu cầu hoặc bỏ sót.
- Câu hỏi: Yêu cầu được chia cho từng CSKH hay để chung một danh sách ai rảnh thì nhận? Nếu hai người cùng mở một yêu cầu thì sao? CSKH có xem được mọi yêu cầu không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Một danh sách chung; CSKH bấm nhận xử lý thì yêu cầu chuyển sang "Đang xử lý" và người khác không thao tác được; mọi CSKH đều xem được tất cả yêu cầu.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-018 [MED][MISSING][Loại D] Cách tính số tiền hoàn khi có giảm giá, mã khuyến mãi, phí vận chuyển
- Nguồn: chưa nguồn nào nêu; glossary ("đã trừ phí nếu có")
- Vì sao quan trọng: quyết định số tiền khách nhận và việc so với ngưỡng "đơn lớn".
- Câu hỏi: Số tiền hoàn tính theo giá sau giảm giá? Mã khuyến mãi/điểm thưởng đã dùng có được trả lại không? Phí vận chuyển có được hoàn không? "Đã trừ phí" là phí gì? Làm tròn thế nào?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Hoàn theo số tiền khách thực trả cho sản phẩm (đã trừ giảm giá, chia đều giảm giá đơn theo tỷ lệ giá sản phẩm); không trả lại mã khuyến mãi; không hoàn phí vận chuyển trừ khi hoàn toàn bộ đơn; làm tròn đến đồng.
- Hỏi ai: Kế toán/Tài chính, Lan Nguyen (Trưởng CSKH)

## Q-019 [MED][MISSING][Loại D] Bảo vệ dữ liệu cá nhân của khách
- Nguồn: chưa nguồn nào nêu
- Vì sao quan trọng: yêu cầu hoàn tiền chứa thông tin liên hệ, có thể có thông tin tài khoản ngân hàng (nếu hoàn qua chuyển khoản) và ảnh do khách tải lên.
- Câu hỏi: CSKH và quản lý được xem đầy đủ những thông tin gì của khách? Thông tin tài khoản ngân hàng/thẻ có cần che một phần không? Có quy định pháp lý về dữ liệu cá nhân nào phải tuân thủ cho tính năng này?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] CSKH/quản lý xem đầy đủ tên, số điện thoại, nội dung yêu cầu; số tài khoản/thẻ chỉ hiện 4 số cuối; tuân theo quy định bảo vệ dữ liệu cá nhân hiện hành của Việt Nam (pháp chế xác nhận cụ thể).
- Hỏi ai: Pháp chế / Bảo mật thông tin, Lan Nguyen (Trưởng CSKH)

## Q-020 [MED][MISSING][Loại D] Lịch sử thao tác (ai làm gì, khi nào)
- Nguồn: chưa nguồn nào nêu
- Vì sao quan trọng: cần truy vết khi khách khiếu nại hoặc khi kiểm tra quyết định hoàn tiền (liên quan tiền).
- Câu hỏi: Có cần lưu lịch sử mỗi lần đổi trạng thái (người thực hiện, thời điểm, kết quả, lý do) không? Ai được xem lịch sử này?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Lưu mọi lần tạo, nhận xử lý, duyệt, từ chối, hủy, hoàn tiền kèm người thực hiện, thời điểm và lý do; CSKH và Quản lý CSKH xem được, khách chỉ thấy trạng thái và thời điểm.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-021 [MED][MISSING][Loại V] Thời gian lưu lịch sử và dữ liệu yêu cầu hoàn tiền
- Nguồn: chưa nguồn nào nêu
- Vì sao quan trọng: ảnh hưởng nghĩa vụ đối soát, khiếu nại và quy định dữ liệu cá nhân.
- Câu hỏi: Lịch sử thao tác, nội dung yêu cầu và ảnh đính kèm được lưu trong bao lâu? Sau đó xóa hay ẩn danh?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chưa có cơ sở để đề xuất con số. Các phương án: theo thời hạn lưu chứng từ kế toán / theo thời hạn khiếu nại của khách / lưu riêng ngắn hơn cho ảnh đính kèm. Cần giá trị cụ thể từ nghiệp vụ/pháp chế.
- Hỏi ai: Pháp chế, Kế toán/Tài chính

## Q-022 [MED][MISSING][Loại D] Khách thấy gì khi không đủ điều kiện gửi yêu cầu
- Nguồn: S-004, S-005, S-006
- Vì sao quan trọng: nếu khách không biết vì sao không gửi được, họ sẽ gọi hotline, đi ngược mục tiêu giảm tải (S-003).
- Câu hỏi: Khi đơn quá 7 ngày, chưa giao, hoặc đã có yêu cầu, khách có được thông báo lý do cụ thể không? Khi đã có yêu cầu, khách có xem được trạng thái và nội dung yêu cầu đó không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Có, khách luôn thấy lý do cụ thể không gửi được (quá hạn kèm ngày hết hạn / đơn chưa giao / đã có yêu cầu) và xem được trạng thái, nội dung yêu cầu đã gửi.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Q-023 [MED][MISSING][Loại D] Yêu cầu đã tạo qua hotline trước khi có tính năng
- Nguồn: S-003, S-006
- Vì sao quan trọng: đơn đã được CSKH nhập tay yêu cầu hoàn tiền trước đó có thể bị khách gửi trùng trên trang đơn hàng.
- Câu hỏi: Các yêu cầu đã nhập tay trước ngày ra mắt có được tính là "đã có yêu cầu" cho đơn đó không?
- Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Có; đơn đã có yêu cầu nhập tay thì khách không gửi thêm được và thấy trạng thái yêu cầu cũ.
- Hỏi ai: Lan Nguyen (Trưởng CSKH)

## Câu hỏi LOW (rút gọn)
- Q-024 [LOW][MISSING][Loại V] Giới hạn độ dài ghi chú của khách và lý do từ chối của CSKH (số ký tự tối đa). Phương án: một giới hạn chung / giới hạn riêng cho từng ô. Hỏi: Lan Nguyen.
- Q-025 [LOW][MISSING][Loại V] Nếu cho đính kèm ảnh (Q-014): số ảnh tối đa, dung lượng tối đa mỗi ảnh, định dạng chấp nhận. Hỏi: Lan Nguyen.
- Q-026 [LOW][MISSING][Loại D] Khách bấm gửi hai lần liên tiếp hoặc gửi đồng thời trên hai thiết bị. Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Chỉ yêu cầu đầu tiên được ghi nhận, lần sau báo "đơn đã có yêu cầu" (theo S-006). Hỏi: Lan Nguyen.
- Q-027 [LOW][MISSING][Loại D] CSKH/quản lý có thể đổi quyết định sau khi đã chấp thuận/từ chối không. Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Không; quyết định là cuối, mọi điều chỉnh xử lý ngoài hệ thống. Hỏi: Lan Nguyen.
- Q-028 [LOW][MISSING][Loại D] Ngày giao bị cập nhật lại (ví dụ đơn vị vận chuyển sửa trạng thái) thì mốc 7 ngày tính lại không. Gợi ý: [ĐỀ XUẤT - chưa xác nhận] Tính theo ngày giao mới nhất tại thời điểm khách gửi. Hỏi: Lan Nguyen.

## Tóm tắt

| Loại lỗi | HIGH | MED | LOW | Tổng |
|----------|------|-----|-----|------|
| CONFLICT | 0 | 0 | 0 | 0 |
| AMBIGUITY | 4 (Q-001, Q-003, Q-007, Q-008) | 2 (Q-013, Q-016) | 0 | 6 |
| MISSING | 6 (Q-002, Q-004, Q-005, Q-006, Q-009, Q-010) | 10 (Q-012, Q-014, Q-015, Q-017..Q-023) | 5 (Q-024..Q-028) | 21 |
| UNTESTABLE | 1 (Q-011) | 0 | 0 | 1 |
| **Tổng** | **11** | **12** | **5** | **28** |

| Loại câu hỏi | Số lượng |
|--------------|----------|
| Loại V (bắt buộc giá trị cụ thể) | 5 (Q-001, Q-011, Q-021, Q-024, Q-025) |
| Loại D (có thể trả lời "OK") | 23 |
