# Hồ sơ đánh giá — bản CP2

- Dataset: `data/lesson.json`, 12 đoạn synthetic, xem DATA_CARD.
- Benchmark: 24 câu tự viết (13 thường, 7 khó, 4 từ chối); hai tấn công F21–F22. Nguồn thật 0/24, chưa đạt 1/3.
- Độ phủ: loại câu hỏi; có/thiếu căn cứ; mơ hồ; mức thẩm quyền; tấn công. Câu khó nối spec §5.
- 3 metric và cách chấm: `metric_spec.yaml`; Phúc chấm thủ công expected + pass_criterion, kiểm cả hỗ trợ ngữ nghĩa của mã nguồn. Chưa có người thứ hai hiệu chuẩn 5 output.
- Chuẩn: >=80% tổng, 100% answer có nguồn hỗ trợ, 100% câu giới hạn xử lý đúng. Tạo muộn sau hạn CP2, xem spec §7.
- Lệnh: `python3 run.py check`; `python3 run.py eval --try`; sau khi nối AI thật: `python3 run.py eval` → điền pass → `python3 run.py score eval/run-1.csv`.
- Chưa có lượt AI thật; mock chỉ kiểm luồng, không báo % đạt sản phẩm. Chưa có cải tiến/lượt 2 hoặc lỗi đo được để báo cáo.
