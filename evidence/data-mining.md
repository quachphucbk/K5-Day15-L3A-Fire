# Đào dữ liệu — bản CP2

Thực hiện 2026-11-28T14:21:23+07:00. Phân tích khám phá, không phải nghiên cứu đăng ký trước; đã đọc schema và ba dòng mẫu trước khi viết script.

## Cách đếm đặt trước lượt chạy tổng hợp
- Dùng toàn bộ learners.csv, events.csv, chat.csv của BTC (05–25/11/2026), không lấy mẫu thuận tiện và không lọc ngày.
- Một dòng chat là một lượt, không phải một người. Lọc channel=video_question.
- Mẫu số người: số hv duy nhất có events, không lấy 721 tài khoản làm mẫu số hoạt động.
- Câu ngắn: do_dai_cau_hoi <=20 ký tự; câu dài >=500. Đây là ngưỡng phân tích, không kết luận mơ hồ.
- Hỏi tiếp gần nhau: dòng hiện tại có lượt trước cùng hv+transcript, cách <=10 phút; không kết luận câu trước thất bại.
- Mẫu số lượt: tất cả 1.108 video_question, kể cả lượt thiếu transcript. Kiểm id chat duy nhất.
- Ví dụ: chọn 5 id nhỏ nhất trong câu ngắn, chỉ trích metadata gốc, bỏ hv; không dựng câu chữ học viên.

## Lệnh tái lập
```bash
python3 evidence/count.py "/duong/dan/bo-de/data/preclass"
```
Đối chiếu kết quả với `evidence/counts.json`, trong đó có SHA256 của ba file nguồn. Không đưa nguyên dữ liệu BTC vào repo công khai.

## Kết quả
| Chỉ số | x/N | % |
|---|---|---|
| Lượt hỏi dưới video trên mọi lượt chat | 1108/1260 | 87,94% |
| Người hỏi dưới video trên người có hoạt động | 145/436 | 33,26% |
| Lượt hỏi ngắn <=20 ký tự | 183/1108 | 16,52% |
| Lượt hỏi dài >=500 ký tự | 3/1108 | 0,27% |
| Lượt hỏi tiếp cùng video trong <=10 phút | 561/1108 | 50,63% |
| Lượt video thiếu transcript | 0/1108 | 0% |
| Lượt video có độ dài trả lời bằng 0 | 0/1108 | 0% |

## Năm ví dụ metadata nguyên văn
1. `{"id": "C00009", "channel": "video_question", "transcript": "Day01/d01-r1-v01.txt", "do_dai_cau_hoi": "15", "do_dai_tra_loi": "159", "asked_at": "2026-11-11T11:25:17.739642+00:00"}` — chat.csv, id C00009.
2. `{"id": "C00017", "channel": "video_question", "transcript": "Day03/d03-r2-v05.txt", "do_dai_cau_hoi": "16", "do_dai_tra_loi": "370", "asked_at": "2026-11-11T17:49:23.512110+00:00"}` — chat.csv, id C00017.
3. `{"id": "C00018", "channel": "video_question", "transcript": "Day01/d01-r1-v03.txt", "do_dai_cau_hoi": "20", "do_dai_tra_loi": "365", "asked_at": "2026-11-11T03:05:46.463714+00:00"}` — chat.csv, id C00018.
4. `{"id": "C00020", "channel": "video_question", "transcript": "Day07/d07-r2-v01.txt", "do_dai_cau_hoi": "11", "do_dai_tra_loi": "316", "asked_at": "2026-11-14T01:04:06.125195+00:00"}` — chat.csv, id C00020.
5. `{"id": "C00021", "channel": "video_question", "transcript": "Day03/d03-r2-v03.txt", "do_dai_cau_hoi": "9", "do_dai_tra_loi": "548", "asked_at": "2026-11-11T07:03:34.269661+00:00"}` — chat.csv, id C00021.

## Kết luận và giới hạn
Có hành vi hỏi đáp theo video, gồm cả câu ngắn và nhiều lượt gần nhau. Hợp lý để kiểm thử trợ giảng biết hỏi lại và bám ngữ cảnh.
**Chưa chứng minh pain dò lại nguồn, câu trả lời sai, thiếu trích dẫn, mất bao nhiêu phút hay hiệu quả Fire.** Không có câu chữ gốc nên không suy nội dung/mức mơ hồ từ số ký tự. Hỏi tiếp có thể là đào sâu hiểu bài. Không dùng rubric chấm học viên để chấm chất lượng AI.
Chưa có nguồn thứ hai; phỏng vấn tạm hoãn. Pain và hiệu quả vẫn là giả thuyết cần kiểm tiếp.
