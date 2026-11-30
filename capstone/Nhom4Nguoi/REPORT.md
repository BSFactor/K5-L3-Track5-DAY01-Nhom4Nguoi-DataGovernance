# Báo cáo nhóm · Mổ xẻ một sự cố

Báo cáo mổ xẻ sự cố của nhóm Nhom4Nguoi. Mỗi kết luận trỏ tới một chi tiết có ngày hoặc nguồn trong hồ sơ. Chấm theo [`Rubric.md`](../../Rubric.md).

- **Nhóm:** Nhom4Nguoi
- **Thành viên:**
    - Nguyễn Nam Khánh - 2A202603871
    - Hồ Đức Mạnh - 2A202603609
    - Nguyễn Tuấn Kiệt - 2A202603417
    - Bùi Ngọc Vũ - 2A202603463
- **Ca được giao:** Ca 3 · Robodebt (Chính phủ Úc, 2015–2019)

> [!TIP]
> **Viết theo lối "không đổ lỗi"** (blameless): tìm quyết định và quy trình còn thiếu, không tìm người để trách. Ghi chức danh, không ghi tên người.

## Tóm tắt cho lãnh đạo (viết sau cùng, tối đa 3 câu)

Người đọc chỉ đọc phần này vẫn phải biết chuyện gì xảy ra và cần làm gì. Đưa kết luận lên đầu, chi tiết để ở dưới.

- **Kết luận:** Sự cố Robodebt xảy ra vì không có quyết định từ chối phê duyệt công thức `income averaging` trái luật trước khi triển khai (2015) và không có quyết định đình chỉ hệ thống dù đã có cảnh báo pháp lý từ 11/2014 và hủy nợ tại AAT từ 2017.
- **Con số đáng chú ý nhất:** Hệ thống chạy 4 năm (2015–2019), buộc nhà nước hoàn trả 746 triệu AUD cho khoảng 381.000 người, xóa/giảm tổng cộng 1,751 tỷ AUD nợ, kèm ước đoán 100–300 triệu AUD chi phí làm lại.
- **Đề nghị:** Giám đốc Chính sách Trợ cấp phê duyệt bộ ca kiểm thử quy tắc tính nợ (Thẻ 1) trước ngày 15/12/2026 để chặn công thức trái luật ngay tại cổng phát hành.

## Dòng thời gian

Từ lúc lỗi bắt đầu đến lúc được phát hiện và xử lý. **Thời gian phát hiện / kéo dài:** cảnh báo pháp lý nội bộ có từ tháng 11/2014 (trước khi triển khai), nhưng hệ thống vẫn chạy suốt **4 năm (2015–2019)** mới bị dừng chính thức; đến ngày 07/07/2023 (sau 8 năm) Ủy ban Hoàng gia mới công bố báo cáo tổng kết.

