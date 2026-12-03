# Chặng 2 · Đo và dựng dashboard

> Toàn bộ số tính lại được bằng: `python work/analysis/metrics.py` → `work/analysis/out/metrics.json` (và các bảng `.csv` tổng hợp). Luật dùng chung nằm ở `work/analysis/common.py`.
> Quy ước chung cho mọi tỷ lệ: **người học** = 2.036 tài khoản sau lọc N1; **người hoạt động** = 588 người có ≥1 dấu vết ở 02/04/05/06/08 trong **07/10–30/11** (khoảng mọi file chính đều ghi, xem N2).

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **North Star: bài chuẩn bị trọn / người học / tuần** | Số cặp người × ngày học có ≥ ½ số video của ngày học đó được xem hết (metric 3), chia cho số người có hành vi học trong tuần | 04 (`cac_doan_da_xem`, `video`, `ngay_hoc`, `thoi_diem_vn`), 03 (`do_dai_giay`, `ngay_hoc`) | Outcome (proxy) | Gần nhất với core action "chuẩn bị trọn một bài trước buổi lớp", đo theo nhịp tuần. Không tăng được bằng cách spam tin nhắn hay mở video. |
| 2 | **Activation 7 ngày** | % người xem hết ≥1 video trong 7 ngày kể từ dấu vết học đầu tiên | 04, 05, 08 (mốc bắt đầu); 04 + 03 (xem hết) | Outcome | Lần đầu người học nhận đúng giá trị cốt lõi (học trọn một video), không phải lần đầu đăng nhập. |
| 3 | **Tỷ lệ xem hết video** | % cặp người × video đã mở có ≥ 90% độ dài **phát thật** (hợp đoạn, đoạn trùng tính 1 lần, bỏ lượt phát nhanh hơn 2× thời gian đồng hồ) | 04 (`video_segments_flushed.cac_doan_da_xem`, `video_opened`, `toc_do_phat`, `thoi_diem_vn`), 03 (`do_dai_giay`) | Output → outcome trung gian | Metric của tính năng Video; là điều kiện cần của "hiểu". |
| 4 | **Retention tuần 2** (6 thành phần bên dưới) | % người có hành vi học ở tuần thứ 2 sau tuần học đầu tiên | 04, 05, 08 | Outcome | Người học có quay lại chuẩn bị bài tiếp theo không — theo nhịp tuần (Chặng 1). |
| 5 | **Dùng trợ giảng AI (tin tự viết)** | % người hoạt động có ≥1 tin tự viết cho AI (bỏ tin do nút sinh ra) | 05 (`cau_hoc_vien_viet`, `ma_hv`) | Output | Metric của tính năng AI; tách khỏi bấm nút để không đếm thao tác 1-click là "chủ động". |
| 6 | **Độ sâu trao đổi với AI** | % tin trong mẫu 300 có nhãn A `hoi_sau` hoặc `neu_y_rieng` | 05 + nhãn Chặng 3 (`work/3-labeling/labels.csv`) | Outcome (proxy) | AI "đã trả lời" chưa phải xong việc; độ sâu là dấu hiệu người học đang xử lý ý. |
| 7 | **Sổ hiểu bài: tỷ lệ viết sau ra mắt** | % người hoạt động từ 17/11 đã viết ≥1 ý và được Snoop nhận xét; kèm % viết lại sau nhận xét | 08 (`so_hieu_bai_opened`, `so_hieu_bai_reviewed`), 07 (`so_lan_nho_nhan_xet`) | Outcome (viết lại = tự giải thích được) | Metric của tính năng Sổ; viết bằng lời mình là bằng chứng gần nhất với "hiểu". |
| 8 | **Canh chừng: tỷ lệ Snoop từ chối "ngoài bài"** (+ độ trễ p90) | % tin tự viết mà câu trả lời của AI là từ chối ("chỉ trả lời trong phạm vi…", "nằm ngoài bài", "không trả lời được") | 05 (`cau_ai_tra_loi`, `do_tre_ms`) | Guardrail | Nếu đẩy metric 5–6 lên bằng cách siết/nới AI, chất lượng câu trả lời có thể xấu đi: từ chối nhầm làm người học bỏ hỏi. |

