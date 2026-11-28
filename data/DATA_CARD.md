# Data card — Fire Tutor

## Bài minh họa workflow và agent
- File: `data/lesson.json`; 12 đoạn FT01–FT12; tiếng Việt.
- Nhãn: **synthetic**, Codex tự viết cho bản lab, không phải nội dung chính thức của khóa.
- Mục đích: dữ liệu tra cứu của prototype và dựng benchmark; không phải bằng chứng pain.
- Nguồn nội dung: bản giải thích minh họa do Codex soạn, chưa được Phúc kiểm từng đoạn hoặc đối chiếu chuyên gia.
- Xử lý: viết 12 đoạn, đánh mã duy nhất; không chứa dữ liệu cá nhân. Không sao chép nguyên tài liệu khóa.
- Cách sinh: viết thủ công một lần, không dùng ngẫu nhiên; seed không áp dụng. Phiên bản: 1; tạo 2026-11-28T14:15:09+07:00.
- Giới hạn: nhỏ, sạch, không đại diện câu hỏi thật; không chứng minh hiệu quả học tập.

## Benchmark
- `eval/benchmark.csv`: 24 câu tự viết, 13 thường + 7 khó + 4 từ chối (2 tấn công).
- Nguồn: 24 `tu_viet`, 0 người dùng/data thật; **chưa đạt tỷ lệ >=1/3 nguồn thật**.
- Kiểm cấu trúc bằng `run.py check`; chưa có kiểm tay nội dung của người phụ trách.

## Dữ liệu bằng chứng dự kiến
Đã dùng learners.csv, events.csv, chat.csv từ data/preclass/ của BTC, kỳ 05–25/11/2026. Script evidence/count.py chỉ xuất số tổng hợp và 5 ví dụ metadata bỏ hv; không chép nguyên data. Nguồn thật đã ẩn danh; SHA256 trong counts.json. 721 tài khoản, 436 người hoạt động, 1260 lượt chat. Giới hạn: không có câu chữ, không chứng minh pain/độ đúng AI. Không có phỏng vấn/khảo sát.