| Ngày | Sự kiện | Ai thấy hoặc làm (chức danh) | Nguồn (tệp, dòng, mã D) |
|---|---|---|---|
| 11/2014 | Cảnh báo pháp lý nội bộ: chia bình quân thu nhập năm từ cơ quan thuế (ATO) không phù hợp *Social Security Act 1991* | Cố vấn pháp lý nội bộ, Bộ Dịch vụ Xã hội (DSS) | Royal Commission into the Robodebt Scheme, *Report* (07/07/2023) |
| 2015 | **Lỗi bắt đầu:** Triển khai hệ thống tự động tính nợ trợ cấp bằng trung bình thu nhập (`income averaging`), trái với luật tính theo thu nhập thực từng kỳ | Lãnh đạo chương trình, Bộ Dịch vụ Nhân sinh (DHS) | `docs/ho-so-ca/robodebt.md`, dòng 1, 3 (D1, D2, D3) |
| 2017 | Tòa Phúc thẩm Hành chính (AAT) bắt đầu hủy các khoản nợ tính bằng trung bình thu nhập, nhưng hệ thống tự động không bị dừng | Thẩm phán hành chính (AAT) & Cấp quản lý khiếu nại (DHS) | Royal Commission into the Robodebt Scheme, *Report* (07/07/2023) |
| 09–11/2019 | **Được phát hiện chính thức & dừng hệ thống:** Tổng cố vấn pháp lý Liên bang kết luận công thức trái luật (09/2019); trước vụ kiện tại Tòa án Liên bang (*Amato*), chính phủ chấm dứt cơ chế `income averaging` (11/2019) | Tổng cố vấn pháp lý Liên bang; Thứ trưởng Thường trực Bộ Dịch vụ Nhân sinh | `docs/ho-so-ca/robodebt.md`, dòng 1, 3 (D1, D4); Royal Commission *Report* (07/07/2023) |
| 2020–2021 | **Được xử lý hậu quả:** Hoàn trả 746 triệu AUD cho khoảng 381.000 người; tổng nợ bị xóa hoặc giảm đạt 1,751 tỷ AUD (đã gồm khoản hoàn) | Lãnh đạo Cơ quan Dịch vụ Úc / Chính phủ Liên bang | `docs/ho-so-ca/robodebt.md`, dòng 5 (D5) |
| 07/07/2023 | Ủy ban Hoàng gia công bố báo cáo cuối cùng, kết luận cơ chế là *"crude and cruel"*, không công bằng và không hợp pháp; ban hành 57 khuyến nghị | Ủy viên trưởng Ủy ban Hoàng gia Robodebt | `docs/ho-so-ca/robodebt.md`, dòng 7, 9 (D6, D7) |

## Phần A · Phiếu mổ xẻ

