# Từ điển data Preclass · lab ngày 20

Data gốc của **Preclass**, nền tảng học trước buổi lớp có trợ giảng AI, từ 10/09 đến 30/11/2026. Mỗi dòng là một **dấu vết** hệ thống ghi lại khi người học làm một việc. Không có cột nào được tính sẵn, cũng không có nhãn đánh giá: phân loại và tổng hợp là việc của bạn.

Data chỉ gồm ba tính năng:

| Tính năng | Người học làm gì trên app | File |
|---|---|---|
| **Xem video bài giảng** | Mở video, xem, dừng, tua, chuyển tab, xem tới cuối | 03, 04 |
| **Trợ giảng AI** | Hỏi trợ giảng Snoop; bạn học AI (Ducky, Naveen, Cụt, Dino) tự lên tiếng theo mốc video, có khi hỏi ngược; người học trả lời họ hoặc gọi `@tên` | 05, 06 |
| **Sổ hiểu bài** (ra mắt **17/11/2026**) | Viết lại ý chính của bài bằng lời mình, nhờ Snoop nhận xét, nghe lại đoạn giảng, ôn lại | 07, 08 |

Thêm hai file nền: `01_learners.csv` (ai) và `02_app_sessions.csv` (vào app khi nào, bằng thiết bị gì, mở màn nào).

**Quy ước chung**
- `ma_hv`: mã giả của người học, dạng `HV3F9A2C`. Cùng người thì cùng mã ở mọi file.
- Thời gian đã đổi sang **giờ Việt Nam**, dạng `YYYY-MM-DD HH:MM:SS`.
- `ngay_hoc`: ngày học thứ mấy của khoá (1–28).
- Ô trống: hệ thống không ghi giá trị đó ở dòng này.
- **Mỗi file bắt đầu ghi một ngày khác nhau** (giờ Việt Nam): 05 chat từ 16/09 · 02 từ 25/09 · 04 từ 06/10 · 06 từ 07/10 · 08 từ 17/11 (ngày Sổ hiểu bài ra mắt). Vài cột trong file 05 lấy từ sự kiện nên chỉ có từ 23/09.
- `ngay_tao_tai_khoan`: phần lớn tài khoản được tạo **hàng loạt** khi nhập danh sách lớp (hơn 1.000 tài khoản cùng ngày 05/11, gần 1.000 cùng ngày 10/09). Đây không phải ngày người học bắt đầu dùng.

## 01_learners.csv · một dòng là một tài khoản (2.115)
| Cột | Nghĩa |
|---|---|
| `nhom_lop` | Nhóm lớp hoặc nhóm tài khoản, ghi nguyên như trong hệ thống (ví dụ `AI20K Level 3-4`, `3A`). Trống thì ghi `(không ghi)` |
| `khoa` | `K4`, `L2-L3`, hoặc trống |
| `ngay_tao_tai_khoan` | Ngày tạo tài khoản |

## 02_app_sessions.csv · một dòng là một lần vào app (5.560)
| Cột | Nghĩa |
|---|---|
| `su_kien` | `logged_in` đăng nhập · `logged_out` đăng xuất · `session_started` mở một phiên dùng app · `view_opened` mở một màn |
| `thiet_bi` | Với `session_started`: `computer`, `phone`, `tablet` |
| `man_hinh` | Với `view_opened`: `home` Trang chủ · `courses` Khoá học · `classroom` Lớp học AI · `review-track` · `feedback` Phản hồi · `sandbox` Bàn thử prompt · `assessment` · `progress` |

## 03_videos.csv · danh mục video (130)
`video` (mã video), `ngay_hoc`, `bai`, `do_dai_giay`. Đây là thông tin sản phẩm, không phải hành vi. 6 video không có độ dài (`do_dai_giay` trống).

