# 0 · Đầu vào, mục tiêu và chỉ số

Sản phẩm tiếp nối [prototype AI Tutor ngày 19](https://github.com/dvhuy2005/K5-L3A-Day17-19-AI-Tutor-Problem-Discovery). **Chưa có kiểm thử với người dùng:** theo README ngày 19, phần thử đã được miễn; vì vậy mọi ngưỡng dưới đây là **mục tiêu dự kiến**, không phải kết quả thật. Mốc kế hoạch giả định bắt đầu 15/12/2026; ngày 30/60/90 tương ứng 14/01, 13/02, 15/03/2027.

## A · Nhóm đã có gì

| # | Đầu vào | Có / Chưa | Nếu có: tên file, link hoặc con số dùng lại | Dùng ở đâu, hoặc việc cần làm nếu chưa có |
|---|---|---|---|---|
| 1 | Kinh tế sản phẩm (CS9): chi phí mỗi việc, biên lợi nhuận, kịch bản, điều kiện dừng | Chưa | Chưa có CS9 của sản phẩm này | Việc 6: ước lượng, rồi đo chi phí mỗi lượt phản hồi trong thử nghiệm; mọi số ở NV3 là **ước lượng**, tự tin 0,5. |
| 2 | Tài liệu yêu cầu sản phẩm, ghi chép phỏng vấn khách | Có | [Problem hypothesis ngày 17](https://github.com/dvhuy2005/K5-L3A-Day17-19-AI-Tutor-Problem-Discovery/blob/main/problem-hypothesis.md), [README và prototype ngày 19](https://github.com/dvhuy2005/K5-L3A-Day17-19-AI-Tutor-Problem-Discovery/tree/main/day19) | Dùng để đặt bài toán và ranh giới “AI gợi ý, người học quyết định”. Tài liệu ngày 17 là giả thuyết, **chưa phải phỏng vấn hoàn chỉnh**. |
| 3 | Bộ bằng chứng: kết quả đánh giá, danh sách rủi ro, báo cáo chạy thử | Chưa | Ngày 19 không có dữ liệu thử thật; [Lab 22](https://github.com/dvhuy2005/K5-Track1-Day22-2A202603593-DoanVietHuy-AI-Ethics-Safety-Responsible-AI-Law) là phân tích hai case điểm thi, không phải đánh giá sản phẩm | Việc 4: tạo bộ bằng chứng gồm log ẩn danh, danh sách lỗi và báo cáo pilot. |
| 4 | Bộ đề chuẩn, báo cáo đánh giá, cổng phát hành | Chưa | Chưa có bộ đề của AI Tutor | Việc 2: xây ít nhất 200 ca kiểm; chỉ lên Mức 1 sau khi có bộ đề. |
| 5 | Kế hoạch tuân thủ: phân loại rủi ro, dữ liệu cá nhân | Chưa | Chưa có đánh giá riêng cho AI Tutor | Việc 3: phân loại rủi ro, nêu căn cứ pháp lý cần kiểm, quy tắc xin phép và xóa bài nộp trước pilot. |
| 6 | Bảng theo dõi chỉ số, luật xử lý ngày 30/60/90 | Chưa | Chưa có dashboard sản phẩm | Việc 5: đo phản hồi được đọc, sửa bài, bất đồng của TA, lỗi nghiêm trọng và chi phí; quyết định ở ngày 30/60/90. |

## B · Mục tiêu và chỉ số

- Chỉ số Sao Bắc Đẩu: số **bài nộp mỗi tuần** được người học sửa sau phản hồi và TA xác nhận cách trình bày rõ hơn theo rubric. Đơn vị: bài/tuần; chưa có baseline, chỉ đo trong pilot được đồng ý.
- **Chỉ số đầu vào 1:** tỷ lệ môn thử nghiệm có rubric **được giảng viên xác nhận** trước khi AI nhận xét; mục tiêu 100%.
- **Chỉ số đầu vào 2:** tỷ lệ nhận xét AI trỏ đúng tiêu chí và đoạn bài làm có thể kiểm; mục tiêu ≥95% trên bộ kiểm.
- **Chỉ số đầu vào 3:** tỷ lệ phản hồi được người học mở và quyết định “sửa” hoặc “giữ bản hiện tại” trước hạn; mục tiêu ≥70% ở pilot.

Tất cả mục tiêu là **giả thuyết kế hoạch**, không được mô tả như số đã đo.
