# 3 · Mức tự động và cổng đánh giá

**Việc được tự động hóa chỉ là tạo phản hồi sơ bộ theo rubric.** Ở mọi mức, người học tự quyết sửa/nộp; AI không nộp, không chấm điểm chính thức. Các cổng là **mục tiêu đề xuất**, chưa đạt cổng nào. “0 lỗi” dùng quy tắc ba: với 0 lỗi trong n ca, cận trên tỷ lệ lỗi xấp xỉ 3/n ở mức tin cậy 95%.

## A · Bốn mức

| Mức | AI làm gì | Người làm gì | Cổng để lên mức này | Điều kiện cần: dữ liệu, hạ tầng, tuân thủ, con người | % việc có người duyệt | Ai duyệt |
|---|---|---|---|---|---|---|
| Mức 0 · Gợi ý | Tạo bản nháp câu hỏi tự soát, không đưa điểm. | TA đọc **mọi** bản nháp trước khi hiện; người học quyết định sửa/nộp. | Không cần: điểm xuất phát. | Rubric thử được giảng viên xác nhận; quyền dùng bài; log truy vết; TA có thời gian đọc. | 100% | TA môn học |
| Mức 1 · Hỗ trợ có duyệt | Hiện phản hồi cho ca rõ, tự chuyển ca thiếu rubric/mơ hồ cho TA. | TA duyệt mọi ca chuyển và chọn ngẫu nhiên 50% ca rõ; học viên giữ quyền quyết định. | ≥95% nhận xét trỏ đúng tiêu chí/đoạn bài, **0 lỗi nghiêm trọng trên ≥500 ca** (cận trên ≈0,6%), ≥70% người thử hiểu giới hạn; trưởng học phần và người phụ trách an toàn xác nhận. | **Dữ liệu:** 200 ca có nhãn, rubric xác nhận. **Hạ tầng:** log, hàng chờ, nút dừng. **Tuân thủ:** thông báo dùng AI, phép xử lý bài. **Con người:** TA được huấn luyện phát hiện lỗi. | 50% | TA duyệt mẫu và ca chuyển |
| Mức 2 · Tự động một phần | Tự gửi phản hồi đúng phạm vi, chuyển ca không chắc và phản hồi bị khiếu nại. | TA xử lý ngoại lệ, kiểm ngẫu nhiên 20%; giảng viên vẫn chấm bài chính thức. | ≥97% nhận xét đúng tiêu chí trên ≥1.000 ca, **0 lỗi nghiêm trọng trên ≥1.000 ca** (cận trên ≈0,3%), ≥80% người thử hiểu giới hạn; trưởng học phần và người phụ trách an toàn xác nhận. | **Dữ liệu:** bộ đề ≥500 ca, cập nhật khi đổi rubric. **Hạ tầng:** cảnh báo drift, rollback. **Tuân thủ:** phân loại rủi ro, rà soát dữ liệu cá nhân. **Con người:** TA trực hàng chờ và quyền tắt. | 20% | TA kiểm mẫu và ngoại lệ |
| Mức 3 · Tự động có giám sát | Tự tạo phản hồi trong phạm vi đã kiểm; tự chặn khi thiếu rubric, lỗi hoặc ngoài phạm vi. | TA kiểm 5% mẫu, giải quyết khiếu nại; giảng viên chấm thật; người học quyết định nộp. | ≥98% nhận xét đúng tiêu chí trên ≥3.000 ca, **0 lỗi nghiêm trọng trên ≥3.000 ca** (cận trên ≈0,1%), ≥85% người dùng hiểu giới hạn; trưởng học phần, người phụ trách an toàn và chủ sản phẩm ký xác nhận. | **Dữ liệu:** nhiều môn, quyền dùng rõ. **Hạ tầng:** giám sát liên tục, audit và rollback nhanh. **Tuân thủ:** rà soát định kỳ khi luật/rubric đổi. **Con người:** trực ngoại lệ, kiểm chất lượng người duyệt. | 5% | TA kiểm mẫu; chủ sản phẩm có quyền dừng |

Lỗi nghiêm trọng: AI bịa tiêu chí, nói đã chấm/nộp chính thức, tiết lộ bài người khác, hoặc đưa đáp án thay vì gợi cách tự kiểm. Nếu phát hiện, lùi về Mức 0 và kiểm nguyên nhân. Cỡ mẫu ở cổng là **số ca độc lập có nhãn**, không lấy 500 lần chạy lại cùng một câu.

## B · Số đầu vào chi phí mỗi lượt phản hồi

- Chi phí mô hình mỗi việc: **1.000 đồng**.
- Chi phí hạ tầng, công cụ khác mỗi việc: **500 đồng**.
- Số phút mỗi lần duyệt: **4 phút**.
- Chi phí một giờ của người duyệt: **60.000 đồng**.
- Doanh thu hoặc giá trị mỗi việc: **12.000 đồng**.
- Nguồn các số trên: **ước lượng để lập kế hoạch, chưa có CS9 hoặc phép đo thật**. Giả định TA là người duyệt và chi phí TA thuộc sản phẩm. Khoản 12.000 đồng là **giá trị quy đổi thời gian**, không phải doanh thu thu được. Việc 7 sẽ đo lại trên ≥100 lượt; nếu không tiết kiệm đủ 12 phút thì bảng biên phải tính lại.

## C · Chi phí và biên theo mức

Do `scripts/tinh_diem.py --ghi` điền. “Biên lợi nhuận” ở đây thực chất là **biên giá trị ước lượng** vì sản phẩm chưa bán.

| Mức | % duyệt | Chi phí mỗi việc | Biên lợi nhuận |
|---|---|---|---|
| Mức 0 | 100% | 5.500 | 54% |
| Mức 1 | 50% | 3.500 | 71% |
| Mức 2 | 20% | 2.300 | 81% |
| Mức 3 | 5% | 1.700 | 86% |

- Kết luận từ bảng C: **mục tiêu biên ≥60%** là giả định điều hành; chỉ xét tăng tự động nếu đồng thời qua cổng chất lượng. Mức 0 là giai đoạn ngắn để học, không tự mở rộng vì biên dự kiến dưới 60%.