## 04_video_events.csv · một dòng là một dấu vết của trình phát video (47.673)
| `su_kien` | Ghi khi | Các cột có giá trị |
|---|---|---|
| `video_opened` | Mở video | `mo_tu_giay`: bắt đầu phát từ giây nào (xem tiếp chỗ cũ thì lớn hơn 0) |
| `video_segments_flushed` | Trình phát gửi định kỳ những đoạn vừa phát, mỗi khi người học dừng, chuyển tab, rời trang hoặc video hết | `cac_doan_da_xem`: các đoạn đã phát kể từ lần gửi trước, dạng `bắt_đầu-kết_thúc` (giây), cách nhau bằng `;` · `ly_do_ghi`: `pause` dừng, `hidden` chuyển tab hay thu nhỏ, `unmount` rời trang, `ended` hết video · `so_lan_dung`, `so_lan_chuyen_tab`, `toc_do_phat` (1 = bình thường) |
| `video_seeked` | Tua | `tua_tu_giay`, `tua_den_giay`; `tua_qua_cau_hoi` = 1 nếu tua vượt qua một câu hỏi bật lên giữa video |
| `video_ended` | Video chạy tới giây cuối | — |

Muốn biết một người đã xem bao nhiêu phần của một video thì cộng các đoạn trong `cac_doan_da_xem` (đoạn trùng chỉ tính một lần), rồi chia cho `do_dai_giay` ở file 03. Nhiều dòng `video_segments_flushed` có `cac_doan_da_xem` trống: lần gửi đó không có đoạn mới.

## 05_tutor_chat.csv · một dòng là một tin người học gửi AI, kèm câu AI trả lời (2.213)
| Cột | Nghĩa |
|---|---|
| `ma_tin` | Mã tin, dạng `T00001` |
| `video`, `vi_tri_trong_video_giay` | Người học đang ở bài giảng nào, giây thứ mấy khi gửi. **Lưu ý:** cột `video` ở file này ghi tên bản lời giảng (dạng `Day04/d04-r2-v01.txt`), **không trùng** mã video ở file 03, 04. Muốn nối thì nối theo `ngay_hoc` |
| `kenh` | `video_question` hỏi trong khung trao đổi dưới video · `video_discussion_reply` trả lời một lời của bạn học AI · `session_question` hỏi trong buổi lớp ảo (bản cũ) |
| `kieu` | `question` hỏi · `reply` trả lời một lời của AI · `mention` gõ `@tên` gọi một bạn học AI |
| `agent_duoc_goi`, `agent_tra_loi` | Agent người học nhắn tới; agent thực sự trả lời |
| `dang_tra_loi_loi_ai_ma` | Với tin trả lời: mã lời AI đang được trả lời, nối với `loi_ai_ma` ở file 06. Chỉ có từ 23/09 |
| `loi_ai_dang_duoc_tra_loi` | Với tin trả lời: nguyên văn lời AI đó |
| `cau_hoc_vien_viet` | **Nguyên văn câu người học viết** (tên, email, số điện thoại, link đã thay bằng `[TÊN]`, `[EMAIL]`, `[SĐT]`, `[LINK]`) |
| `cau_ai_tra_loi` | Nguyên văn câu AI trả lời |
| `dang_lam_bai` | Khi người học hỏi lúc đang làm một câu hỏi hay mini lab: `chua_lam`, `dang_do`, `da_lam`, `lab_chua_nop`… |
| `lan_hoi_thu_ve_cung_cau` | Lần thứ mấy hỏi về cùng câu hay cùng bước. Chỉ có khi đang làm bài, nên phần lớn dòng để trống |
| `do_tre_ms` | AI trả lời mất bao lâu (mili giây). Chỉ có từ 23/09 |

Hai câu do app tự điền khi người học bấm nút: bôi đen chữ trên slide sinh ra câu "giải thích giúp mình đoạn này trong bài giảng: …"; nút sau câu trả lời sai sinh ra "Vì sao mình chọn sai câu này?".

Các agent: **Trợ giảng Snoop** trả lời câu hỏi. **Ducky Hay Hỏi** và **Naveen Thinking** hay hỏi ngược người học. **Cụt Tinh Nghịch** chêm lời. **Dino Thích Viết** ghi chú.

