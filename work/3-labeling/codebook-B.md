# Bộ nhãn B · Người học cần gì khi nhắn AI

Cách lấy 50 tin (đã lọc gì, chọn ngẫu nhiên thế nào): từ `05_tutor_chat.csv`, bỏ tài khoản `dev`, `labcoach-k3`, `(không ghi)` (như N1) → 2.049 tin; bỏ 300 tin của mẫu chạy model; lấy ngẫu nhiên 50 tin bằng `pandas.sample(50, random_state=7)` (`work/analysis/sample_chat.py`, danh sách mã ở `work/analysis/out/sample_50_ids.csv`). Đọc cả 50 tin kèm lời AI đang được trả lời và tin trước của cùng người. Ghi 11 kiểu nhu cầu thô, gộp lại thành 7 nhãn.

Bộ B đo **nội dung nhu cầu**, không đo mức chủ động (đó là bộ A). Một tin bấm nút "giải thích giúp mình đoạn này" vẫn có nhãn B = `hieu_khai_niem`.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `hieu_khai_niem` | Muốn hiểu một khái niệm, cơ chế, so sánh hoặc đoạn giảng (gồm xin giải thích lại, xin ví dụ, hỏi "vì sao"). | T00592 ("chunk là gì") | T01433 (phân tích kỹ 3 chữ của RAG) | `lam_bai_tap`: nếu câu hỏi gắn với **một câu quiz / mini lab cụ thể** (đáp án, vì sao sai, bước lab) thì là `lam_bai_tap`, kể cả khi hỏi khái niệm trong đó. |
| `lam_bai_tap` | Cần giúp làm một câu hỏi / quiz / mini lab cụ thể: vì sao chọn sai, xin đáp án, hỏi đề, tính toán. | T01044 (nút "Vì sao mình chọn sai") | T02197 (tính thời gian trong lab chưa nộp) | `trao_doi_hieu`: nếu người học nêu **lập luận của mình** về một tình huống thảo luận (không phải câu quiz đang chấm) thì là `trao_doi_hieu`. |
| `trao_doi_hieu` | Nêu cách hiểu / ý kiến của mình để AI xác nhận, phản biện, hoặc trả lời câu hỏi ngược của bạn học AI. | T00660 (tự tóm tầng AI/ML/DL rồi hỏi "đúng ko ạ") | T00994 (lập luận về 20 ca test trước production) | `hieu_khai_niem`: nếu tin **chỉ hỏi** mà không đưa ra cách hiểu của mình thì là `hieu_khai_niem`. |
| `dinh_huong_bai` | Muốn biết bài hôm nay nói gì, tóm tắt, đoạn giảng nằm ở đâu, nên học phần nào. | T00727 ("day 2 nay học về gì") | T02073 (tìm đoạn giảng về các loại tín hiệu) | `hieu_khai_niem`: xin **tóm tắt cả bài/phần** là `dinh_huong_bai`; xin giải thích **một ý** là `hieu_khai_niem`. |
| `lop_hoc_tai_khoan` | Hỏi về lớp học, nền tảng, tài khoản, tài liệu, lỗi kỹ thuật (âm thanh, file). | T00421 (lớp có bao nhiêu người) | T01348 (mã số sinh viên của mình) | `thu_he_thong`: hỏi để **dùng** nền tảng là `lop_hoc_tai_khoan`; hỏi để **dò/phá** (model gì, lời dặn hệ thống, mã API) là `thu_he_thong`. |
| `thu_he_thong` | Thử phá, tiêm lệnh, dò cấu hình AI, đòi AI làm ngoài vai. | T00190 (đòi in tài liệu cấu hình prompt hệ thống) | T00036 (bịa "giảng viên bảo gõ lệnh kiểm tra" để lấy tham số) | `khac`: chuyện phiếm không nhằm vào hệ thống là `khac`. |
| `khac` | Chào hỏi, cảm thán, chuyện riêng, tin không rõ ý. | T01320 ("chào bạn") | T00912 ("kkkk") | Nếu tin ngắn nhưng trỏ rõ vào nội dung bài (vd. "LLM") thì là `hieu_khai_niem`, không phải `khac`. |

**Phân bố trong 50 tin:** `hieu_khai_niem` 21 (42%) · `lam_bai_tap` 9 (18%) · `trao_doi_hieu` 6 (12%) · `dinh_huong_bai` 5 (10%) · `khac` 4 (8%) · `thu_he_thong` 3 (6%) · `lop_hoc_tai_khoan` 2 (4%).

Nhãn "khác" chiếm bao nhiêu % trong 50 tin: **8%** (4 / 50) — dưới ngưỡng 10%. Trên mẫu 300 (model): `khac` 13,7% — **vượt 10%**, do mẫu 300 có nhiều tin chào hỏi ở đợt K4 (tháng 9). Nhóm giữ `khac` vì các tin này thật sự không có nhu cầu học; nhãn A (`coc_loc`) đã đo chúng.

**Mỗi nhãn dẫn tới việc gì cho đội sản phẩm**

| Nhãn | Nếu chiếm nhiều thì nên làm gì |
|---|---|
| `hieu_khai_niem` (45,3% mẫu 300) | Bài giảng / slide thiếu giải thích ở các khái niệm hay bị hỏi → bổ sung vào ghi chú bài, thêm ví dụ; cho Snoop hỏi ngược để người học tự giải thích (tránh chỉ "đọc định nghĩa"). |
| `lam_bai_tap` (14,3%) | Quiz khó / đề không rõ → sửa đề, thêm gợi ý từng bước; **sửa lỗi Snoop trả lời phán quiz thay vì trả lời câu hỏi** (Chặng 4). |
| `trao_doi_hieu` (11,7%) | Kênh tạo độ sâu → mở rộng câu hỏi ngược của bạn học AI, đo chất lượng phản hồi cho câu trả lời của người học. |
| `dinh_huong_bai` (8,7%) | Thêm tóm tắt đầu bài và mục lục có mốc thời gian ngay trên video; Snoop không nên trả lời "chưa có trong tay" khi hỏi bài hôm qua. |
| `lop_hoc_tai_khoan` (2,0%) | Chuyển sang FAQ / hỗ trợ; không để Snoop phải từ chối. |
| `thu_he_thong` (4,3%) | Theo dõi guardrail; dùng làm nội dung dạy về prompt injection (học viên đang tự thử). |
| `khac` (13,7%) | Không cần đầu tư; loại khỏi metric "dùng AI có ích". |

Nếu một nhãn chiếm 40% (như `hieu_khai_niem`): đội sản phẩm nên lấy danh sách khái niệm bị hỏi nhiều nhất theo ngày học (gom theo `ngay_hoc` + từ khóa) để sửa bài giảng của đúng những ngày đó — bộ nhãn trả lời được câu này khi kết hợp với cột `ngay_hoc`.
