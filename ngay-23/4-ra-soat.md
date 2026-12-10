# 4 · Lịch rà soát và khám nghiệm trước

Tất cả ngưỡng là **kế hoạch để kiểm**, không phải số đã đo. Nếu ngày kế hoạch đến mà chưa được phép pilot, ghi “chưa đủ dữ liệu” và giữ Mức 0.

## A · Lịch rà soát

| Khi nào | Nhìn chỉ số nào, ngưỡng bao nhiêu | Quyết định có thể | Ai quyết |
|---|---|---|---|
| Ngày 30 · 14/01/2027 | 100% rubric pilot có xác nhận; 100% luồng dữ liệu có thông báo AI và quyền rút bài; tracking đủ 4 sự kiện. | Nếu thiếu bất kỳ điều kiện nào, chưa dùng bài thật; sửa đầu vào. | Giảng viên môn và phụ trách sản phẩm |
| Ngày 60 · 13/02/2027 | ≥200 ca có nhãn; ≥85% đồng thuận giữa 2 TA trên 30 ca; 0 bài thật vào kho kiểm không có phép. | Nếu không đạt, hoàn thiện bộ đề và giữ Mức 0. | Trưởng học phần và phụ trách an toàn |
| Ngày 90 · 15/03/2027 | ≥100 lượt pilot được phép, ≥95% đúng căn cứ, ≥70% người thử hiểu giới hạn, 0 lỗi nghiêm trọng; muốn lên Mức 1 còn cần ≥500 ca nhãn. | Đi tiếp ở Mức 0, sửa hoặc dừng; chỉ lên Mức 1 khi **đủ cả** cổng 500 ca. | Trưởng học phần và phụ trách an toàn |
| Có mô hình mới, hoặc mô hình đang dùng bị báo ngừng | Chạy lại ≥200 ca neo; cần ≥95% đúng căn cứ, 0 lỗi nghiêm trọng trước khi thay. | Khóa phiên bản cũ, thử bản mới ở Mức 0; rollback nếu trượt. | Phụ trách kỹ thuật và trưởng học phần |
| Giá mô hình thay đổi | Nếu chi phí mỗi lượt tăng >20% so với giả định 1.000đ mô hình, tính lại biên; mục tiêu biên ≥60%. | Giảm phạm vi, thương lượng giá hoặc dừng mở rộng; không giảm duyệt khi cổng chưa qua. | Chủ sản phẩm |
| Đối thủ hoặc nền tảng lớn ra tính năng tương tự | Rủi ro bị nuốt của việc 4 tăng từ 0,6 lên ≥0,8, hoặc ≥30% người dùng thử dùng lựa chọn khác. | Chấm lại điểm; tập trung rubric và quyền kiểm soát riêng thay vì tính năng chung. | Chủ sản phẩm |
| Quy định mới hoặc hạn tuân thủ | Bất kỳ yêu cầu mới nào khiến quy trình xin phép, lưu/xóa dữ liệu hoặc phân loại rủi ro hiện tại không đạt 100% checklist. | Dừng thu bài thật cho đến khi sửa quy trình và người phụ trách xác nhận. | Phụ trách tuân thủ và chủ sản phẩm |

## B · Khám nghiệm trước

| # | Lý do dự án có thể đã thất bại | Xử lý | Đã đưa vào đâu trong lộ trình |
|---|---|---|---|
| 1 | AI suy tiêu chí từ bài mẫu và khiến học viên sửa bài theo rubric không tồn tại. | Điều kiện dừng | Bảng ba tầng dòng 8 Bây giờ: ≥1 ca bịa tiêu chí thì dừng phản hồi tự động; dòng 6 yêu cầu rubric giảng viên xác nhận. |
| 2 | Đội tự tin vì 200 ca thử nhưng không phát hiện lỗi hiếm, rồi mở rộng quá sớm. | Việc tầng Bây giờ | Bảng ba tầng dòng 5: Mức 1 cần ≥500 ca độc lập; dòng 4 giữ Mức 0 khi chưa qua cổng. |
| 3 | TA duyệt hình thức và chi phí 4 phút/lượt khiến mô hình không có giá trị thực. | Rủi ro theo dõi | Bảng ba tầng dòng 7: đo lại chi phí/phút duyệt ở việc 7; lịch rà soát khi giá thay đổi và biên <60%. |
