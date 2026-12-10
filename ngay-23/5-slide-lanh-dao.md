# 5 · Slide lộ trình cho lãnh đạo

## A · Năm ô của slide

| Ô | Nội dung |
|---|---|
| 1. Kết luận | Đề nghị thử AI Tutor **chỉ phản hồi sơ bộ có căn cứ** cho học viên; mục tiêu ngày 90 là ≥95% nhận xét đúng căn cứ trên pilot và 0 lỗi nghiêm trọng. Ngày **15/03/2027** quyết định có tiếp tục thu dữ liệu để xét Mức 1. |
| 2. Ba việc chính | **Bây giờ:** xác nhận rubric, làm bộ đề và pilot ở Mức 0. **Tiếp theo:** cân nhắc Mức 2 sau cổng 1.000 ca. **Sau này:** chỉ xem Mức 3 nếu có 3.000 ca độc lập, quyền dữ liệu rõ và rollback được. |
| 3. Cần gì | Một giảng viên xác nhận rubric, 2 TA gắn nhãn và duyệt, người kỹ thuật làm trace/nút dừng, quyền dùng bài được đồng ý; chi phí giả định 5.500đ/lượt ở Mức 0, cần đo lại trong pilot. |
| 4. Rủi ro lớn nhất | AI bịa tiêu chí khi môn chỉ có bài mẫu. Kiểm bằng ca thiếu rubric và đối chiếu từng nhận xét; gặp ≥1 lỗi bịa tiêu chí thì dừng phản hồi tự động, trở về Mức 0. |
| 5. Khi nào xem lại | Ngày 30 kiểm rubric và quyền dữ liệu; ngày 60 kiểm 200 ca; ngày 90 kiểm pilot. Rà soát lại ngay khi model, giá, đối thủ hoặc quy định đổi. Không lên mức theo lịch nếu chưa qua cổng. |

## B · Slide

- Link hoặc file slide: [slide-lanh-dao.pdf](slide-lanh-dao.pdf) — cùng năm ô trên, mở trực tiếp trong repo công khai.

## C · Trả lời hai câu hỏi của lãnh đạo

| Câu hỏi | Câu trả lời của tôi |
|---|---|
| Bao giờ xong? | Giao rubric/quy trình/tracking **14/01/2027**, bộ đề 200 ca và prototype **13/02/2027**, báo cáo pilot **15/03/2027 nếu được phép thử**. Ngày **15/06/2027** chỉ là ngày quyết định về Mức 2; Mức 3 chỉ xem khi đủ cổng 3.000 ca, không hứa ngày giao. |
| Nếu sai thì sao? | Khi có ≥1 lỗi nghiêm trọng trước 15/03/2027, dừng phản hồi tự động, lùi Mức 0, báo người phụ trách an toàn trong ngày và rà lại log. Nếu ngày 90 <95% đúng căn cứ hoặc <70% hiểu giới hạn, không lên Mức 1. Trần chi phí pilot đề xuất **600.000 đồng cho 100 lượt** (ước lượng 550.000 đồng + dự phòng); đây là giới hạn kế hoạch, chưa được phê duyệt. |
