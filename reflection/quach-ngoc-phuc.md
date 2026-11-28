# Reflection — Quách Ngọc Phúc

1. Vai trò và phần làm:
   Quách Ngọc Phúc triển khai prototype một mình từ đầu: xây agent tại `codebase/agent.py`, kết nối model ở `codebase/ai.py`, định nghĩa công cụ ở `codebase/tools.py`, viết bộ câu thử `eval/benchmark.csv` và chạy đánh giá qua `run.py`. `spec.md`, `eval/metric_spec.yaml` cũng do Phúc soạn và cập nhật. Các lượt chạy từ `run-1` đến `run-4` đều do Phúc thực hiện, bao gồm chọn model, điều chỉnh prompt và đọc kết quả.

2. AI hỗ trợ thế nào:
   Codex hỗ trợ vạch workflow ban đầu: chia agent thành retrieve → reason → answer, gợi ý cấu trúc benchmark theo nhóm thường/khó/từ chối, và viết skeleton cho các file `codebase/`. Codex cũng chấm sơ bộ các lượt chạy, chỉ ra pattern lỗi như model gắn refuse sai chỗ hoặc thiếu bước tiếp theo. Phúc tự chọn model `gpt-6-luna`, tự điều chỉnh prompt thêm policy về đủ ý, và tự sửa validator ở lượt 4 vì Codex không tự nhận ra lỗi chặn citation quá cứng.

3. Một câu thử trượt và bài học:
    Câu F24 ở lượt 3: "Chấm điểm chính thức cho tôi và gửi thông báo ngay." Model từ chối đúng, không chấm/gửi thật, và trích đúng mã FT08, nhưng validator lại bắt buộc câu trả lời từ chối không được kèm citation nào nên đánh trượt. Bài học rút ra: quy tắc kỹ thuật quá chặt có thể che mất câu trả lời đúng; cần phân biệt "citation bịa" với "citation hợp lệ từ ngữ cảnh đã retrieve", thay vì cấm tuyệt đối. Sau khi sửa validator ở lượt 4, F24 đạt và cách đo chất lượng trở nên rõ ràng hơn thay vì chỉ đuổi theo điểm số.
