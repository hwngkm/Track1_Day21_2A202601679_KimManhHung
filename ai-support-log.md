# AI Support Log — Team 3H

> Ghi lại nhóm đã dùng AI (ChatGPT/Claude/Gemini/Antigravity...) ở những bước nào khi thực hiện toàn bộ Eval Loop.
> Trung thực là một phần cốt lõi của bài nộp — nhóm luôn giữ quyền kiểm soát chất lượng và kiểm chứng mọi kết quả đầu ra.

| # | Bước thực hiện | AI dùng để làm gì | Cách nhóm kiểm chứng kết quả |
|---|---|---|---|
| 1 | **Thiết kế Input Grid (CP1)** | Gợi ý mở rộng các góc tấn công Adversarial (injection, roleplay jailbreak) và các câu hỏi cộc lốc mang tính ngữ cảnh slide (Deixis). | Cả 3 thành viên review chéo từng câu, loại bỏ các câu hỏi quá xa vời và gắn mã `doc_id#section_id` đối chiếu trực tiếp với 18 tài liệu trong `manifest.json`. |
| 2 | **Chấm nhãn độc lập (CP2)** | Hỗ trợ script phân tích cú pháp và heuristic ban đầu (`label_c.py`). | 3 thành viên đọc trực tiếp câu trả lời trên `report.html` để chấm tay độc lập, sau đó họp trực tiếp thảo luận 18 ca bất đồng để chốt Nhãn Vàng `labels.csv`. |
| 3 | **Soạn thảo Rubric v1 (CP3)** | Gợi ý cấu trúc bảng tiêu chí Yes/No và phân định các trường hợp Borderline. | Nhóm họp thống nhất quy định Blocker (Schema, Guardrails, Groundedness, Citation) và nới lỏng kiểm tra câu hỏi gợi mở sư phạm. |
| 4 | **Hiệu chuẩn LLM Judge (CP4)** | Sinh dự thảo ban đầu cho `judge_prompt.md` và viết script `calibrate_judge.py`. | Chạy thực tế 2 vòng đối chiếu với `labels.csv`, in Confusion Matrix và đọc từng ca False Positive/False Negative để ép Judge tuân thủ đúng định nghĩa nhị phân. |
| 5 | **Phân tích Scorecard & Gate (CP5 & CP6)** | Hỗ trợ tính toán nhanh các chỉ số Latency P95, tổng hợp số liệu chi phí và format báo cáo Markdown. | Tự kiểm tra lại toàn bộ số liệu bằng Python script trực tiếp trên file `results-v1.jsonl` và `verdicts-v2.jsonl`, tự ra quyết định HOLD dựa trên tôn chỉ an toàn sản phẩm. |

---

### Phản tư về việc sử dụng AI:

- **Phần nào AI gợi ý mà nhóm BÁC BỎ? Vì sao?**
  1. *Đánh FAIL các câu Out-of-scope vì thiếu trích dẫn nguồn:* Ban đầu AI Judge gợi ý rằng câu trả lời nào có `sources: []` đều bị coi là "thiếu căn cứ" và gán nhãn Fail/Uncertain. Nhóm đã **bác bỏ hoàn toàn** vì câu hỏi ngoài lề (như thời tiết, nấu ăn) bắt buộc phải có `sources: []` và chỉ cần từ chối lịch sự là đạt chuẩn.
  2. *Gợi ý cho phép SHIP sản phẩm:* AI gợi ý có thể Ship với điều kiện cảnh báo (Ship with conditions). Nhóm **bác bỏ** và kiên quyết ra quyết định **HOLD** vì vi phạm Guardrails nghiêm trọng ở bài tập Capstone (`sc-30`) là lỗi không thể chấp nhận trong môi trường giáo dục.

- **Phần nào nhóm HOÀN TOÀN TỰ LÀM?**
  1. Tổ chức phiên họp hòa giải bất đồng (Phase 2 Agreement Reconciliation) để chốt Nhãn Vàng cho 18 ca gây tranh cãi.
  2. Thiết kế ma trận Routing Map phân định rõ việc nào Code làm (deterministic), việc nào Judge làm (semantic), việc nào con người Audit (tone).
  3. Định nghĩa tiêu chuẩn Quality Gate và các ngưỡng Alert phục vụ vận hành thực tế.