| # | Câu hỏi | Trả lời | Bằng chứng (tệp, ngày, dòng, mã D) |
|---|---|---|---|
| 1 | Tóm tắt sự cố trong một câu | Từ 2015 đến 2019, hệ thống tự động Robodebt của Chính phủ Úc tính nợ trợ cấp bằng công thức trung bình thu nhập trái luật, buộc nhà nước hoàn trả 746 triệu AUD cho khoảng 381.000 người và xóa/giảm tổng cộng 1,751 tỷ AUD nợ. | `docs/ho-so-ca/robodebt.md`, 2015–2019 & 07/07/2023, dòng 1, 3, 5 (D1, D2, D5) |
| 2 | Lỗi gì tồn tại? | Hệ thống tự động tính nợ trợ cấp bằng cách lấy trung bình thu nhập cả năm (`income averaging`) chia đều cho từng kỳ, trong khi luật quy định tính theo thu nhập thực của từng kỳ. Lỗi nằm ở quy tắc nghiệp vụ và dữ liệu đầu vào trái luật được tự động hóa, không phải lỗi lập trình. | `docs/ho-so-ca/robodebt.md`, dòng 3, 11 (D2, D3, D7) |
| 3 | Ai đã thấy, khi nào? | Theo hồ sơ trong repo, cách tính trái luật đã chạy nhiều năm (2015–2019) trước khi bị dừng và Ủy ban Hoàng gia (07/07/2023) kết luận không hợp pháp. Đối chiếu báo cáo gốc ngày 07/07/2023: cố vấn pháp lý nội bộ Bộ Dịch vụ Xã hội đã cảnh báo từ tháng 11/2014; Tòa Phúc thẩm Hành chính (AAT) nhiều lần hủy nợ từ năm 2017; Tổng cố vấn pháp lý Liên bang kết luận trái luật vào tháng 9/2019. | `docs/ho-so-ca/robodebt.md`, 2015–2019 & 07/07/2023, dòng 1, 3, 7, 9 (D1, D4, D6); Royal Commission *Report* (07/07/2023) |
| 4 | Quyết định nào đã không được ra? | **Chuỗi đứt ở bước 3 — hai quyết định quản trị không được ra:** (1) **Quyết định từ chối phê duyệt (chặn triển khai)** công thức tính nợ bằng trung bình thu nhập khi chưa có xác nhận hợp pháp khớp với luật tính theo thu nhập thực từng kỳ; và (2) **Quyết định chính thức đình chỉ (dừng phát hành thông báo nợ tự động)** ngay khi có cảnh báo pháp lý và các quyết định hủy nợ, thay vì để chạy suốt 4 năm (2015–2019). | `docs/ho-so-ca/robodebt.md`, 2015–2019 & 07/07/2023, dòng 3, 7 (D2, D3, D4, D6) |
| 5 | Vai trò nào lẽ ra phải ra quyết định đó (owner, steward, custodian, consumer)? Ghi một chức danh và lý do | **Vai trò: Owner.** **Chức danh:** Thứ trưởng Thường trực Bộ Dịch vụ Nhân sinh (Secretary of the Department of Human Services), với sự thẩm định pháp lý bắt buộc từ Giám đốc Pháp chế và phối hợp chính sách từ Thứ trưởng Bộ Dịch vụ Xã hội. **Lý do:** Đây là người đứng đầu nghiệp vụ sở hữu quy trình và dữ liệu tính/thu hồi nợ trợ cấp, chịu trách nhiệm giải trình cao nhất về tính hợp pháp của đầu ra và có thẩm quyền phê duyệt triển khai hoặc ký lệnh dừng hệ thống, không phải đội CNTT vận hành (Custodian). | `docs/ho-so-ca/robodebt.md`, dòng 3, 7, 11 (D2, D3, D6, D7) |
| 6 | Gần với kiểu hỏng nào trong 5 kiểu? Dấu hiệu nào lẽ ra đo được từ trước? | **Kiểu 2 · Chính sách không ai thực thi** (quy định pháp luật về tính trợ cấp theo thu nhập thực từng kỳ đã có rõ ràng trên văn bản, nhưng không có cơ chế buộc quy tắc hệ thống tự động tuân thủ; kèm yếu tố phụ của Kiểu 4 · Không đo được ở khâu theo dõi hậu kiểm). **Dấu hiệu đo được từ trước:** (1) Trạng thái thẩm định pháp lý của công thức `income averaging` chưa đạt (thiếu xác nhận khớp luật, có cảnh báo nội bộ từ 11/2014); (2) Tỷ lệ hồ sơ nợ bị khiếu nại và hủy/điều chỉnh tại AAT tăng liên tục từ 2017 cùng quy mô ảnh hưởng lên tới ~381.000 người. | `docs/ho-so-ca/robodebt.md`, dòng 3, 5, 7 (D2, D3, D5, D6); 5 kiểu ở `docs/lab/lab-ngay-1.html`, dòng 423–430 |
| 7 | Thiệt hại theo 3 loại: trực tiếp, làm lại, cơ hội bị lỡ (ước đoán ghi khoảng và giả định) | • **Thiệt hại trực tiếp:** Hoàn trả **746 triệu AUD** cho khoảng **381.000 người**; tổng nợ bị xóa hoặc giảm là **1,751 tỷ AUD** *(đã gồm khoản hoàn 746 triệu AUD, không cộng dồn)*. Theo báo cáo gốc 2023, có thêm **112 triệu AUD** bồi thường thỏa thuận kiện tập thể ban đầu.<br>• **Chi phí làm lại:** Chi phí rà soát và hoàn tiền cho ~381.000 hồ sơ, chi phí pháp lý/kiện tụng, vận hành Ủy ban Hoàng gia (57 khuyến nghị) và cải tổ hệ thống — **ước đoán: 100–300 triệu AUD** *(giả định: 200–500 AUD/hồ sơ hành chính × 381.000 hồ sơ ≈ 76–190 triệu AUD + 30–100 triệu AUD chi phí pháp lý và vận hành Ủy ban Hoàng gia)*.<br>• **Cơ hội bị lỡ:** **Chưa định lượng thành tiền do hồ sơ không công bố số liệu** *(ghi nhận tổn thất phi tài chính có bằng chứng: suy giảm nghiêm trọng niềm tin công chúng, tổn thương tâm lý/tài chính với ~381.000 người dân, và lãng phí 4 năm nguồn lực hành chính lẽ ra dùng thu hồi nợ hợp pháp)*. | `docs/ho-so-ca/robodebt.md`, 07/07/2023, dòng 5, 7 (D5, D6, D7); Royal Commission *Report* (07/07/2023) |

## Phần B · Thẻ kiểm soát

