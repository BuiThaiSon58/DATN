# Mã nguồn SG-STR

Chạy prepare.py theo README.md ở thư mục Nop_bai trước khi dùng. Thực hiện các lệnh trong thư mục Run đã ghép dữ liệu.

- main.py và config.py điều phối các lệnh và đường dẫn.
- src, configs và experiments chứa thuật toán, cấu hình và thí nghiệm RQ1/RQ2.
- chunk/pipeline_v2 và chunk/benchmark chứa quy trình xử lý tài liệu và đánh giá trên benchmark. Xem thêm hướng dẫn và requirements của từng phần khi chạy lại từ PDF.
- apps/chatbot chứa backend và frontend. Xem docs/INSTALLATION.md và docs/DEMO.md.
- tests chứa các kiểm thử. results/rq2 chứa mã vẽ hình. output/sgstr_thesis/v2_audit chứa chương trình đánh giá phát triển chatbot.
- reproduce.py chấm lại các đầu ra đã lưu và so sánh với số liệu tham chiếu.
