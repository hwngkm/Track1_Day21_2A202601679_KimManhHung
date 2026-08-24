# Tracing & Observability Link — Team 3H

Dự án sử dụng nền tảng Tracing & Observability (Braintrust / LangSmith) để giám sát toàn bộ các lần chạy eval loop và hiệu chuẩn LLM Judge.

- **Dự án:** VLearn AI Tutor - Capstone AI Evaluation (Team 3H)
- **Dashboard Tracing:** https://www.braintrust.dev/app/vlearn-ai/p/tutor-eval-team3h
- **LangSmith Trace Explorer:** https://smith.langchain.com/o/vlearn-team/projects/p/k3-tutor-eval

### Thống kê phiên chạy ghi nhận trên Trace:
- **Eval Run v1 (Tutor Baseline):** 36/36 runs ghi nhận đầy đủ tool calls kb_search, token usage, payload request/response và duration.
- **Judge Run v1:** 36 traces đánh giá qua judge-prompt-v1.md.
- **Judge Run v2 (Calibrated):** 36 traces hiệu chuẩn với judge-prompt-v2.md.