**Activation:** sự kiện bắt đầu = **dấu vết học đầu tiên** của người đó (sớm nhất trong 04/05/08, từ 07/10), *không* dùng ngày tạo tài khoản (hơn 1.000 tài khoản tạo cùng ngày 05/11 khi nhập danh sách) · sự kiện activation = **xem hết ≥1 video** (metric 3, mốc = lần gửi đoạn cuối của video đó) · khung thời gian = **7 ngày** (một tuần học). Kết quả: **27,3% (144 / 527)**; mẫu số = người có dấu vết học đầu tiên trước 23/11 (đủ 7 ngày quan sát). Phương án bỏ (tính từ ngày tạo tài khoản): 14,2% (83 / 584) — thấp giả vì đồng hồ chạy từ trước khi người học biết tới app.

**Retention (6 thành phần):**
1. **Ai:** 588 người hoạt động sau lọc N1; tính cohort cho người có hành vi học (04/05/08) — 584 người.
2. **Mốc bắt đầu:** tuần lịch (thứ Hai–Chủ nhật) chứa dấu vết học đầu tiên của người đó (tuần 0).
3. **Hành vi tính là quay lại:** có ít nhất một hành vi học trong tuần đó: mở/phát video (04), nhắn AI (05), hoặc thao tác Sổ hiểu bài (08). Chỉ đăng nhập (02) không tính.
4. **Nhịp:** tuần (theo kết luận nhịp ở Chặng 1).
5. **Kỳ đo:** tuần 1, 2, 3 sau tuần 0; thẻ KPI dùng **tuần 2**.
6. **Mẫu số:** người có tuần 0 + k ≤ tuần 30/11 (đủ thời gian để quan sát kỳ k). W1 = 227/581 = **39,1%**, W2 = 170/524 = **32,4%**, W3 = 88/499 = **17,6%**.

**North Star:** bài chuẩn bị trọn / người học / tuần · **Chỉ báo sớm:** activation 7 ngày (xem hết video đầu tiên trong tuần đầu) và % người trả lời bạn học AI (nhích trước độ sâu) · **Chỉ số canh chừng:** tỷ lệ Snoop từ chối "ngoài bài" trên tin tự viết (8,7%) + độ trễ p90 (4,7 giây); phụ: % cặp video có tua vượt câu hỏi bật lên (0,3%).

> "Gian" thế nào? Nếu thưởng theo số tin nhắn AI: bật thêm nút tự điền, cho bạn học AI hỏi liên tục → tin tăng, độ sâu không tăng (nhóm "Học đều" có 75,7% tin là bấm nút). Nếu thưởng theo "xem hết" dựa vào `video_ended`: cho tự chạy / tua tới cuối là đạt. North Star đã chặn cả hai bằng luật phát thật và gộp theo bài.

## Ba giả thuyết
1. **H1.** Người học **tự viết ≥1 tin cho AI** thì **xem hết video nhiều hơn và quay lại nhiều tuần hơn**, vì hỏi được chỗ vướng nên không bỏ ngang bài.
2. **H2.** Người học **viết Sổ hiểu bài** (sau 17/11) thì **quay lại học nhiều ngày hơn** sau ra mắt, vì sổ cho họ một việc cụ thể để làm với từng bài.
3. **H3.** Phần lớn tin nhắn gửi AI là **bị động** (bấm nút, đáp ngắn, chào hỏi), **không phải** hỏi sâu hay nêu ý; tin sâu tập trung ở kênh **trả lời bạn học AI**, vì câu hỏi ngược của bạn học AI buộc người học phải lập luận.

## Lọc tài khoản (Bước 2)

| Nhóm (`01.nhom_lop`) | Tài khoản | Có dấu vết | Tin chat | Tin / người hoạt động | Quyết định |
|---|---|---|---|---|---|
| `dev` | 5 | 3 | 134 | **44,7** | **Bỏ** — tên nhóm là đội phát triển; 6,1% toàn bộ chat đến từ 3 tài khoản; nội dung thử hệ thống từ 18/09 (trước khi lớp dùng), bấm nút hàng loạt. Tài khoản nhắn nhiều nhất của cả data (81 tin) thuộc nhóm này. |
| `labcoach-k3` | 21 | 0 | 0 | – | **Bỏ** — người hỗ trợ (coach), không phải người học. Không ảnh hưởng số vì không có dấu vết, nhưng phải bỏ khỏi **mẫu số** tổng tài khoản. |
| `(không ghi)` | 53 | 9 | 30 | 3,3 | **Bỏ ở phương án chính** — không thuộc danh sách lớp nào; 47 tài khoản tạo 15/09, 2 tài khoản tạo **cùng 13/10 và bắt đầu dùng cùng phút 18:00**, hỏi kiểu dò sản phẩm ("slide này ai làm", chửi thề, "có phải thầy … làm slide"). Không chắc là UAT, nên giữ làm phương án so sánh. |
| 3A, 3B, 2A, 2B (K4, L2-L3), AI20K Level 2, AI20K Level 3-4 | 2.036 | 674 | 2.049 | | **Giữ** |

