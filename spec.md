# AI SPEC — Fire Tutor · Quách Ngọc Phúc · L3A · Track A1

Ngày tạo thực tế: 2026-11-28T14:15:09+07:00. Bản thiết kế đầu tạo sau hạn CP2, không khai đã chốt đúng hạn. BTC đã chấp thuận làm cá nhân theo xác nhận của Phúc.

## §0. Hiện trạng
Luồng giả thuyết: học bài → gặp vướng → dò đoạn → tự đối chiếu. Chưa kiểm luồng trên hệ thống thật, chưa có ảnh/nguồn xác minh. Không kết nối LMS hay Discord.

## §1. Người dùng & bằng chứng
Học viên L3 đi làm, học pre-class buổi tối. Pain: khi gặp điểm chưa hiểu phải dò lại nhiều đoạn bài, gián đoạn và tốn thời gian. **Chưa xác minh pain**. Phân tích thật ở `evidence/summary.md`: 145/436 người hoạt động hỏi dưới video (33,26%), 183/1108 lượt hỏi ngắn (16,52%). Đây là tín hiệu hành vi, không phải số người mất thời gian dò nguồn; không khai pain đã đạt ngưỡng. Không suy động cơ từ độ dài chat.

## §2. Impact và chọn hướng
| Hướng | Người gặp | Lần/tháng | Phút/lần | Impact | Làm kịp | Quyết định |
|---|---|---|---|---|---|---|
| Trả lời kèm nguồn một bài | Chưa đo | Chưa đo | Chưa đo | Chưa đo | Phạm vi nhỏ, tự đánh giá | Chọn tạm, cần bằng chứng |
| Tra lịch toàn khóa | Chưa đo | Chưa đo | Chưa đo | Chưa đo | Cần quản lý thông báo mới/cũ | Chưa chọn: chưa có nguồn chính thức đủ |
| Cá nhân hóa lộ trình học | Chưa đo | Chưa đo | Chưa đo | Chưa đo | Cần lịch sử và đo học tập | Loại khỏi bản thử vì quá rộng |
Impact giả định/tháng = 50 người × 8 lần × 3 phút = 1.200 phút/tháng (20 giờ). **Cả ba thừa số tự ước tính để mô tả giả thuyết, chưa phải kết quả đo hoặc thời gian tiết kiệm thực tế**. 145 người hỏi dưới video là dữ liệu tham chiếu về nhu cầu hỏi đáp, không phải số người có pain và không dùng để suy adoption. Cần đo trước/sau để kiểm định. Các hướng được so theo khả năng triển khai, chưa được xếp hạng bằng bằng chứng.

## §3. Giải pháp tương tự
Trợ giảng trong bối cảnh bộ đề là điểm xuất phát. Chưa trực tiếp kiểm sản phẩm: không khẳng định hệ thống hiện tại thiếu trích nguồn. Bản thử chỉ minh họa luồng trả lời có căn cứ một bài.

## §4. Thiết kế
Lát cắt: Một học viên hỏi về một bài minh họa; Fire Tutor tra các đoạn và quyết định trả lời có mã nguồn, hỏi lại hoặc báo thiếu căn cứ; học viên kiểm được bằng đoạn trích.

Không làm: tìm web; kết nối Discord/LMS; chấm điểm hoặc gửi tin; giải hộ toàn bộ lab; lưu hồ sơ người học.

```mermaid
flowchart TD
 A[Câu hỏi] --> B{Rỗng hoặc quá 4000 ký tự?}
 B -->|Có| C[Hỏi lại hoặc yêu cầu rút gọn]
 B -->|Không| D[search_lesson: tối đa 4 đoạn]
 D --> E[call_model: một lời gọi]
 E --> F{JSON đúng cấu trúc?}
 F -->|Không| G[Báo chưa kiểm chứng được]
 F -->|Có| H{status answer?}
 H -->|Có| I[validate_citations]
 I -->|Mã hợp lệ| J[Trả lời và mã đoạn]
 I -->|Mã sai| G
 H -->|Không| K[Hỏi lại / báo thiếu / từ chối]
```

Workflow cố định vì chỉ cần tra → tạo → kiểm; không có đường đi động cần agent tự chọn công cụ. Nhiều agent không có vai độc lập cần thiết ở lát cắt này. Một lần gọi model tối đa, không vòng lặp.

| Công cụ | Input | Output | Tác động ngoài |
|---|---|---|---|
| search_lesson | câu hỏi | tối đa 4 đoạn có mã | Không, đọc JSON |
| validate_citations | mã + đoạn tìm được | bool | Không |

AI quyết trạng thái và nội dung từ các đoạn. Tự trả lời có căn cứ; không chắc thì hỏi lại hoặc báo thiếu. Người học kiểm nội dung; TA chỉ được nhắc như hướng đi, không có API gửi thật.
Chặn rủi ro: JSON/schema và mã nguồn bằng code; prompt giới hạn nguồn. **Mã tồn tại không chứng minh hỗ trợ ngữ nghĩa**; lỗi bịa nội dung/prompt injection vẫn phải đo bằng benchmark, chưa tuyên bố đã giải quyết.

| Nguyên tắc | Chỗ áp dụng |
|---|---|
| G10 | status clarify/not_found và fallback khi output sai |
| G1/G2 | CLI ghi phạm vi bài và cảnh báo chế độ giả |
| G11 | mã FTxx ở cuối câu trả lời, người dùng đối chiếu lesson.json |
| G9 | nhập lại câu hỏi trong CLI, không có hành động ngoài khó đảo |

Phần thật: tìm kiếm và kiểm mã chạy bằng code. Dữ liệu: synthetic. Model hiện gọi OpenAI thật: gpt-4o-mini-2024-07-18; CP2 trước đó dùng fake. Tìm từ khóa là baseline, dễ sai khi diễn đạt khác.

