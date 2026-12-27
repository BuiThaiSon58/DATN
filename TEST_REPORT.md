# Biên bản kiểm thử gói nộp ngày 26/12/2026

## Môi trường và phạm vi

Thử trên Windows trong thư mục chạy mới, với Python 3.12.6 trong venv mới, Node.js 22.20.0, npm 10.9.3 và Google Chrome có sẵn. Cài 53 gói Python từ wheel trong bộ nhớ đệm theo requirements-win-py312.lock. Chạy npm ci --offline --no-audit --no-fund từ bộ nhớ đệm. Bản nộp không kèm các wheel hay node_modules. Cài lần đầu trên máy khác cần mạng hoặc bộ nhớ đệm tương ứng.

## Kết quả

| Hạng mục | Kết quả quan sát |
|---|---|
| pip check | Không phát hiện dependency bị thiếu hoặc xung đột |
| prepare.py --demo | Giải nén 01 thành công |
| prepare.py --research | Giải nén 01, 05 và reviewer thành công |
| prepare.py --full | Giải nén 5 gói dữ liệu và reviewer thành công, kiểm tra SHA-256 khi giải nén |
| npm run build | Thành công |
| RQ1, RQ2, ablation, chatbot và tích hợp API/PDF | 283 đạt |
| Frontend chat.test.mjs | 7 đạt |
| Trình duyệt Chrome | 3 đạt, không bỏ qua, 2 cảnh báo API websockets cũ |
| reproduce.py với --research và --full | Khớp RQ1_METRICS.json, RQ2_METRICS.json và LOCAL_SCORING_REPLAY_MATCH cho Final v1 |
| verify.py với --full | Khớp phân bố Gold RQ1/RQ2, 17 dòng đủ điều kiện thời gian, hai bộ chỉ số, trạng thái Final v1, 48 dòng loại và hai bản Gold Final v1 |

Xem README.md để lặp lại các lệnh và phạm vi bộ kiểm thử. Tổng 293 ca thuộc các bộ được liệt kê. Ca FPT tạo chỉ mục BM25 từ hai dòng thu nhập giả lập trong thư mục tạm. Trình duyệt kiểm tra các tỷ lệ 19,84%, 41,54% và 39,83% khi bổ sung số liệu, tải lại trang và sửa nợ. Đây là kiểm thử hội thoại, không xác minh tài chính FPT hay chất lượng OCR của PDF cũ.

## Giới hạn

Chưa chạy trên máy vật lý khác, chưa tái tạo toàn bộ OCR, suy luận từ PDF hoặc kết quả của nhà cung cấp mô hình trực tuyến. Mã chatbot bàn giao phản ánh workspace tại ngày đóng gói. Các hồ sơ thực nghiệm lịch sử được giữ riêng và không chứng minh mã chatbot hiện tại giống hệt mọi lần chạy trước. Bản kiểm tra không phụ thuộc tệp Word. Xem danh sách hiện vật chọn lọc trong gói 05 khi truy nguyên tài liệu lịch sử.