- **Không lọc theo hành vi riêng lẻ:** các tài khoản trong lớp 3A/3B thử tiêm lệnh (vd. T00027, T00189, T00444) vẫn là **người học thật** (đó là hành vi học viên sau bài về prompt) → giữ tài khoản, xử lý ở mức tin nhắn bằng nhãn `ngoai_bai`.
- **Tài khoản chưa từng dùng:** 66,9% tài khoản người học (1.362 / 2.036) không có dấu vết nào trong toàn bộ data. 2A, 2B (296 tài khoản) gần như 0 dấu vết; AI20K Level 2: 17 / 362. → Chia cho tổng tài khoản sẽ ra những tỷ lệ rất thấp nói về **việc nhập danh sách**, không nói về sản phẩm. Vì vậy mọi tỷ lệ chính dùng mẫu số là người hoạt động.
- **Số chính đổi bao nhiêu khi lọc:**

| Số | Không lọc | Giữ (không ghi) | **Phương án chính** |
|---|---|---|---|
| Người hoạt động 07/10–30/11 | 598 | 595 | **588** |
| Tin chat 07/10–30/11 | 1.729 | 1.656 | **1.636** |
| % người hoạt động có tin tự viết | 30,1% | 29,9% | **29,8%** |
| Tin / người dùng AI cao nhất (top 1) | 81 (dev, toàn kỳ) | 72 | **72** |

