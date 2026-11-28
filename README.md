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

Đã có phân tích dữ liệu hành vi ban đầu (evidence/summary.md); pain chưa xác minh, đã có AI thật và lượt 1 15/24 (62.50%) do Codex chấm sơ bộ, chưa người xác nhận. Impact trong spec chỉ là giả định được ghi nhãn. Đã nối OpenAI gpt-4o-mini-2024-07-18; lượt 1 và trace trong eval/ và traces/. Phỏng vấn/khảo sát tạm hoãn. Đã phân tích data/preclass/ có mẫu số và script tái lập; chỉ lưu tổng hợp và 5 ví dụ metadata, không đăng nguyên data BTC.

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
Đã có adapter OpenAI trong `ai.py`; điền `.env` theo `docs/openai-setup.txt`, sau đó thử `python3 run.py eval --try`. Thiếu key thì chưa thể chạy AI thật. Không commit `.env` hoặc API key.

## CP3 đang thực hiện

Xem `CP3-STATUS.txt`. Adapter đã gọi API thật; lượt 1 run-1@20261128-142512, 15/24 sơ bộ, chưa đạt chuẩn. `eval/input-manifest.json` ghi SHA256 benchmark/metric/bài trước lượt thật đầu tiên. Không đổi metric sau khi xem kết quả.

## Kết quả CP3

Đã chạy 24 câu với OpenAI thật; điểm sơ bộ của Codex là 15/24 (62,50%). Xem `eval/report.md`. Có [demo 30 giây](cp3-demo.mp4) dựng từ log phiên CLI gọi OpenAI thật (không phải quay màn hình), kèm log gốc docs/cp3-demo-session.json. Chưa xác minh pain hoặc nguồn thật trong benchmark, chưa hiệu chuẩn người chấm. Không tuyên bố CP3 đủ mọi yêu cầu.

## So sánh gpt-6-luna

Theo yêu cầu Phúc, model hiện trong .env là gpt-6-luna. Lượt 2 `run-2@20261128-143046`: 21/24 (87,5%) so với lượt 1 15/24 (62,5%), cùng prompt/bộ thử. Điểm sơ bộ Codex, chưa người xác nhận; vẫn chưa đạt điều kiện cứng. Lượt 2 bắt đầu sau mốc CP4, không khai đúng hạn. Video hiện có vẫn là phiên gpt-4o-mini cũ, không phải video gpt-6-luna.

## Bản lab cuối sau CP4

- Model hiện tại: gpt-6-luna; baseline 15/24, đổi model 21/24, sửa policy 23/24, sửa validator 24/24. Điểm do Codex chấm sơ bộ, cần người kiểm.
- Đã mô phỏng 50 phiên thật, seed42; xem cost/cost-estimate.md.
- [Slide PDF 8 trang](demo-slides.pdf), [trạng thái phần còn thiếu](CP4-STATUS.txt).
- Reflection cá nhân hiện là bản nháp hỗ trợ, cần Phúc tự hoàn thiện. Video cp3-demo.mp4 là phiên cấu hình cũ, giữ đúng nguồn gốc. Video cấu hình hiện tại: [demo-current.mp4](demo-current.mp4), dựng từ log CLI Luna thật, không phải quay màn hình.
- Chạy: `python3 run.py`; đánh giá: `python3 run.py eval`; chấm: `python3 run.py score eval/run-4.csv`; mô phỏng: `python3 run.py simulate --rate-from eval/run-4.csv`. Chạy lại sinh lượt mới, không ghi đè kết quả cũ.
- Không có server chạy nền do bài này; các lệnh batch kết thúc sau khi chạy.