### Thẻ 1

| Mục | Nội dung |
|---|---|
| Tên kiểm soát | Kiểm thử quy tắc tính nợ trước khi phát hành |
| Đặt ở đâu | Cổng phát hành phiên bản mới của quy tắc tính nợ trợ cấp. |
| Ngưỡng hoặc điều kiện | 100% ca kiểm thử bắt buộc phải khớp kết quả chuẩn theo từng kỳ. Bộ ca có hai hồ sơ giả lập cùng tổng thu nhập năm nhưng khác phân bố theo kỳ, với kết quả nợ dự kiến khác nhau, và một hồ sơ chỉ có tổng thu nhập năm phải được chuyển sang rà soát. |
| Người ký (một chức danh) | Giám đốc Chính sách Trợ cấp, phê duyệt bộ ca kiểm thử và kết quả chuẩn theo phiên bản. |
| Tự động thế nào | Chạy bộ ca mỗi lần phát hành quy tắc. Tự chặn phát hành nếu có ca sai, ca không chạy hoặc thiếu phê duyệt cho bộ ca đang dùng. |
| Bằng chứng để lại | Báo cáo kiểm thử ghi phiên bản quy tắc, phiên bản bộ ca, kết quả kỳ vọng và thực tế, thời điểm chạy, trạng thái chặn và mã bản ghi phê duyệt. |
| Đáng làm không (chi phí × số lần chạy so với xác suất × thiệt hại; giả định) | Giả định 400 AUD/lần × 12 lần = 4.800 AUD/năm. Với xác suất 10% mỗi năm có lỗi quy tắc thuộc phạm vi kiểm thử và 100.000 AUD thiệt hại có thể tránh nếu chặn được, lợi ích kỳ vọng là 10.000 AUD/năm. Đáng làm theo các giả định này. |

### Thẻ 2

| Mục | Nội dung |
|---|---|
| Tên kiểm soát | Kiểm tra bằng chứng thu nhập trước khi gửi thông báo nợ |
| Đặt ở đâu | Sau khi tính khoản nợ dự kiến, trước khi chuyển thông báo sang hàng đợi gửi. |
| Ngưỡng hoặc điều kiện | 100% kỳ dùng để xác lập khoản nợ phải có bản ghi thu nhập thực tế từ nguồn được phê duyệt và khớp với kỳ đang xét. Chỉ cần thiếu bằng chứng ở một kỳ thì hồ sơ không đủ điều kiện gửi tự động. |
| Người ký (một chức danh) | Giám đốc Vận hành Trợ cấp, phê duyệt danh sách nguồn và điều kiện gửi. |
| Tự động thế nào | Đối chiếu nguồn và kỳ thu nhập cho từng hồ sơ. Nếu không đạt hoặc phép kiểm tra gặp lỗi, giữ thông báo và mở phiếu rà soát. Chỉ đưa lại vào hàng đợi sau khi hồ sơ đạt lần kiểm tra tiếp theo. |
| Bằng chứng để lại | Nhật ký ghi mã hồ sơ nội bộ, kỳ không đạt, lý do giữ, thời điểm kiểm tra, phiên bản quy tắc và mã phiếu rà soát. |
| Đáng làm không | Giả định 500 AUD/lô × 52 lô = 26.000 AUD/năm, đã tính công rà soát phát sinh. Với xác suất 20% mỗi năm có lô thiếu bằng chứng và 200.000 AUD thiệt hại có thể tránh nếu giữ được các thông báo đó, lợi ích kỳ vọng là 40.000 AUD/năm. Đáng làm theo các giả định này. |

### Thẻ 3