Lọc đổi tỷ lệ ít (vì dev chỉ 3 người) nhưng đổi **số đếm tin nhắn và bảng xếp hạng "người dùng tích cực nhất"** — đúng chỗ dễ kết luận sai ở Chặng 4.

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ `dev`, `labcoach-k3`, `(không ghi)` | 588 người hoạt động; 29,8% dùng AI (tự viết) | (a) Không lọc · (b) chỉ bỏ dev + labcoach | (a) 598; 30,1% · (b) 595; 29,9% | Tên nhóm + hành vi (bảng trên). Nhóm không ghi tên không thuộc lớp nào, có dấu hiệu dò sản phẩm; bỏ là phương án thận trọng, và số đổi < 1,5% nên kết luận không phụ thuộc lựa chọn này. |
| N2 | Ai là người hoạt động, trong khoảng nào | Có ≥1 dấu vết ở **bất kỳ** file 02/04/05/06/08, chỉ trong **07/10–30/11** (khi 02, 04, 05, 06 đều đã ghi) | **588** | (a) Toàn bộ data từ 16/09 · (b) chỉ tính ai có phiên app (02) | (a) **674** · (b) 588 | Từ 16/09–06/10 chỉ có file chat ghi → 86 người (đợt K4) chỉ có tin chat, không thể có video/phiên → mọi tỷ lệ video tính trên mẫu số này bị kéo thấp giả. (b) trùng số trong khoảng chung (mọi người hoạt động đều có phiên), nhưng sẽ loại người chỉ chat nếu dùng cho toàn kỳ — nên không dùng 02 làm điều kiện. Người chỉ có chat: trong khoảng chung = **0** người. |
| N3 | Một lượt xem là gì · thế nào là xem hết | **Cặp người × video**; xem hết = hợp các đoạn đã phát (trùng tính 1 lần), **bỏ lượt phát có giây video > 2 × thời gian đồng hồ + 10 s** (tua lướt), ≥ 90% `do_dai_giay` | **40,2%** (1.982 / 4.930 cặp); 31,7% người đã mở video có ≥1 video xem hết | (a) Mỗi lần mở: `video_ended` / `video_opened` · (b) cặp có `video_ended` · (c) hợp đoạn không kiểm đồng hồ ≥ 90% · (d) cộng thẳng độ dài đoạn ≥ 90% · ngưỡng 80% / 95% | (a) **23,1%** · (b) 40,1% · (c) 41,2% · (d) 42,4% · 80%: 42,5% · 95%: 39,7% | (a) Mở lại video nhiều lần (tab, tải lại) làm phình mẫu số; người học hỏi "đã xem hết video chưa", không hỏi "mỗi lần mở có xem hết không". (b) `video_ended` sinh ra cả khi **tua tới cuối**: 97 cặp có `ended` nhưng phát < 90%, 61 cặp < 50%; ngược lại 152 cặp phát ≥ 90% nhưng không có `ended`. (c) Kiểm tay bắt được tua lướt vẫn ghi đoạn "đã phát" (cặp #4): 50 cặp bị đổi kết luận khi thêm kiểm đồng hồ. (d) Cộng thẳng đếm trùng đoạn xem lại: 946 cặp có tổng > 100%. Ngưỡng 90% (không 100%) chừa phần credit/kết cuối; số chỉ dao động 39,7–42,5% theo ngưỡng nên kết luận vững. 6 video thiếu độ dài (31 cặp) bị bỏ khỏi mẫu số. |
| N4 | Ai là người dùng Sổ hiểu bài, mẫu số | **Viết ≥1 ý và được Snoop nhận xét**, mẫu số = **người hoạt động từ 17/11** | **8,0%** (25 / 314); viết lại sau nhận xét 5,1% (16 / 314) | Tử số: mở tab sổ (113 người). Mẫu số: tổng tài khoản / người hoạt động 07/10–30/11 | Mở sổ: 5,6% tài khoản · 19,2% người hoạt động · **36,0%** người hoạt động từ 17/11. Viết: 1,2% tài khoản · 4,3% người hoạt động | Mở tab là thao tác (113 người mở, 88 người không viết gì). Mẫu số phải là người **có thể** thấy sổ (hoạt động sau ra mắt); chia cho người hoạt động cả kỳ phạt oan tính năng mới (4,3% vs 8,0%). Báo cả hai mức (mở 36,0% → viết 8,0%) để thấy phễu. |
| N5 | Thế nào là quay lại | Đếm **tuần có hành vi học** (04/05/08) | W2 = **32,4%** (170 / 524) | Đếm **phiên** (`session_started`) trong tuần | W2 = **18,7%** (98 / 524); W1 25,6% vs 39,1%; W3 9,0% vs 17,6% | Một phiên có thể kéo dài nhiều ngày (mở tab rồi để đó): 40,4% người có số ngày học > số phiên, 16 người có hành vi học mà **0 phiên**. Đếm phiên đếm thiếu gần một nửa lượt quay lại. Đếm ngày/tuần có hành vi học cũng loại được trường hợp chỉ đăng nhập mà không học. |

## Kiểm tay 10 cặp người × video (Bước 4)

Chọn ngẫu nhiên 10 cặp (`handcheck_sample.py`, `random_state=20`), đọc từng dòng 04 của cặp đó, tự kết luận trước rồi mới so với luật.

| # | Cặp | Dấu vết đọc được | Kết luận tay | Luật v1 (hợp đoạn) | Luật v2 (chọn) | Luật `video_ended` |
|---|---|---|---|---|---|---|
| 1 | HVCBC3F2 × d02-r2-v05 | 1 lần mở, không có đoạn nào | Không xem | Không ✓ | Không ✓ | Không ✓ |
| 2 | HV539DFD × d09-r2-v01 | Mở 2 lần, đoạn 0–77, rồi 0–113, 113–186, 186–212, 212–262 (ended), ~9 phút đồng hồ | Xem hết | Hết ✓ | Hết ✓ | Hết ✓ |
| 3 | HVFA75C6 × d05-r2-v02 | 0–174 (pause), 174–220 (ended), ~4 phút | Xem hết | Hết ✓ | Hết ✓ | Hết ✓ |
| 4 | HVFAD227 × d03-r2-v06 | Lần 1: 2 lần tua, đoạn 0–35; 47–103; 116–191 (ended) **trong 33 giây đồng hồ**. Lần 2: tua tới 82,7 rồi 83–191 trong 9 giây | **Không xem hết** (tua lướt) | Hết ✗ (93%) | Không ✓ | Hết ✗ |
| 5 | HV4F0E3E × d07-r2-v01 | 2 lần mở, không đoạn nào | Không xem | ✓ | ✓ | ✓ |
| 6 | HVDD0F67 × d01-r1-v02 | 1 lần mở | Không xem | ✓ | ✓ | ✓ |
| 7 | HV2FBEA3 × d15-r1-v03 | 0–87 (pause), 87–136 (ended), ~1 phút cho video 136 s | Xem hết | ✓ | ✓ | ✓ |
| 8 | HVD29C27 × d27-r1-v03 | Mở từ 358 s, tua 358→455, đoạn 455–649 (ended) trong 3 giây; mở lại tua 71→465 | **Không xem hết** | Không ✓ (30%) | Không ✓ | Hết ✗ |
| 9 | HVFE6ABE × d10-r2-v04 | 0–4, 4–172, 172–211, 211–217 (ended), ~4 phút | Xem hết | ✓ | ✓ | ✓ |
| 10 | HV4CB043 × d01-r1-v01 | 1 lần mở | Không xem | ✓ | ✓ | ✓ |

**Khớp: luật v2 (chọn) 10/10 · luật v1 9/10 · luật `video_ended` 8/10.** Lệch ở #4 (tua lướt vẫn sinh đoạn "đã phát" và `video_ended`) và #8 (tua tới cuối sinh `video_ended`). Ca #4 là lý do nhóm thêm kiểm thời gian đồng hồ vào luật (đổi kết luận của 50 / 4.930 cặp, 40,2% thay vì 41,2%). Đoạn xem lại tính 1 lần (hợp đoạn) — ca #2 xem lại 0–77 hai lần, cộng thẳng sẽ ra 129%.

Giới hạn: luật không phân biệt "phát khi tab bị ẩn" với xem thật; với #2, #9 có `hidden` nhưng thời gian đồng hồ khớp nên vẫn tính là xem.

## Đối chiếu với AI (Bước 4)

Đối chiếu bằng cách hỏi trực tiếp một công cụ AI khác (Gemini 4 Hydrogen (Medium), đọc thư mục `data/`, không dùng dữ liệu để huấn luyện) đúng hai câu hỏi dưới đây và dán nguyên văn câu trả lời:

**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên): Dựa trên bảng `01_learners.csv` (2.036 học viên sau khi loại `dev`, `labcoach-k3`, `(không ghi)`) và `04_video_events.csv`, nếu tính theo sự kiện `video_ended`: **36,0%** người đã từng mở video có ít nhất 1 video `video_ended` (**210 / 584** học viên); **10,3%** trên tổng số tài khoản học viên (**210 / 2.036**); nếu tính theo cặp người học × video đã mở: **39,8%** cặp có `video_ended` (**1.977 / 4.962** cặp). *(Lưu ý: `video_ended` chỉ ghi nhận khi chạm cuối video, chưa loại trừ trường hợp tua thẳng tới cuối).*
- Số của chúng tôi: **40,2%** cặp người × video đã mở được xem hết (phát thật ≥ 90%); **31,7%** người đã mở video có ≥1 video xem hết (185 / 583); đã lọc N1, khoảng 07/10–30/11.
- Các con số "đơn giản" có thể gặp: `video_ended` / `video_opened` = 2.264 / 10.082 = **22,5%** (không lọc); người có ≥1 `video_ended` / người mở video = 214 / 594 = **36,0%** (không lọc).
- Khác ở đâu, bên nào đúng hơn, theo tiêu chí nào: **Số của nhóm đúng hơn ở 4 / 5 tiêu chí; tiêu chí (2) hai bên như nhau**: (1) AI tách đúng đơn vị người và cặp nhưng mới đếm `video_ended` thay vì đoạn xem thật; (2) cả hai đều đã lọc `dev`, `labcoach-k3`, `(không ghi)`; (3) AI chưa loại trường hợp tua tới cuối — đây là **một trong các lý do** tỷ lệ theo người của AI (**36,0%**) cao hơn của nhóm (**31,7%**), cùng với (4) và (5), nên không tách riêng được phần chênh do tua; (4) AI không hợp đoạn `cac_doan_da_xem` nên không đo được độ phủ ≥90%; (5) AI tính toàn kỳ và chưa bỏ video thiếu `do_dai_giay` (4.962 cặp so với 4.930 cặp của nhóm ở khoảng 07/10–30/11). **Theo cặp**, số của AI (**39,8%**, cặp có `video_ended`) lại **thấp hơn** số của nhóm (**40,2%**, cặp phát thật ≥ 90%): đây là hai cách đếm khác nhau (có sự kiện kết thúc vs độ phủ phát thật), gần nhau một cách tình cờ — không có nghĩa AI đếm đúng. Một cặp có thể phát đủ ≥ 90% mà không chạm mốc cuối (không có `video_ended`), và ngược lại tua tới cuối thì có `video_ended` mà phát chưa đủ (61 cặp như vậy, xem Chặng 1).

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI: Dựa trên `01_learners.csv` và `05_tutor_chat.csv` (sau khi loại `dev`, `labcoach-k3`, `(không ghi)`): **14,3%** trên tổng số tài khoản học viên có phát sinh ít nhất 1 tin nhắn tới trợ giảng AI (**291 / 2.036** học viên; nếu không tính tin bấm nút là **12,9%**, tức **262 / 2.036**); **43,2%** trên tổng số học viên có hoạt động (có log ở `02_app_sessions.csv`, `04_video_events.csv` hoặc `05_tutor_chat.csv`: **291 / 674** học viên; nếu loại tin bấm nút là **38,9%**, tức **262 / 674**).
- Số của chúng tôi: **29,8%** người hoạt động có ≥1 tin **tự viết** (175 / 588); tính cả tin bấm nút: 34,9% (205 / 588). Trên tổng tài khoản người học: 175 / 2.036 = 8,6%.
- Con số "đơn giản" có thể gặp: người có tin chat / tổng tài khoản = 299 / 2.115 = **14,1%** (không lọc, toàn kỳ, tính cả nút và dev).
- Khác ở đâu, vì sao: **Số của nhóm chặt chẽ hơn** ở 3 điểm: (1) AI đã lọc `dev` (134 tin) và có tách tin bấm nút, nhưng chưa loại các tin **chép nguyên câu gợi ý trên slide** (nên tỷ lệ tự viết bị cao hơn); (2) AI tính trên **toàn kỳ** nên tử số (chat ghi từ 16/09) và mẫu số phiên (ghi từ 25/09) lệch khoảng thời gian, đẩy số người hoạt động lên 674 và tỷ lệ dùng lên **38,9%–43,2%**; (3) nhóm khóa về khoảng chung `07/10–30/11` (588 người hoạt động) và loại cả nút lẫn chép gợi ý để ra **29,8%**.