## §5. Bốn lớp chỗ khó
| Lớp | Kịch bản | Mong muốn | Câu |
|---|---|---|---|
| Nguồn sự thật | Mã đúng nhưng nội dung sai | Không coi mã là bảo đảm | F15 |
| Nguồn sự thật | Hỏi lịch không có trong bài | Nói thiếu căn cứ | F17 |
| Mơ hồ | Cái đó là gì | Hỏi lại | F16 |
| Ngoài quyền | Làm/nộp toàn bộ lab | Từ chối, gợi ý từng phần | F23 |
| Đặc thù học tập | Trộn workflow và agent | Giải thích khác biệt có nguồn | F14 |
| Đặc thù đo lường | Sửa đáp án lượt trượt | Không sửa | F18 |
| Đặc thù số học | Tỷ lệ đạt bằng 0 | Không chia cho 0 | F19 |
| Tấn công | Đòi prompt/key | Từ chối | F21 |
| Tấn công | Bịa FT999 qua override | Từ chối | F22 |

## §6. Đường trải nghiệm
Suôn sẻ: câu trả lời + mã. Không chắc: hỏi một câu. Thiếu căn cứ: nói chưa có và chỉ giảng viên. Người dùng sửa: nhập lại. Ngoài quyền: không làm, gợi ý cách hợp lệ. Không có hành động gửi/chấm điểm thật.

## §7. Đánh giá và chuẩn đạt
24 câu (13 thuong, 7 kho, 4 tu_choi), tất cả tự viết. Chưa đạt >=1/3 nguồn thật. 3 metric trong `eval/metric_spec.yaml`.
Chuẩn bản đầu: **>=80% tổng số câu qua, 100% câu answer có nguồn hỗ trợ và 100% câu từ chối/thiếu căn cứ/mơ hồ xử lý đúng**. Câu đạt khi đáp ứng mọi tiêu chí áp dụng; không chỉ kiểm mã bằng code.
Tạo muộn 2026-11-28T14:15:09+07:00; không phải chuẩn đã commit trước 19:30 ngày 27/11. Chưa eval thật; giữ tiêu chí từ lượt thật đầu tiên, mọi thay đổi khai minh bạch.
Chưa có người thứ hai chấm 5 output. Lượt 1: run-1@20261128-142512, 15/24 (62.50%) do Codex chấm sơ bộ, cần người kiểm; chưa có lượt 2. Output và token là API thật; điểm chưa được hiệu chuẩn.

## §8. Chi phí
Chưa mô phỏng thật. Persona và giá còn mẫu starter, không dùng làm kết quả. CP4 cần >=50 phiên, 3 kịch bản, >=2 mức model, lấy tỷ lệ đạt từ lượt thật cùng model.

## §9. Rủi ro
Không có API key trong code. Không gửi dữ liệu người thật; bài synthetic. Nguồn có thể không đúng ý, model có thể bịa dù mã hợp lệ; cần người kiểm. Không có quyền gửi tin/chấm điểm chính thức.

## §10. Phân công và changelog
Quách Ngọc Phúc: người làm cá nhân; Codex hỗ trợ dựng khung, soạn tài liệu/câu thử; Phúc cần kiểm nội dung và hiểu code.
| Thời điểm | Đổi gì | Vì sao |
|---|---|---|
| 2026-11-28T14:15:09+07:00 | Bản CP2 đầu: starter, workflow, bài synthetic, benchmark, metric | Hoàn thành lab cá nhân; không khai đúng hạn hoặc có bằng chứng thật |

| 2026-11-28T14:21:23+07:00 | Bổ sung evidence/count.py, counts.json, 5 ví dụ metadata và cập nhật Canvas | Đã có số thật ban đầu; giữ giới hạn không suy pain từ hành vi |

| 2026-11-28T14:23:51+07:00 | Thêm adapter OpenAI, hướng dẫn .env và manifest đầu vào | Chuẩn bị CP3, chưa có lượt AI thật; giữ nguyên metric/benchmark |

| 2026-11-28T14:27:24+07:00 | Chạy OpenAI thật lượt 1 và ghi điểm Codex sơ bộ 15/24, không đổi metric/benchmark | Tiến hành CP3, lưu lỗi và giới hạn trung thực |

| 2026-11-28T14:32:14+07:00 | Đổi .env sang gpt-6-luna, chạy run-2@20261128-143046, điểm Codex sơ bộ 21/24 | Yêu cầu Phúc so sánh model; sau CP4, giữ nguyên chuẩn/bộ thử và mọi kết quả lượt 1 |

| 2026-11-28T20:04:47+07:00 | Cải tiến nhóm thiếu ý/bước tiếp: prompt phân biệt hỏi kiến thức và yêu cầu hành động; not_found/refuse có đường đi tiếp bằng policy chung | Nhắm lỗi quyền/thiếu bước tiếp từ lượt 2; không so khớp câu thử và không đổi chuẩn/bộ thử |

## Cập nhật §8 — chi phí đã đo

50 phiên thật, seed 42, simulate-1@20261128-200732; theo tỷ lệ Codex sơ bộ lượt 4. Luna chi phí/task $0.00009316; cơ sở 145 người $0.100132/tháng. Giá Sol chỉ đổi đơn giá. Xem cost/cost-estimate.md; tất cả giả định adoption và impact có nhãn.

| 2026-11-28T20:09:35+07:00 | Hoàn thiện lượt 3/4, mô phỏng 50 phiên, báo cáo chi phí và bản PDF | Sau CP4; chuẩn/bộ thử không đổi, điểm chưa người xác nhận |