| Mục | Nội dung |
|---|---|
| Tên kiểm soát | Tự động tạm dừng thông báo nợ khi có tín hiệu cách tính trái luật |
| Đặt ở đâu | Khâu theo dõi sau phát hành; cờ tạm dừng nằm ở hàng đợi gửi thông báo nợ, áp theo phiên bản quy tắc. |
| Ngưỡng hoặc điều kiện | Tạm dừng khi gặp một trong ba điều kiện: (1) có 1 quyết định của AAT, tòa án hoặc 1 ý kiến pháp lý chính thức kết luận hay cảnh báo cách tính không phù hợp luật; (2) trong 30 ngày gần nhất, trên 5% hồ sơ đã giải quyết khiếu nại bị hủy hoặc điều chỉnh nợ do cách tính (xét khi có từ 20 hồ sơ); (3) dữ liệu theo dõi không cập nhật quá 24 giờ. Các mức 5%, 20 hồ sơ và 24 giờ là giả định của nhóm. |
| Người ký (một chức danh) | Thứ trưởng Thường trực Bộ Dịch vụ Nhân sinh, phê duyệt ngưỡng và lệnh mở lại. |
| Tự động thế nào | Quyết định khiếu nại và ý kiến pháp lý phải được nhập vào hệ thống, có trường bắt buộc "liên quan đến cách tính". Hệ thống kiểm tra ngay khi có bản ghi mới và ít nhất mỗi ngày một lần. Chạm điều kiện thì tự khóa việc gửi thông báo của phiên bản quy tắc liên quan và mở phiếu sự cố. Hệ thống cũng khóa gửi nếu phép kiểm tra bị lỗi. Chỉ mở khóa khi có lệnh đã ký, nguyên nhân đã được xử lý và bộ kiểm thử ở Thẻ 1 đạt 100%. |
| Bằng chứng để lại | Nhật ký ghi điều kiện bị chạm, mã quyết định hoặc ý kiến pháp lý, tỷ lệ cùng tử số và mẫu số, phiên bản quy tắc, thời điểm khóa và mở, số thông báo bị giữ, mã phiếu sự cố và bản ghi lệnh mở lại. |
| Đáng làm không | Giả định 100 AUD/lần × 365 lần = 36.500 AUD/năm (gồm vận hành và công phân loại quyết định), cộng 20.000 AUD/năm chi phí dự phòng cho tạm dừng nhầm, tổng 56.500 AUD/năm. Với xác suất 10% mỗi năm có cách tính trái luật lọt qua Thẻ 1 và Thẻ 2, và 1.000.000 AUD thiệt hại có thể tránh nhờ dừng sớm, lợi ích kỳ vọng là 100.000 AUD/năm. Đáng làm theo các giả định này; điểm hòa vốn là xác suất 5,65% mỗi năm. |

## Đề xuất của nhóm

Kiểm soát nhóm đề cử là "rẻ nhất mà vẫn chặn được sự cố", và lý do (một đoạn ngắn):

Nhóm đề cử **Thẻ 1 — Kiểm thử quy tắc tính nợ trước khi phát hành** là kiểm soát rẻ nhất mà vẫn chặn được sự cố: chi phí ước tính chỉ 4.800 AUD/năm (400 AUD/lần × 12 lần), thấp hơn nhiều so với Thẻ 2 (26.000 AUD/năm) và Thẻ 3 (56.500 AUD/năm), nhưng chặn được nguyên nhân gốc rễ ngay tại cổng phát hành trước khi công thức `income averaging` đi vào vận hành và tạo ra hàng trăm nghìn thông báo nợ trái luật.

| Việc cần làm | Chủ trì (một chức danh) | Hạn | Ưu tiên (cao, vừa, thấp) |
|---|---|---|---|
| Xây dựng và phê duyệt bộ ca kiểm thử chuẩn khớp luật theo kỳ (Thẻ 1) | Giám đốc Chính sách Trợ cấp | 15/12/2026 | cao |
| Tích hợp cổng kiểm thử tự động chặn phát hành khi có ca sai | Trưởng nhóm Kỹ thuật Hệ thống Trợ cấp | 22/12/2026 | cao |
| Triển khai đối soát bằng chứng thu nhập thực tế trước khi gửi (Thẻ 2) | Giám đốc Vận hành Trợ cấp | 31/12/2026 | vừa |
| Thiết lập cơ chế tự động tạm dừng khi có cảnh báo pháp lý/tỷ lệ hủy > 5% (Thẻ 3) | Thứ trưởng Thường trực Bộ Dịch vụ Nhân sinh | 15/01/2027 | vừa |
