# AI Evals

Nơi `ai-qa` (phòng AI) lưu bộ ví dụ chuẩn (golden set) và rubric để đánh giá chất lượng output của từng agent.

Gợi ý cấu trúc:
```
ai-evals/<agent>/
├── rubric.md        # tiêu chí chấm điểm
├── cases/<case>.md  # đầu vào mẫu + output mong đợi
└── results.md       # kết quả mỗi lần chạy đánh giá
```

Pilot đo lường quy trình trên dự án thật (dữ liệu dự án chỉ đọc) nằm ở `pilots/`: `pilots/README.md` liệt kê pilot đang chạy; mỗi pilot `pilots/<tên>/` có `README.md` (mục tiêu, chỉ số, cách chạy), `baseline.md`, `log.md` (nhật ký thời gian/chi phí), `report-<ngày>.md`. Công cụ thu thập: `tools/qa-metrics/` (AIC-004).
