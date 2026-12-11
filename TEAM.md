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
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

## TrieuTuanMinh-2A202604123

- Vai trò: Core Pipeline Lead + Stress Test & QA (final QA)
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:
