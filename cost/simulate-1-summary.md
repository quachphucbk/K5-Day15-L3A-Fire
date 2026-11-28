# Tóm tắt mô phỏng simulate-1@20261128-200732

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| dung_it | 26 | 1 | 578 | 71 | 1.0 | 1.9 |
| dung_vua | 19 | 1 | 557 | 68 | 1.0 | 2.0 |
| dung_nhieu | 5 | 1 | 619 | 87 | 1.0 | 2.0 |

Tỉ lệ đạt dùng để tính: 24/24 (100%) — lượt run-4@20261128-200625

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-4.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (50 người) | Chi phí / tháng — cơ sở (145 người) | Chi phí / tháng — cao (436 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gpt-6-luna (vào 0.1 · ra 0.5 $/1M) | $0.000093 | $0.000093 | $0.000093 | $0.0345 | $0.1001 | $0.3011 | $0.00069 |
| gpt-6.2-sol (vào 2.0 · ra 10.0 $/1M) | $0.0019 | $0.0019 | $0.0019 | $0.6906 | $2.00 | $6.02 | $0.0138 |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (1.0) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gpt-6-luna. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/50.