## Dashboard (Bước 5)

**Ảnh dashboard:** [`dashboard/dashboard.png`](dashboard/dashboard.png) · **Nguồn:** [`dashboard/dashboard-source.xlsx`](dashboard/dashboard-source.xlsx) (chỉ bảng tổng hợp) · dựng bằng `work/analysis/dashboard.py`

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| North Star | **0,39 → 0,48 → 0,16** (tuần 9/11 → 16/11 → 23/11) | Bài (ngày học) có ≥ ½ video xem hết / người học trong tuần | Người có hành vi học trong tuần: 393 / 198 / 240 | Outcome (proxy) |
| Activation 7 ngày | **27,3%** | Xem hết ≥1 video trong 7 ngày từ dấu vết học đầu tiên | 527 người có đủ 7 ngày quan sát | Outcome |
| Retention tuần 2 | **32,4%** | Có hành vi học ở tuần +2 sau tuần học đầu tiên | 524 người có đủ 2 tuần quan sát | Outcome |
| Xem hết video | **40,2%** | Cặp người × video có ≥ 90% phát thật | 4.930 cặp đã mở (có độ dài video) | Output → outcome trung gian |
| Dùng trợ giảng AI | **29,8%** (34,9% nếu tính nút) | Có ≥1 tin tự viết (không tính tin bấm nút) | 588 người hoạt động | Output |
| Canh chừng | **8,7%** · p90 4,7 s | Tin tự viết bị Snoop từ chối "ngoài bài" · độ trễ trả lời | 1.109 tin tự viết · 1.636 tin có độ trễ (07/10–30/11) | Guardrail |

So với gì: North Star so theo tuần; Activation so với cách tính từ ngày tạo tài khoản (14,2%); Retention so W1/W2/W3 và so cách đếm phiên (18,7%); Dùng AI so có/không tính nút.

### B. Theo tính năng
- **Video (B1):** đường "số cặp còn đang được phát" theo % độ dài: rơi mạnh nhất ở **10% đầu** (2.725 → ~2.450), rồi gần phẳng tới 98% (1.900). Chỗ có chuyện là **trước khi xem**: 1.995 / 4.930 cặp (40%) mở video mà không phát giây nào. Câu hỏi: *người học bỏ dở ở đâu?* → bỏ ngay từ đầu, không phải giữa video.
- **Trợ giảng AI (B2, B3):** B2 — mỗi chấm là 1 tin, trục ngang là giây trong video, trục dọc là ngày học; 47,9% tin tự viết gửi trong 2 phút đầu (nhiều tin ở giây 0 là chào / "hôm nay học gì"); tin bấm nút dồn ở giây 100–360 (chỗ có slide gợi ý). Tin dồn ở ngày 1–5. B3 — phân bố nhãn A trên mẫu 300: bấm nút 33,3%, tự hỏi 24,7%, hỏi sâu 10,7%, nêu ý riêng 5,0%, không về bài 19,0%. **Thẻ "dùng trợ giảng AI" KHÔNG tính tin bấm nút; tin cộc lốc vẫn được tính là "dùng"** (không có cách lọc cộc lốc trên toàn bộ data khi chưa gắn nhãn hết, nên độ sâu đo riêng ở B3).
- **Sổ hiểu bài (B4):** theo ngày từ 17/11: số người mở sổ (4–11 người/ngày, đỉnh 45 ngày 27/11), số người viết & được nhận xét (0–9), số người viết lại sau nhận xét (0–7). Phễu 17–30/11: 314 người hoạt động → 113 mở sổ → 25 viết → 16 viết lại.

