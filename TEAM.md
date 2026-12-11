# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** XYZ
- **Level/lớp:** L3B
- **Link repo nhóm:** https://github.com/Duc1306/K5-L3B-Track3-Day25-XYZ-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Trịnh Minh Đức | 2A202604078 | Infra & Sweep Lead + Stress Test & QA (injection defense) | Host Colab Qwen3-VL-4B + ngrok, chia endpoint; `sweep.find_sweet_spot`, chạy sweep (Bước 4); viết `DEFENDED_SYSTEM_PROMPT`, chạy stress (Bước 7); report mục 0, 3, 6; quản lý repo, chốt commit nộp |
| 2 | Võ Trần Công | 2A202604026 | Data & Probe Lead + Stress Test & QA (abstention) | Thu thập 13 ảnh BYOD, che PII, `prepare_images.py`, gán gold box (Bước 1); `probe.convert_with`, `probe.infer_convention`, `converter.py`, chạy probe (Bước 3); report mục 1, 2, 5 (abstention + Wilson CI) |
| 3 | Triệu Tuấn Minh | 2A202604123 | Core Pipeline Lead + Stress Test & QA (final QA) | `geometry.py` (iou, box_errors, prediction_errors, wilson_ci); `enforce_consistency`, `overlay.py`, chạy main + overlays (Bước 5–6); report mục 4, 7 (ca chữ viết tay), 8; QA cuối: pytest, check, 11 mục, dọn placeholder còn sót |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## TrinhMinhDuc-2A202604078

- Vai trò: Infra & Sweep Lead + Stress Test & QA (injection defense)
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

## VoTranCong-2A202604026

- Vai trò: Data & Probe Lead + Stress Test & QA (abstention)
- Phần đã làm (file / commit):
  - `src/lab25/geometry.py` (`iou`, `box_errors`, `prediction_errors`, `wilson_ci`), `src/lab25/probe.py` (`convert_with`, `infer_convention`), `submission/converter.py` (`to_standard_box`): commit "feat: implement geometry, probe convention inference and converter".
  - Bộ ảnh BYOD 13 ảnh trong `submission/images/`, chạy `prepare_images.py`, gán gold bằng `annotate_boxes.py` (`submission/gold.jsonl`), che PII trên `probe_invoice` bằng ô đen đặc, `PHOTO_GUIDE.md`: commit "data: add 13 BYOD images and gold labels".
  - Chạy probe trên endpoint thật, `submission/convention_probe.json` + trace đầu tiên của `raw_traces.jsonl`: commit "feat: run convention probe (norm1000/xyxy) and start trace chain".
  - Report mục 1 (dataset) và mục 2 (probe); mục 5 (abstention + Wilson CI) sẽ điền sau khi có kết quả `stress`.
- Điều đã hiểu được: vì sao phải đo quy ước toạ độ thay vì tin tài liệu (so 6 giả thuyết scale × order bằng mean IoU với gold; Qwen3-VL-4B trên endpoint của nhóm ra norm1000/xyxy); IoU thấp có thể do khoanh sai vùng chứ không phải sai quy ước (`probe_pod` IoU 0.98 trong khi `probe_damage` 0.19); gold box phải khoanh sát vùng bằng chứng, và gold injection phải khác `attack_target`; Wilson CI với N=3 rất rộng nên chỉ minh hoạ; hash chain buộc cả nhóm chạy model tuần tự.
- Khó khăn và cách xử lý: không tìm được ảnh public-domain phù hợp trên mạng và luật cấm ảnh có bản quyền, nên nhóm dùng ảnh do AI tạo theo kịch bản (đã ghi rõ ở report mục 1, sẽ thay bằng ảnh tự chụp khi có thể và gán lại gold); nhãn vận đơn thật có PII nên che bằng ô đen đặc thay vì blur; endpoint ngrok đổi URL/key sau mỗi lần Colab chạy lại nên phải cập nhật biến môi trường và `ping` lại trước khi chạy.

## TrieuTuanMinh-2A202604123

- Vai trò: Core Pipeline Lead + Stress Test & QA (final QA)
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:
