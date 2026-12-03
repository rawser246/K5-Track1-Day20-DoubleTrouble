# data/

Data gốc (dấu vết hành vi) của **Preclass**, app học trước buổi lớp có trợ giảng AI.

- 2.115 tài khoản, từ 10/09 đến 30/11/2026 (giờ Việt Nam).
- Ba tính năng: **xem video bài giảng**, **trợ giảng AI**, **Sổ hiểu bài**.
- Không có cột nào được tính sẵn hay gắn nhãn sẵn. Bạn tự viết luật.

Mô tả từng cột, ngày bắt đầu ghi của từng file và các điểm cần cẩn thận: [docs/data-dictionary.md](../docs/data-dictionary.md).

## Các file

| File | Một dòng là | Dùng ở |
|---|---|---|
| `01_learners.csv` | một tài khoản | Chặng 2, 4 |
| `02_app_sessions.csv` | một lần đăng nhập, mở phiên, mở màn | Chặng 1, 2 |
| `03_videos.csv` | một video (danh mục, độ dài) | Chặng 2 |
| `04_video_events.csv` | một dấu vết của trình phát video | Chặng 2 |
| `05_tutor_chat.csv` | một tin người học gửi AI, kèm câu AI trả lời | Chặng 2, 3, 4 |
| `06_ai_classmate_messages.csv` | một lần bạn học AI tự lên tiếng | Chặng 2, 4 |
| `07_notebook_entries.csv` | một ý chính viết trong Sổ hiểu bài | Chặng 2, 4 |
| `08_notebook_events.csv` | một thao tác trong Sổ hiểu bài | Chặng 2 |
| `hand_label_sheet.csv` | một tin trong 30 tin để **gắn tay** | Chặng 3 |

## Quy tắc dùng data

- **Đây là log thật của người học**, có thể có cả bạn và bạn cùng lớp. Mã người học đã đổi; data không có tên, email, số điện thoại.
- **Không tìm cách đoán ai là ai.** Chỉ dùng data cho bài lab này.
- **Không sửa các file trong thư mục này.** Bảng đã làm sạch, đã gắn nhãn thì lưu trong `work/`. Ngoại lệ duy nhất: điền ba cột nhãn trên phiếu `hand_label_sheet.csv` ở Chặng 3.
- Trích chữ của người học trong bài nộp: dưới 20 chữ, dẫn bằng mã tin (`ma_tin`).
- Nhờ AI đọc data thì dùng công cụ không lấy data để huấn luyện.

## Mở file thế nào

- Excel, Google Sheets, Python (pandas), hoặc nhờ AI coding agent đọc.
- File lớn nhất là `04_video_events.csv`: khoảng 48 nghìn dòng, 3,9 MB. Google Sheets vẫn mở được.
- File lưu UTF-8 có BOM, nên Excel hiện đúng tiếng Việt.