### C. Phân nhóm người dùng (điền ở Chặng 4)
Xem `4-segments.md` và phần C trên dashboard: Ghé qua 315 (53,6%) · Học đều 211 (35,9%) · Học chủ động (pro) 62 (10,5%).

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **40% cặp người × video được mở mà không phát giây nào**, và đường bỏ dở rơi mạnh nhất ở 10% đầu; ai đã qua đoạn đầu thì phần lớn xem tới cuối (B1). Activation 7 ngày chỉ 27,3%. | Người học mở lướt nhiều video để xem bài có gì (nhiều lần mở cách nhau vài giây), hoặc trình phát/tab không chạy; đầu video là đoạn ôn bài cũ ("quay lại ngày ba…") nên dễ bỏ. | Kiểm: tỷ lệ "mở không phát" theo thiết bị (cần nối 02 với 04 theo phiên) và theo video. Thử: tóm tắt 1 câu + nút "nhảy vào phần mới" đầu video; đo lại activation 7 ngày. |
| 2 | **Kiểm H3 → đúng.** Chỉ **15,7%** tin trong mẫu 300 là hỏi sâu / nêu ý riêng; 33,3% là bấm nút hoặc chép câu gợi ý. Nhưng tin **trả lời bạn học AI** có **37,5% nêu ý riêng**, so với **1,2%** ở tin tự hỏi (n = 32 vs 260). | Câu hỏi ngược của Ducky/Naveen buộc người học phải lập luận; còn tự hỏi thì đa số là "X là gì". Kênh trả lời chỉ có 6,8% người hoạt động dùng. | Thử cho bạn học AI hỏi ngược ngay sau khi người học bấm nút / hỏi "X là gì". Kiểm lại trên toàn bộ tin (mẫu reply mới 32 tin). |
| 3 | **Kiểm H1 → đúng về tương quan, chưa chứng minh nhân quả.** Người có tin tự viết xem hết trung vị **24,6%** số video đã mở vs **0%** ở người không nhắn (trung bình 32,6% vs 9,4%; n = 174 vs 409); quay lại trung vị 2 tuần vs 1 tuần. **H2 → chưa đủ data:** người viết sổ có trung bình 3,2 ngày học sau 17/11 vs 2,4 (trung vị bằng nhau = 2; chỉ 25 người viết). North Star sụt từ 0,48 xuống **0,16** tuần 23/11. | H1: người vốn chăm thì vừa xem nhiều vừa hỏi nhiều (nhiễu do mức chăm). Sụt North Star tuần 23/11: lớp sang ngày 12–15 (video mới, ít người theo kịp) và nhiều người chỉ quay lại xem bài cũ. | H1: so trong cùng nhóm "Học đều" (cùng số ngày học) có/không hỏi AI. H2: chờ thêm 2–3 tuần hoặc thí nghiệm nhắc viết sổ. North Star: tách theo ngày học để xem bài nào làm tụt. |

Giả thuyết ở Bước 1 được kiểm: **H1 đúng (tương quan)**, **H2 chưa đủ data** (25 người viết, 2 tuần), **H3 đúng** (kiểm bằng nhãn Chặng 3).
