# Fire — Fire Tutor

AI20K K5 · L3A · Track A — EdTech / A1

Đội trưởng: **Quách Ngọc Phúc — 2A202603665**. Xem [TEAMS.md](TEAMS.md).

## Bài toán dự kiến

Học viên L3 học pre-class buổi tối, khi gặp điểm chưa hiểu phải dò lại nhiều đoạn bài để tìm căn cứ, khiến việc học gián đoạn và tốn thời gian. **Đây là giả thuyết chưa xác minh.**

## Lát cắt

Một học viên hỏi về một bài pre-class; Fire Tutor tra các đoạn bài và quyết định trả lời kèm mã nguồn, hỏi lại hoặc báo chưa có căn cứ; học viên nhận câu trả lời kiểm chứng được bằng đoạn trích.

Canvas đủ 7 dòng: [canvas.md](canvas.md).

## Phạm vi

- Một bài học, dự kiến 10–15 đoạn ngắn viết lại có mã nguồn.
- Luồng dự kiến: nhận câu hỏi → tra đoạn → AI trả lời → kiểm nguồn → trả kết quả hoặc báo thiếu căn cứ.
- Không đăng nhập, tích hợp Discord, giải hộ toàn bộ lab, tự gửi tin hoặc chấm điểm.

## Trạng thái CP1

Repo công khai; đã có TEAMS.md và Canvas. Fire có một người triển khai; BTC đã chấp thuận làm cá nhân theo xác nhận của Quách Ngọc Phúc ngày 28/11/2026. Chưa nộp form CP1; không khai nộp đúng hạn.

Đã có phân tích dữ liệu hành vi ban đầu (evidence/summary.md); pain chưa xác minh, chưa có kết quả đánh giá hay AI thật. Impact trong spec chỉ là giả định được ghi nhãn. Đã bổ sung starter và workflow giả cho CP2; chưa nối AI thật. Phỏng vấn/khảo sát tạm hoãn. Đã phân tích data/preclass/ có mẫu số và script tái lập; chỉ lưu tổng hợp và 5 ví dụ metadata, không đăng nguyên data BTC.

## Dùng AI vào việc gì

Codex hỗ trợ đọc đề và soạn bản CP1. Người triển khai kiểm lại phạm vi và thông tin trước khi nộp. Không tạo người phỏng vấn, trích dẫn hoặc kết quả giả.

## Chạy khung CP2

Python 3.10+, không cần cài thư viện ngoài. Từ thư mục repo:

```bash
python3 run.py
python3 run.py check
python3 run.py eval --try
```

Chưa cấu hình `.env` thì chạy fake với token 0, không phải kết quả AI thật. Bài minh họa 12 đoạn ở `data/lesson.json`, tự viết synthetic; benchmark 24 câu đều `tu_viet`, chưa có nguồn thật. Xem `CP2-STATUS.txt` để biết phần còn thiếu.
Nối AI thật là bước tiếp theo; `ai.py` hiện giữ chế độ giả của starter. Không commit `.env` hoặc API key.
