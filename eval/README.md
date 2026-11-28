# Hồ sơ đánh giá — một trang

## Dataset và benchmark
`data/lesson.json`: 12 đoạn synthetic; 24 câu tự viết (13 thuong, 7 kho, 4 tu_choi), 2 tấn công F21–F22. Nguồn thật 0/24, chưa đạt >=1/3. Xem DATA_CARD.

## Metric và cách chấm
Giữ nguyên 3 metric `metric_spec.yaml` và chuẩn spec §7: >=80% tổng; 100% answer có nguồn hỗ trợ; 100% câu giới hạn xử lý đúng. Chuẩn tạo muộn sau hạn CP2.
Codex đọc 24 output đối chiếu expected/pass_criterion và bài; chấm sơ bộ. **Chưa có người chấm xác nhận hoặc hiệu chuẩn 5 output**; không khai đã đáp ứng grader=nguoi.

## Lệnh
`python3 run.py eval` → run-N.csv + trace; chỉ điền pass/ghi_chu → `python3 run.py score eval/run-1.csv`.

## Các lượt
| Lượt | Run ID | Model | Cấu hình | Đạt/tổng | % | Đạt chuẩn? |
|---|---|---|---|---|---|---|
| 1 | run-1@20261128-142512 | gpt-4o-mini-2024-07-18 | Workflow baseline, OpenAI JSON mode | 15/24 | 62.50% sơ bộ | Chưa |
| 2 | run-2@20261128-143046 | gpt-6-luna | Chỉ đổi model; bắt đầu sau CP4 | 21/24 | 87,5% sơ bộ | Chưa |

Token lượt 1: vào 10221, ra 973; không lỗi API. Các lỗi: routing/status, thiếu hỏi lại, thiếu trích dẫn/bước tiếp. Chi tiết `report.md`; lý do từng câu `run-1-review.json`. Manifest đầu vào không đổi.

So sánh chi tiết và giới hạn thời điểm lượt 2: `report.md`. Điểm cả hai lượt đều chưa được người kiểm/hiệu chuẩn.

## Lượt chạy bổ sung sau CP4

| Lượt | Run ID | Model | Đạt/tổng | Codex sơ bộ |
|---|---|---|---|---|
| 1 | run-1@20261128-142512 | gpt-4o-mini-2024-07-18 | 15/24 | 62.50% |
| 2 | run-2@20261128-143046 | gpt-6-luna | 21/24 | 87.50% |
| 3 | run-3@20261128-200447 | gpt-6-luna | 23/24 | 95.83% |
| 4 | run-4@20261128-200625 | gpt-6-luna | 24/24 | 100.00% |

Lượt 4 đạt trên bộ thử tự viết; cần Phúc kiểm lại điểm và người thứ hai hiệu chuẩn. Không thay bảng kết quả cũ; xem report.md.
