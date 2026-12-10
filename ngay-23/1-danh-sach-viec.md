# 1–2 · Việc theo giả thuyết và điểm ưu tiên

Các ngưỡng là **mục tiêu dự kiến**, chưa có kết quả pilot. Mốc bắt đầu giả định 15/12/2026. Tự tin 0,5 ở việc cần người học thực tế vì ngày 19 được miễn thử người dùng.

## Bảng 1 · Giả thuyết

| # | Việc, cho ai | Kết quả muốn đạt | Giả thuyết: Ta tin rằng … sẽ … | Chỉ số, ngưỡng, ngày kiểm chứng |
|---|---|---|---|---|
| 1 | Thu thập và xác nhận rubric với giảng viên cho một môn pilot | AI không chấm theo tiêu chí tự bịa | Ta tin rằng rubric được giảng viên xác nhận cho học viên sẽ giúp mọi nhận xét bám đúng tiêu chí thật. | 100% tiêu chí hiển thị có xác nhận của giảng viên; 14/01/2027. |
| 2 | Xây bộ đề chuẩn có lỗi rõ, mơ hồ và thiếu rubric cho người học, TA | Biết lỗi trước phát hành | Ta tin rằng bộ đề có đáp án TA sẽ giúp đội phát hiện nhận xét sai trước khi người học thấy. | ≥200 ca có nhãn và ≥2 TA thống nhất ≥85% trên 30 ca chồng; 13/02/2027. |
| 3 | Phân loại rủi ro và quy trình dữ liệu bài nộp cho người học | Không dùng bài thật sai quyền hoặc lưu quá lâu | Ta tin rằng quy trình đồng ý, ẩn danh, xóa và chuyển người cho học viên sẽ giảm rủi ro dữ liệu và quyết định tự động. | 100% luồng pilot có thông báo AI và quyền rút bài; 0 bài thật vào kho thử không có phép; 14/01/2027. |
| 4 | Làm phản hồi AI có dẫn tiêu chí và đoạn bài cho người học | Người học biết chỗ cần tự xem lại | Ta tin rằng phản hồi có căn cứ thay vì điểm số tự động sẽ giúp người học sửa bài có chủ đích trước khi nộp. | ≥70% người thử đọc phản hồi và chọn sửa/giữ; ≥95% nhận xét trỏ đúng bằng chứng trên ≥200 ca; 13/02/2027. |
| 5 | Lập bộ bằng chứng pilot: log ẩn danh, lỗi, bất đồng TA | Quyết định tăng mức dựa trên dữ liệu thật | Ta tin rằng ghi lại quyết định người học và bất đồng TA sẽ giúp đội phát hiện lỗi trước khi mở rộng. | ≥100 lượt pilot được đồng ý có trace đầy đủ; 100% lỗi nghiêm trọng được gắn nhãn và xử lý; 15/03/2027. |
| 6 | Dựng bảng chỉ số và luật 30/60/90 cho người phụ trách | Nhìn thấy việc sửa bài và lỗi theo thời gian | Ta tin rằng dashboard theo tuần sẽ giúp người phụ trách dừng thử kịp khi chất lượng giảm. | ≥95% lượt pilot ghi đủ sự kiện mở, sửa/giữ, nộp và phản hồi TA; 14/01/2027. |
| 7 | Đo chi phí mỗi lượt phản hồi cho người vận hành | Biết pilot có khả thi về kinh tế | Ta tin rằng đo token, hạ tầng và phút duyệt mỗi lượt sẽ giúp đội chọn mức tự động có chi phí chấp nhận được. | ≥100 lượt có chi phí đầy đủ; chi phí ước lượng ≤10.000 đồng/lượt; 15/03/2027. |

## Bảng 2 · Ưu tiên

Điểm và Hạng do `scripts/tinh_diem.py --ghi` tính, không nhập tay. Các hệ số là đánh giá hiện tại của một người, cần được xem lại khi có dữ liệu pilot.

| # | Độ phủ (1–5) | Tác động (1–5) | Tự tin (0,5 / 0,8 / 1) | Công sức (1–5) | Sẵn sàng dữ liệu (0–1) | Sẵn sàng đánh giá (0–1) | Rủi ro bị nuốt (0–1) | Điểm | Hạng | Chọn | Lý do |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 5 | 0,8 | 2 | 0,4 | 0,2 | 0,1 | 6,18 | 1 | Tự làm | Rubric của từng môn là dữ liệu riêng, rủi ro bị nuốt 0,1; đây là điều kiện để AI không tự suy tiêu chí. |
| 2 | 5 | 5 | 0,5 | 2 | 0,3 | 0,1 | 0,1 | 3,56 | 3 | Tự làm | Bộ đề chưa có nên sẵn sàng đánh giá 0,1; phải làm trước khi tin tỷ lệ đúng của AI. |
| 3 | 5 | 4 | 0,8 | 2 | 0,4 | 0,2 | 0,1 | 4,94 | 2 | Tự làm | Rủi ro dữ liệu và quyền quyết định không thể giao cho mô hình chung; làm sớm dù điểm có thể dưới việc 1. |
| 4 | 5 | 5 | 0,5 | 3 | 0,3 | 0,1 | 0,6 | 1,75 | 5 | Tự làm | Dùng mô hình API mua sẵn nhưng tự làm phần căn cứ/rubric và UX; sẵn sàng đánh giá 0,1 nên chỉ pilot sau việc 2. |
| 5 | 5 | 4 | 0,5 | 3 | 0,2 | 0,1 | 0,1 | 1,82 | 4 | Tự làm | Log và phân loại lỗi là dữ liệu riêng; chờ có pilot để thu thật, không bịa từ prototype. |
| 6 | 4 | 3 | 0,5 | 2 | 0,2 | 0,1 | 0,2 | 1,55 | 6 | Tự làm | Tracking riêng cho luồng nộp bài, cần trước pilot dù điểm thấp hơn việc 2. |
| 7 | 4 | 3 | 0,5 | 2 | 0,2 | 0,1 | 0,3 | 1,47 | 7 | Tự làm | Chưa có CS9 nên chỉ ước lượng; đo lại ngày 15/03/2027 trước quyết định mở rộng. |

- **Vì sao việc hạng 1 đứng đầu:** việc 1 phủ gần như mọi lượt AI (5/5), tác động dự kiến cao (5/5), nhưng công sức chỉ 2/5. Nó dùng rubric riêng của môn nên rủi ro bị nuốt 0,1; vẫn chỉ là ưu tiên kế hoạch, chưa chứng minh tác động.
- **Thứ tự thực hiện khác hạng:** việc 3 và 6 có thể làm song song với việc 1 vì là điều kiện bắt buộc của pilot, dù điểm thấp hơn. Việc 4 chỉ thử sau việc 1–3 và bộ đề việc 2.
