# Chi phí khi dùng thật — Fire

## Đầu vào và nguồn
- Đo thực: 50 phiên thành công, seed 42; simulate-1@20261128-200732; model gpt-6-luna; tổng token vào 28707, ra 3575. Mỗi phiên một câu, không mô phỏng hội thoại nhớ ngữ cảnh.
- Ba persona dùng 4/8/16 phiên/tháng, tỷ trọng 50%/35%/15%: **tự ước tính**, chưa khảo sát Fire. Trung bình 7,2 phiên/người/tháng.
- Quy mô 50/145/436 người: **tự ước tính adoption**. Tham chiếu dữ liệu là 145 người từng hỏi và 436 người hoạt động; không coi đó là người sẽ dùng Fire.
- Giá Standard short-context xem 28/11/2026: Luna $0,10 vào/$0,50 ra mỗi 1M token [trang model](https://developers.openai.com/api/docs/models/gpt-6-luna); Sol $2 vào/$10 ra [bảng giá](https://developers.openai.com/api/docs/pricing). Chưa tính cache, thuế hay phí hạ tầng.
- Tỷ lệ đạt dùng tính: 24/24 (100.00%), lấy từ run-4@20261128-200625 cùng model/cấu hình, **Codex chấm sơ bộ**. Không mặc định là tỷ lệ thành công ngoài thực tế. Chưa người xác nhận.

## Bảng chi phí USD
| Model theo giá | /phiên | /task thành công | /tháng 50 người | /tháng 145 người | /tháng 436 người | /người/tháng |
|---|---:|---:|---:|---:|---:|---:|
| gpt-6-luna | $0.00009316 | $0.00009316 | $0.034528 | $0.100132 | $0.301087 | $0.00069057 |
| gpt-6.2-sol | $0.00186328 | $0.00186328 | $0.690566 | $2.002640 | $6.021731 | $0.01381131 |

Chi phí/task thành công = trung bình/phiên chia tỷ lệ đạt. 100% ở đây là số test sơ bộ của lượt 4; nếu tỷ lệ thật là 80% thì chi phí/task tăng 25%. Không dùng dòng Sol để tuyên bố Sol có tỷ lệ đạt 100%: đây chỉ là **đo token trên Luna, đổi đơn giá sang Sol**, chưa chạy Sol.

## So với impact
Impact tham khảo 8 lần × 3 phút = 24 phút/người/tháng, **cả hai thừa số tự ước tính, chưa đo**. Chi phí model Luna $0.00069057/người/tháng. Không so phút trực tiếp với USD hoặc tuyên bố ROI; cần đo thời gian tiết kiệm và giá trị giờ công. Kết luận: chi phí token thấp trong bản thử nhỏ, vẫn **iterate** vì pain/adoption và chất lượng thực chưa xác minh.

## Giới hạn
50 phiên lấy từ benchmark tự viết nên chi phí có thể thấp hơn câu hỏi thực. Nguồn thật 0/24, chưa hiệu chuẩn người chấm. Phần giữ bộ kiểm, retry, hỗ trợ người dùng, hạ tầng chưa được tính. Không dùng kết quả sau 14:30 để khai đã có tại CP4.

## Bản tổng hợp nguyên gốc từ harness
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