## 06_ai_classmate_messages.csv · một dòng là một lần lời bạn học AI hiện ra với một người học (16.577)
| Cột | Nghĩa |
|---|---|
| `agent` | Bạn học AI nào nói |
| `loi_ai_ma` | Mã lời nói (bài, module, đoạn). Cùng một lời hiện lại nếu người học xem lại đoạn đó |
| `vi_tri_trong_video_giay` | Lời hiện ở giây nào của video |

## 07_notebook_entries.csv · một dòng là một ý chính người học viết trong Sổ hiểu bài (104)
| Cột | Nghĩa |
|---|---|
| `module`, `y_chinh` | Phần bài và mã ý chính soạn sẵn mà người học viết về |
| `che_do` | `viet` tự viết lại ý · `on_tap` trả lời câu ôn |
| `hoc_vien_viet` | **Nguyên văn** bản người học viết (bản cuối cùng) |
| `snoop_nhan_xet` | Nhận xét của Snoop cho bản đó: phần đã đúng, rồi phần nên sửa, cách nhau bằng `|` |
| `so_lan_nho_nhan_xet` | Người học đã bấm nhờ nhận xét bao nhiêu lần (viết lại rồi nhờ lại thì tăng) |
| `tra_loi_khi_on_tap`, `snoop_nhan_xet_on_tap` | Câu trả lời khi ôn lại ý đó, và nhận xét của Snoop |

## 08_notebook_events.csv · một dòng là một thao tác trong Sổ hiểu bài (764)
| `su_kien` | Ghi khi | Cột có giá trị |
|---|---|---|
| `so_hieu_bai_opened` | Mở tab sổ | `module`, `so_y_cua_phan`, `so_y_da_viet` |
| `so_hieu_bai_reviewed` | Snoop nhận xét xong một bản viết | `y_chinh`, `che_do`, `lan_nho_nhan_xet` (lần thứ mấy) |
| `so_hieu_bai_nghe_lai` | Bấm nghe lại đoạn giảng của một ý | `y_chinh`, `so_giay` |
| `so_hieu_bai_closed` | Đóng tab sổ | `module`, `so_giay` (mở bao lâu) |
| `so_hieu_bai_on_tap_shown`, `…_clicked` | Thẻ nhắc ôn hiện ra, được bấm | `y_chinh` |
| `so_hieu_bai_bang_the_opened`, `…_closed` | Mở, đóng Bảng thẻ (sắp các ý thành sơ đồ) | `so_the` |

## hand_label_sheet.csv · 30 tin để gắn tay ở Chặng 3
30 tin chọn sẵn từ `05_tutor_chat.csv`, đủ các kiểu.
| Cột | Nghĩa |
|---|---|
| `stt`, `ma_tin` | Số thứ tự trên phiếu, mã tin (nối với file 05) |
| `loi_ai_dang_duoc_tra_loi` | Với tin trả lời: lời AI mà người học đang trả lời |
| `tin_truoc_cua_nguoi_hoc_trong_hoi_thoai` | Tin ngay trước của cùng người, cùng video, cách không quá 45 phút (nếu có) |
| `cau_hoc_vien_viet` | Tin cần gắn nhãn |
| `nhan_nguoi_1`, `nhan_nguoi_2`, `nhan_chot`, `ghi_chu` | Ô để cặp điền ngay trên phiếu này. Phiếu có chữ tin nên không nộp; khi nộp, chép mã tin và các cột nhãn sang `work/3-labeling/hand-labels.csv` |

## Giới hạn
- Bản xuất ngày 30/11, cũ hơn app hiện tại. Bạn có thể thấy trên app vài tính năng chưa có trong data (chuỗi ngày học, ghi chú tự do trong sổ…).
- Không có chữ người học gõ nháp, không có nhật ký quản trị.
- Luật che tên tự động đôi khi che nhầm cả chữ thường thành `[TÊN]`.
