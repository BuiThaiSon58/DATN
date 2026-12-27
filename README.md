# Hồ sơ nộp đồ án
## 📂 Dữ liệu đồ án

Do giới hạn dung lượng của GitHub, toàn bộ dữ liệu được lưu trữ
trên Google Drive.

[Tải toàn bộ dữ liệu tại đây](https://drive.google.com/drive/folders/1ao9hmb8Qmfyuzor2pViAbd3NZ4-47ATG?usp=sharing)

### Hướng dẫn sử dụng
1. Truy cập đường dẫn Google Drive phía trên.
2. Tải thư mục File_data về máy.
3. Đặt thư mục File_data tại thư mục gốc của dự án.

## Xây dựng hệ thống hỏi đáp báo cáo tài chính tiếng Việt dựa trên cơ chế kiểm chứng và hiệu chỉnh số liệu

Giữ nguyên toàn bộ thư mục Nop_bai khi chuyển giao. Dùng đường dẫn ngắn như E:\Nop_bai trên Windows. Các tệp ZIP lớn hơn 100 MB nên chuyển qua ổ lưu trữ hoặc thư mục chia sẻ. Không cần nộp thư mục Run được tạo sau khi giải nén.

## Dữ liệu

| Tệp trong File_data | Nội dung |
|---|---|
| 01_RQ_Chatbot.zip | 8 PDF nguồn, chunks, corpus cố định, truy vấn, Gold RQ1/RQ2, dữ liệu ngôn ngữ Tesseract, thứ hạng đầu vào, kết quả chính thức và hồ sơ kiểm thử chatbot |
| 02_Development_Adaptation.zip | 20 PDF Development và 35 PDF Adaptation cùng dữ liệu xử lý và gán nhãn |
| 03_Final_v1.zip | 44 PDF, dữ liệu trích xuất và Gold cho benchmark chính. Có 41 tài liệu được dùng trong đánh giá |
| 04_Final_v2.zip | Bộ tương ứng dùng kiểm tra độ nhạy với OCR. Không cộng gộp số PDF với Final v1 |
| 05_Research_Evidence.zip | Hồ sơ Phase 3, các phân tích truy cập nguồn, kết quả can thiệp và báo cáo Final v1 chọn lọc |
| SGSTR_REVIEWER_ARTIFACT.zip | Công cụ và dự đoán đã lưu để chấm lại Final v1 |
| files.json | Đường dẫn và SHA-256 của 6.541 tệp trong năm gói đánh số |

SHA256SUMS.txt kiểm tra các tệp bàn giao, gồm cả gói reviewer. Không kèm môi trường cài sẵn, khóa API, phiên trình duyệt, lịch sử trò chuyện cá nhân, tệp người dùng tải lên, bản nháp và báo cáo Word. Một số tài liệu lịch sử có đường dẫn trong kho phát triển. Ưu tiên các lệnh dưới đây cho bản bàn giao.

## Chọn dữ liệu cần giải nén

| Lệnh từ Nop_bai | Dữ liệu trong thư mục chạy |
|---|---|
| `python prepare.py --demo` | Gói 01 để chạy chatbot. Bỏ qua hai lệnh chấm và xác minh |
| `python prepare.py` | Gói 01 và reviewer, đủ chấm lại ba kết quả |
| `python prepare.py --research` | Gói 01, 05 và reviewer để đối chiếu thêm hồ sơ nghiên cứu |
| `python prepare.py --full` | Tất cả các gói, gồm dữ liệu benchmark và bản Gold để so sánh từng byte |

Dự trù 8 GB trống nếu cài cả môi trường và giải nén đầy đủ. Chỉ cần dùng một trong bốn chế độ. Để nguyên các tệp mã nguồn và hướng dẫn vì prepare.py kiểm tra checksum trước khi chạy. Tạo môi trường ảo bên trong Run.

## Chạy bằng PowerShell

Đã thử với Python 3.12.6 và Node.js 22.20.0 trên Windows. Cài thư viện lần đầu cần mạng hoặc bộ nhớ đệm tương ứng. Mở PowerShell trong Nop_bai.

```powershell
python prepare.py
Set-Location Run
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-win-py312.lock
python -X utf8 reproduce.py
python -X utf8 output/sgstr_thesis/v2_audit/verify.py
```

Nếu cần cả dữ liệu benchmark, thay lệnh đầu bằng `python prepare.py --full`. Có thể chọn thư mục mới bằng `--out RunFull` và chuyển vào đó thay cho Run. Chương trình kiểm tra checksum các gói được chọn và từ chối ghi đè thư mục đã tồn tại.

Ba kết quả MATCH xác nhận chấm lại RQ1, RQ2 và Final v1 từ thứ hạng hoặc dự đoán lưu sẵn. Kết quả mới nằm trong reproduced theo thời điểm chạy. Bước này không chạy lại OCR, xếp hạng hay gọi mô hình. Xem Source_code/README.md để định vị từng phần mã.

- Gold RQ1 chính thức nằm ở data/gold/rq1/final_top100 và Gold RQ2 ở data/gold/rq2 trong Run.
- Thứ hạng đầu vào nằm ở results/rq2/frozen-gold-20261224. Kết quả đối chiếu chính thức nằm ở results/rq1_rq2/final-official-20261224.
- Kết quả chatbot lưu tại results/chatbot.

## Chạy chatbot trong Run

```powershell
npm.cmd ci --prefix apps/chatbot/frontend
npm.cmd run build --prefix apps/chatbot/frontend
python main.py chatbot
```

Mở http://127.0.0.1:8000 và dùng chế độ demo theo quy tắc. Khi xử lý PDF cần OCR, cài riêng Tesseract và thiết lập trước khi khởi động chatbot.

```powershell
$env:SGSTR_TESSERACT_CMD = 'C:\Program Files\Tesseract-OCR\tesseract.exe'
$env:TESSERACT_CMD = $env:SGSTR_TESSERACT_CMD
$env:TESSDATA_PREFIX = (Resolve-Path data/tessdata).Path
& $env:TESSERACT_CMD --list-langs
```

## Kiểm thử trong Run

```powershell
python -m pytest -q tests/rq1 tests/rq2 tests/integration/test_sgstr_rq_ablation.py tests/chatbot tests/integration/test_chatbot_backend.py tests/integration/test_chatbot_acceptance.py tests/integration/test_chatbot_pdf.py
 # Kiểm tra trình duyệt yêu cầu Google Chrome đã cài trên máy
python -m pytest -q tests/integration/test_chatbot_browser.py
Push-Location apps/chatbot/frontend
node --test tests/chat.test.mjs
Pop-Location
```

Bản bàn giao cập nhật mô phỏng API khởi tạo phiên trong chat.test.mjs. Ca hội thoại sau khi tải lại trang tạo chỉ mục BM25 tạm từ hai dòng giả lập FPT quý III. Các số liệu giả lập chỉ dùng kiểm thử. Ca này không đánh giá OCR từ PDF thật.

## Đối chiếu Phụ lục A và B

- Trong Run, lệnh reproduce.py điều phối cả RQ và Final. Hai lệnh chấm riêng Final trong Phụ lục A phải chạy từ Run/reviewer. Công cụ verify.py của bản nộp đọc kết quả mới nhất trong Run/reproduced, hỗ trợ --run reproduced/<thời điểm> và không cần Word. Công cụ này kiểm tra dữ liệu và chỉ số đã chấm, không kiểm tra bảng trong bản thảo Word.
- Hồ sơ Phase 3 nằm tại chunk/benchmark/results/begin_period_v1_1/phase_3_20261128. Đọc PHASE_3_REPORT.md và PHASE_3_MANIFEST.json. Quyết định RETAIN_V1_0 thuộc mốc phát triển đó.
- Xem các báo cáo tại chunk/benchmark/results/analysis và các kết quả chọn lọc tại chunk/benchmark/results/final_v1_all_20261203_145243_6d75f203. SUBMISSION_SELECTION.json trong analysis ghi dung lượng và trạng thái chọn của từng tệp. Tiền tố tar/ chỉ đường dẫn thành viên trong kho lịch sử. Gói 05 không chứa toàn bộ archive, log, nhiều trace lớn và kết quả trung gian scored. Một số liên kết nội bộ của hồ sơ lịch sử trỏ tới những tệp này.
- Đối chiếu 48 dòng bị loại trong reviewer/audit/gold/EXCLUSION_ACCOUNTING.json, hồ sơ lựa chọn trong reviewer/audit/diagnostics, dự đoán và snapshot mã trong reviewer/frozen. Các bản phát hành phương pháp nằm dưới chunk/benchmark/releases.
- Xem TEST_REPORT.md và SUBMISSION_MANIFEST.json để phân biệt bản chatbot bàn giao với hồ sơ nghiệm thu lịch sử. Kiểm thử ứng dụng và chấm lại từ đầu ra đã lưu không xác nhận khả năng tái tạo toàn bộ OCR và suy luận từ PDF gốc.
