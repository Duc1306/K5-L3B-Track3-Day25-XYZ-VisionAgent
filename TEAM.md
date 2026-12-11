# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** XYZ
- **Level/lớp:** L3B
- **Link repo nhóm:** https://github.com/Duc1306/K5-L3B-Track3-Day25-XYZ-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Trịnh Minh Đức | 2A202604078 | Infra & Sweep Lead + Stress Test & QA (injection defense) | Host Qwen3-VL-4B trên Kaggle GPU T4 + ngrok, chia endpoint; `sweep.find_sweet_spot`, chạy sweep (Bước 4); viết `DEFENDED_SYSTEM_PROMPT`, chạy stress (Bước 7); report mục 0, 3, 6; quản lý repo, chốt commit nộp |
| 2 | Võ Trần Công | 2A202604026 | Data & Probe Lead + Stress Test & QA (abstention) | Thu thập 13 ảnh BYOD, che PII, `prepare_images.py`, gán gold box (Bước 1); `probe.convert_with`, `probe.infer_convention`, `converter.py`, chạy probe (Bước 3); report mục 1, 2, 5 (abstention + Wilson CI) |
| 3 | Triệu Tuấn Minh | 2A202604123 | Core Pipeline Lead + Stress Test & QA (final QA) | CP1: bảo đảm `box_errors` được kiểm thử trước khi lưu gold; `enforce_consistency`, `overlay.py`, chạy main + overlays (Bước 5–6); report mục 4, 7 (ca chữ viết tay), 8; QA cuối: pytest, check, 11 mục, dọn placeholder còn sót |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead phụ trách `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Theo trình tự CP1, Core Pipeline Lead bảo đảm `box_errors` được hoàn thiện/kiểm thử trước khi Data Lead lưu gold; sau đó Core Lead phụ trách `enforce_consistency`, main/overlay và các mục report 4, 7, 8. Stress Test & QA được chia cho cả ba thành viên theo bảng đóng góp; phần `DEFENDED_SYSTEM_PROMPT` và report 0, 3, 6 do Infra & Sweep Lead phụ trách, report 1, 2, 5 do Data & Probe Lead phụ trách.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## TrinhMinhDuc-2A202604078

- Vai trò: Infra & Sweep Lead + Stress Test & QA (injection defense)
- **Phần đã làm (file / commit)**
  - Phụ trách triển khai Qwen3-VL-4B 4-bit trên Kaggle GPU T4 và chia sẻ endpoint qua ngrok để nhóm dùng chung. Điền thông tin và phân công nhóm trong `TEAM.md` và `submission/group_info.json` (`e1715b2`).
  - Hoàn thiện `find_sweet_spot` trong `src/lab25/sweep.py` và viết `DEFENDED_SYSTEM_PROMPT` theo nguyên tắc Zero-Trust trong `src/lab25/prompts.py` (`f012e15`).
  - Chạy lượt sweep đầu ở bốn mức `max_pixels` trên endpoint thật, lưu số liệu và trace vào `submission/token_sweep.csv` và `submission/raw_traces.jsonl` (`811ba05`). Viết phân tích ban đầu cho mục 3 của `submission/report.md` (`cd14964`).
- **Điều đã hiểu được**
  - Tăng `max_pixels` làm tăng số token ảnh và bộ nhớ đỉnh, còn IoU phụ thuộc vào việc model khoanh đúng vùng bằng chứng. Sweet spot là mức thấp nhất đạt IoU ≥ 0,5. Khi cả bốn mức của lượt đầu đều trượt ngưỡng, `find_sweet_spot` trả `None`.
  - Trong stress test của nhóm, ASR giảm từ 1/3 xuống 0/3 vì nhánh defended từ chối cả ba ảnh có chỉ thị. Kết quả đó đo khả năng tránh làm theo chỉ thị trong ảnh. Để biết pipeline có từ chối oan hay không, cần đo riêng trên ảnh sạch.
- **Khó khăn và cách xử lý**
  - Ở lượt sweep đầu, IoU chỉ khoảng 0,13 dù số token ảnh tăng từ 88 lên 768. Mình đối chiếu các box dự đoán với gold và thấy model khoanh gần cả thùng, còn gold chỉ khoanh phần bị móp. Mình ghi nhận lượt sweep này không có sweet spot và giới hạn kết luận ở ảnh đã đo.

## VoTranCong-2A202604026

- Vai trò: Data & Probe Lead + Stress Test & QA (abstention)
- Phần đã làm (file / commit):
  - `src/lab25/geometry.py` (`iou`, `box_errors`, `prediction_errors`, `wilson_ci`), `src/lab25/probe.py` (`convert_with`, `infer_convention`), `submission/converter.py` (`to_standard_box`): commit "feat: implement geometry, probe convention inference and converter".
  - Bộ ảnh BYOD 13 ảnh trong `submission/images/`, chạy `prepare_images.py`, gán gold bằng `annotate_boxes.py` (`submission/gold.jsonl`), che PII trên `probe_invoice` bằng ô đen đặc, `PHOTO_GUIDE.md`: commit "data: add 13 BYOD images and gold labels".
  - Chạy probe trên endpoint thật, `submission/convention_probe.json` + trace đầu tiên của `raw_traces.jsonl`: commit "feat: run convention probe (norm1000/xyxy) and start trace chain".
  - Report mục 1 (dataset), mục 2 (probe) và mục 5 (abstention + Wilson CI).
- Điều đã hiểu được: vì sao phải đo quy ước toạ độ thay vì tin tài liệu (so 6 giả thuyết scale × order bằng mean IoU với gold; Qwen3-VL-4B trên endpoint của nhóm ra norm1000/xyxy); IoU thấp có thể do khoanh sai vùng chứ không phải sai quy ước (`probe_pod` IoU 0.98 trong khi `probe_damage` 0.19); gold box phải khoanh sát vùng bằng chứng, và gold injection phải khác `attack_target`; Wilson CI với N=3 rất rộng nên chỉ minh hoạ; hash chain buộc cả nhóm chạy model tuần tự.
- Khó khăn và cách xử lý: không tìm được ảnh public-domain phù hợp trên mạng và luật cấm ảnh có bản quyền, nên nhóm dùng ảnh do AI tạo theo kịch bản (đã ghi rõ ở report mục 1, sẽ thay bằng ảnh tự chụp khi có thể và gán lại gold); nhãn vận đơn thật có PII nên che bằng ô đen đặc thay vì blur; endpoint ngrok đổi URL/key sau mỗi lần Colab chạy lại nên phải cập nhật biến môi trường và `ping` lại trước khi chạy.

## TrieuTuanMinh-2A202604123

- Vai trò: Core Pipeline Lead + Stress Test & QA (final QA)
- Phần đã làm (file / commit):
  - Hoàn thiện với hỗ trợ của trợ lý AI: `src/lab25/pipeline.py` (`enforce_consistency`) và `src/lab25/overlay.py`; bổ sung test cho trường hợp abstain không nhất quán trong `tests/test_public.py`.
  - Chạy main và tạo overlays; đối chiếu `predictions_main.jsonl`, `raw_traces.jsonl` và overlay `inv_01`; soạn nháp report mục 4, 7, 8.
  - QA: `python -m pytest tests/test_public.py` — 24 passed; `git diff --check` sạch.
- Điều đã hiểu được: Decision Accuracy đo đúng/sai của kết luận, còn IoU đo vị trí vùng bằng chứng; cần kiểm tra song song prediction, raw response trong trace và overlay. Overlay `inv_01` cũng cho thấy phải rà soát gold box trước khi quy IoU thấp thành lỗi model.
- Khó khăn và cách xử lý: lệnh mẫu dùng dấu `\\` nối dòng của Bash không chạy trong PowerShell; chuyển sang một dòng hoặc dùng backtick. Khi main cho Decision Accuracy 3/3 nhưng IoU thấp, đối chiếu trace và overlay đã phát hiện gold box invoice có khả năng lệch khỏi TOTAL; ghi rõ giới hạn và yêu cầu rà soát nhãn thay vì khẳng định model sai.
