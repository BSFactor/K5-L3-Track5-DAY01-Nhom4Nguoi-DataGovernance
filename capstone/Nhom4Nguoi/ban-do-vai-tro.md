# Bản đồ vai trò cho hai bảng của CaseCo

> CaseCo là công ty giả lập. Căn cứ: [Hồ sơ CaseCo](../../docs/handouts/01-ho-so-caseco.md), [trích Luật 60/2024](../../docs/handouts/08-trich-luat-du-lieu-60-2024.md), [trích Luật 91/2025](../../docs/handouts/09-trich-luat-bao-ve-du-lieu-ca-nhan-91-2025.md). Hồ sơ cố ý không ghi owner của hai bảng; các phân công dưới đây là đề xuất của nhóm.

| | Bảng doanh thu theo kênh | Bảng dữ liệu chuyến đi |
|---|---|---|
| Owner (một chức danh) | Trưởng khối Tài chính. Lý do: chịu trách nhiệm giải trình về con số doanh thu mà ban điều hành dùng để quyết ngân sách. | Trưởng khối Vận hành. Lý do: chuyến đi là dữ liệu của hoạt động vận hành; người này quyết mục đích sử dụng và việc chia sẻ trong phạm vi được giao. |
| Steward | Chuyên viên Phân tích kinh doanh phụ trách chỉ số doanh thu: giữ định nghĩa, quy tắc tổng hợp và đối soát. | Chuyên viên chất lượng dữ liệu chuyến đi thuộc khối Vận hành: giữ định nghĩa trường và quy tắc chất lượng. |
| Custodian | Trưởng nhóm Data Engineering: chạy khâu xử lý. | Trưởng nhóm Data Engineering: vận hành việc lưu trong kho. Đội ứng dụng chịu phần kỹ thuật ghi dữ liệu ở nguồn. |
| Consumer | Ban điều hành, Marketing. | Khối Vận hành, nhóm Phân tích kinh doanh. Đối tác bảo hiểm mới đang xin dữ liệu, chưa được tính là consumer. |
| Thuật ngữ Luật Dữ liệu tương ứng (chủ sở hữu, chủ quản) | Giả định CaseCo tự tạo lập và có quyền quyết định: CaseCo là chủ sở hữu dữ liệu (Đ.3 k.14). Bên xây dựng, quản lý, vận hành, khai thác theo yêu cầu của chủ sở hữu là chủ quản (Đ.3 k.13), rộng hơn custodian. CaseCo tự quản trị theo Đ.15 k.4. | Quyền sở hữu theo nghĩa của Luật 60/2024 cần pháp chế xác nhận. Nếu CaseCo có quyền quyết định thì là chủ sở hữu (Đ.3 k.14); bên làm theo yêu cầu là chủ quản (Đ.3 k.13). Hành khách là chủ thể dữ liệu (Đ.3 k.12), không phải vai trò quản trị. |
| Vai trò theo Luật 91/2025, nếu là dữ liệu cá nhân | Nếu bảng chỉ có tổng theo kênh và ngày, không giúp xác định một người cụ thể, thì không phải dữ liệu cá nhân (Đ.2 k.1). Nếu còn truy được đến cá nhân thì phải xét lại. | Là dữ liệu cá nhân: có tên, số điện thoại, điểm đón và trả (Đ.2 k.1). CaseCo là bên kiểm soát và xử lý (Đ.2 k.9), với giả định CaseCo tự quyết mục đích, phương tiện và trực tiếp xử lý. Hành khách là chủ thể dữ liệu cá nhân (Đ.2 k.5). Cần xét thêm dữ liệu vị trí (Đ.31) và hồ sơ đánh giá tác động (Đ.21, kèm ngoại lệ ở Đ.38). |
| Dữ liệu này của ai? | Do CaseCo tổng hợp; Trưởng khối Tài chính giải trình trong nội bộ. | Dữ liệu phản ánh hành khách. CaseCo lưu và xử lý, nhưng việc đó không làm mất quyền của chủ thể dữ liệu. |
| Ai được dùng, vào mục đích gì? | Ban điều hành để quyết ngân sách; Marketing để phân bổ chi tiêu. | Khối Vận hành để điều hành chuyến đi; nhóm Phân tích để phân tích hoạt động, chỉ lấy trường cần thiết, đúng mục đích đã thông báo. Chưa cấp cho đối tác bảo hiểm khi chưa xác định căn cứ; theo Đ.15 k.2 điểm b, cung cấp cho tổ chức khác cần chủ thể đồng ý, trừ khi pháp luật có quy định khác. Sự đồng ý phải đáp ứng Đ.9 k.2. |
| Thế nào là đúng? | Mỗi kênh, mỗi ngày dùng một định nghĩa doanh thu đã được owner duyệt; đủ mọi nguồn, không trùng; đối soát với sổ cái theo tháng, chênh lệch không quá 0,5% (ngưỡng đề xuất). | Mỗi chuyến hoàn tất có đúng một bản ghi; đủ điểm đón, điểm trả và giá; giá khớp phiên bản bảng giá áp dụng cho chuyến. |
| Hỏng thì ai sửa, ai ký? | Lỗi định nghĩa: steward sửa. Lỗi khâu xử lý: custodian sửa. Trưởng khối Tài chính ký công bố lại số. | Lỗi ghi ở ứng dụng: Đội ứng dụng sửa. Lỗi lưu hoặc nạp: Data Engineering sửa. Steward kiểm lại; Trưởng khối Vận hành ký. |
| Câu nào nhóm chưa trả lời được? | Khi định nghĩa doanh thu theo kênh khác định nghĩa kế toán, số nào được dùng để quyết ngân sách? | Đối tác bảo hiểm xin những trường nào, cho mục đích gì, và đã có sự đồng ý hoặc căn cứ pháp lý nào chưa? Dữ liệu được lưu bao lâu? |

## Tự kiểm trước khi nộp

- [x] Không ô owner nào ghi tên một phòng ban.
- [x] Data Engineering không là owner của bảng nào.
- [x] Bảng chuyến đi có ghi vai trò theo Luật 91/2025.
- [x] Hành khách (chủ thể dữ liệu) không bị ghi là một vai trò quản trị.
- [x] Dòng cuối có ít nhất một câu chưa trả lời được.
