# Chặng 4 · Phân nhóm, pro user, trả lời sếp

> Tính bằng `python work/analysis/segments.py` và `pro_stats.py` (bảng: `work/analysis/out/segments_table.csv`, `pro_labelA.csv`). Nền: 588 người hoạt động 07/10–30/11 sau lọc N1.

## Định nghĩa nhóm

Ba trục dùng để **chia** (đều là số đếm hành vi): **độ đều đặn** = số ngày có hành vi học (04/05/08) và số tuần; **mức chủ động với AI** = số tin **tự viết** (bỏ tin bấm nút **và** tin chép nguyên câu gợi ý slide) + số lần trả lời bạn học AI; **mức dùng Sổ** = số ý đã viết (07).

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| Ghé qua | ≤ 2 ngày có hành vi học | **315** | 53,6% |
| Học đều | ≥ 3 ngày học, không đạt điều kiện pro | **211** | 35,9% |
| Học chủ động (pro) | ≥ 3 ngày học **và** ≥ 2 tuần **và** (≥ 5 tin tự viết **hoặc** ≥ 2 lần trả lời bạn học AI **hoặc** ≥ 1 ý viết trong Sổ) | **62** | 10,5% |

Ngưỡng: 2 ngày = trung vị số ngày học (nửa dưới gần như chỉ vào một đợt); 5 tin tự viết ≈ phân vị 90; 2 tuần để loại người chỉ hăng hái một đợt.

**Đã kiểm nhóm pro không lẫn tài khoản test, UAT, nội bộ:** (1) N1 đã bỏ `dev`, `labcoach-k3`, `(không ghi)` trước khi chia nhóm; (2) 62 pro thuộc: AI20K Level 3-4 = 59, 3B = 2, 3A = 1 — đều là nhóm lớp thật; (3) đếm "tin tự viết" đã bỏ tin bấm nút và tin chép gợi ý → không ai vào pro chỉ vì bấm nút; tuy vậy **11 / 62 pro có số tin bị động nhiều hơn tin tự viết** (vào pro nhờ trục khác, vd. HVFE6ABE nhờ Sổ); (4) "để video chạy tab khác" không giúp vào pro vì không có trục video trong định nghĩa, và luật xem hết đã bỏ lượt tua lướt. Nếu **không lọc N1**, tài khoản `dev` HV11B9E8 (81 tin, 128 phiên) sẽ đứng đầu bảng "người nhắn nhiều nhất".

## So sánh ba tính năng giữa các nhóm

Cột **in nghiêng** là chỉ số **không dùng để chia nhóm** (dùng để kết luận được); cột còn lại gần với trục chia, chỉ để mô tả, không kết luận "pro cao hơn" ở chúng.

| Nhóm | Video | Trợ giảng AI | Sổ hiểu bài | Quay lại |
|---|---|---|---|---|
| Ghé qua (315) | mở trung vị 2 video, xem hết 0; *tỷ lệ cặp xem hết **8,7%*** | 20,3% có nhắn AI; *21% tin là bị động*; *mẫu 300: 46% tin không về bài, 8% hỏi sâu/nêu ý (n = 37)* | *10,5% mở sổ*, 1,9% viết | *Retention W2: **5,0%** (13/259)* |
| Học đều (211) | mở 8, xem hết 1; *tỷ lệ cặp xem hết **51,0%*** | 38,4% có nhắn AI; tin tự viết trung vị 0; ***75,7% tin là bấm nút/chép***; *mẫu: 0% hỏi sâu/nêu ý (n = 74)* | *23,7% mở sổ*, 0% viết (theo định nghĩa) | *W2: **56,8%** (117/206)* |
| Pro (62) | mở 12,5, xem hết 4,5; *tỷ lệ cặp xem hết **49,0%*** | 96,8% có nhắn AI; tin tự viết trung vị 8; 48,4% trả lời bạn học AI; *26,5% tin bị động*; *mẫu: **26,9% hỏi sâu/nêu ý** (n = 134)* | *48,4% mở sổ*, 30,6% viết | *W2: **67,8%** (40/59)* |

Đọc bảng: **Pro không xem video "tốt hơn" Học đều** (49,0% vs 51,0% cặp xem hết) — họ khác ở **cách dùng AI** (bị động 26,5% vs 75,7%; đào sâu 26,9% vs 0%) và quay lại nhiều hơn (W2 67,8% vs 56,8%). Nhóm Học đều *có* dùng AI (38,4%) nhưng gần như chỉ bằng nút "giải thích đoạn này" / "Vì sao mình chọn sai". Mỗi nhóm đủ đông (62–315 người) cho so sánh mô tả; riêng cột "mẫu 300" của Ghé qua chỉ có 37 tin → chỉ tham khảo.

## Chân dung 4 pro user (mỗi người đọc 2)

Chọn 4 người khác nhau về trục vào pro: nhiều tin tự viết nhất (HV2F457E), nhiều lần trả lời bạn học AI nhất (HV2CCF09), nhiều ý Sổ nhất (HVFE6ABE), và một người cân bằng (HVE1F2C5). Cả 4 thuộc nhóm lớp **AI20K Level 3-4** (không phải tài khoản test). Nhãn A của **toàn bộ 172 tin** của 4 người: `work/3-labeling/raw/pro_users_labelA.txt` (model Claude Opus 5.5, prompt v2; nhóm đọc lại toàn bộ hội thoại).

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| HV2F457E | 15 ngày (10/11–28/11), gần như ngày nào cũng vào; nhiều nhất 20h tối | Khái niệm nền (API, MCP, AI vs LLM), tóm tắt bài, **xin file / slide / gửi email / gọi điện**, hỏi model gì; phần lớn ở giây 0 của video | 49 tin: tự hỏi 28 · cộc lốc 8 · ngoài bài 8 · hỏi sâu 2 · nêu ý 2 · bấm nút 1 → **8% sâu, 33% không về bài** | **Chỉ nhắn nhiều.** Lặp cùng câu 3 lần (T01382–T01384, T01385/T01389/T01391), xem hết chỉ 4/17 video | Hiểu, nhưng ở mức định nghĩa; có lúc thử xin tài liệu thay vì học | **2/5 tốt.** T00986 đúng, rõ ✓ · T01346 đúng ✓ · T00991 **sai việc**: hỏi "MCP là gì" thì Snoop trả "Bạn chọn B là đúng rồi" (phán quiz) → phải hỏi lại T00992 ✗ · T01378 **từ chối nhầm** ("ngoài bài giảng") rồi T01379 cùng câu lại nói "bài hôm nay định nghĩa…" ✗ · T01381 trả lời lạc (trích câu chào) ✗ | Người 1 |
| HV2CCF09 | 5 ngày (10, 11, 12, 15, 17/11), dồn 9–10h sáng và 22–23h | Hầu hết là **trả lời câu hỏi ngược của Ducky/Naveen** về ngưỡng chất lượng, workflow vs agent, idempotency | 38 tin: nêu ý riêng 16 · đáp ngắn 19 · hỏi sâu 2 · tự hỏi 1 → **47% sâu** | **Sâu thật**: lập luận có lý do ("hoàn phí vừa ảnh hưởng khách vừa ảnh hưởng doanh nghiệp…", T01004; "gửi đi mà sai thì không thu hồi được", T01441). Xem hết 21/24 video | Để hiểu, tự kiểm cách hiểu | **4/5 tốt.** T00978, T00983, T01011 đúng, rõ ✓ · T01420 khi người học nói "mình ko biết", Snoop giảng lại đúng ✓ · chuỗi T01001→T01010: bạn học AI **hỏi dồn 3–4 lượt "nhưng cụ thể…"**, câu trả lời của người học ngắn dần ("có thể là cả hai", T01008) ~ | Người 1 |
| HVFE6ABE | 15 ngày (09/11–25/11), sáng sớm 5–9h và 22–23h | Bấm nút giải thích slide và "Vì sao chọn sai" (59% tin); tự hỏi ví dụ, so sánh; **19 ý trong Sổ**, nhờ nhận xét 2–3 lần ở nhiều ý | 51 tin: bấm nút 30 · tự hỏi 11 · nêu ý 6 · hỏi sâu 3 · đáp ngắn 1 → **18% sâu trong chat**, nhưng **sâu ở Sổ**: tự viết lại 19 ý, Snoop chỉ ra 2 chỗ hiểu sai (knowledge cutoff, memory) | **Sâu thật, nhưng độ sâu nằm ở Sổ và ở các câu tự liên hệ** ("Agent Card giống thẻ sinh viên?", T01681; so phí tin nhắn người–người, T01491). Xem hết 53/57 video | Để hiểu; bấm "Vì sao chọn sai" sau mỗi câu quiz sai | **2/5 tốt.** T00830 đúng ✓ · T01491 đúng, có liên hệ ✓ · T00833/T00834 **từ chối nhầm**: vừa giải thích chi phí chìm ở T00832 rồi lại nói "chưa được nhắc tới" ✗ · T00972 bạn học AI đáp **lạc** (lặp câu chào "Yorn đây!") sau một câu nêu ý rất tốt ✗ · T01707 hỏi confusion matrix thì nhận câu phán quiz ✗ | Người 2 |
| HVE1F2C5 | 12 ngày (09/11–30/11), giờ hành chính 10–12h, 17–18h | Viết lại prompt, few-shot, system vs instruction prompt; trả lời bạn học AI; hỏi ví dụ về lọc kết quả công cụ khi làm quiz | 34 tin: hỏi sâu 10 · đáp ngắn 9 · nêu ý 6 · tự hỏi 6 · bấm nút 3 → **47% sâu** | **Sâu thật**: tự viết lại prompt có ngữ cảnh (T00846), đưa ví dụ phản biện (T00847), tự đặt giả thuyết (T01142) | Để hiểu; nhiều lần xin ví dụ cụ thể | **2/5 tốt.** T00846 nhận xét đúng, cụ thể ✓ · T01730 đúng ✓ · T01725–T01728: hỏi "cho ví dụ" **4 lần**, Snoop lặp lại đúng một câu phán quiz "Bạn chọn A là đúng" ✗ · T01141 từ chối "chưa có căn cứ" khi người học nhờ giải thích câu bạn học AI vừa hỏi ✗ · T00976 từ chối ví dụ capabilities ✗ | Người 2 |

**Kết luận độ sâu:** 3 / 4 pro user **sâu thật** (≥ 18% tin hỏi sâu/nêu ý, cộng Sổ hoặc xem hết > 85% video); 1 / 4 (HV2F457E) **chỉ nhắn nhiều** — vào pro vì 49 tin "tự viết", nhưng một phần ba là chào hỏi / thử hệ thống. → Số đếm tin tự viết là trục chia nhóm tốt hơn tổng số tin, nhưng vẫn chưa phải độ sâu.

## So với số đông

- **Pro làm gì mà nhóm khác không làm?** (1) **Trả lời bạn học AI**: 48,4% pro vs 3,8% Học đều vs 0,6% Ghé qua; ở 4 pro user, **22 / 30 tin `neu_y_rieng` nằm ở kênh trả lời** bạn học AI. (2) **Viết lại sau nhận xét** trong Sổ (30,6% pro viết sổ). (3) **Hỏi lại khi chưa hiểu** thay vì bỏ qua (hỏi sâu 10,7% mẫu chung, nhưng 29% tin của HVE1F2C5).
- **Nhóm khác có làm, chỉ ít hơn?** Có: Học đều dùng AI (38,4%) nhưng 75,7% là bấm nút — cùng một tính năng, khác cách dùng. Mẫu 300 cho thấy kênh trả lời tạo độ sâu ở mọi người (37,5% nêu ý riêng), không riêng pro → **dạy được qua thiết kế**: đưa người Học đều vào kênh trả lời (bạn học AI hỏi ngược ngay sau khi họ bấm nút).
- **Pattern lặp ở ≥ 2–3 người:** (a) Snoop trả lời phán quiz thay vì câu hỏi: 3 / 4 pro (HV2F457E, HVFE6ABE, HVE1F2C5) và toàn data 14 tin / 10 người; (b) từ chối nhầm "ngoài bài/chưa có căn cứ" với nội dung trong bài: 3 / 4 pro (HV2F457E, HVFE6ABE, HVE1F2C5); (c) chuỗi bạn học AI hỏi dồn làm câu trả lời ngắn dần: HV2CCF09, HVE1F2C5 (T00898–T00900).

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Độ sâu đến từ câu hỏi ngược của bạn học AI, không đến từ việc người học tự hỏi nhiều.** Ở 4 pro, 22/30 tin nêu ý riêng là tin trả lời bạn học AI; trên mẫu 300, tin trả lời có 37,5% nêu ý riêng vs 1,2% ở tin tự hỏi. Dẫn chứng: T01004 (HV2CCF09) lập luận "hoàn phí vừa ảnh hưởng khách hàng, vừa ảnh hưởng doanh nghiệp"; T00899 (HVE1F2C5) tự định nghĩa "nén là tóm tắt các ý chính… bao gồm cả phần giữa"; T00972 (HVFE6ABE) đưa ví dụ của chính mình khi trả lời Naveen. Ngược lại HV2F457E — gần như không trả lời bạn học AI (2 lần) — có 49 tin nhưng chỉ 8% sâu. **Nhưng** kênh này chỉ 6,8% người hoạt động dùng, và câu hỏi dồn quá nhiều lượt làm câu trả lời ngắn dần (T01008 "có thể là cả hai", T00900 "Lọc ra các ý chính thôi").
2. **Pro user vướng cùng một lỗi của Snoop: trả lời sai việc khi người học đang ở trạng thái làm quiz, và từ chối nhầm nội dung trong bài.** HV2F457E hỏi "MCP là gì??" (T00991) → Snoop đáp "Bạn chọn B là đúng rồi"; HVFE6ABE hỏi cách tính confusion matrix (T01707) → nhận lại câu phán đáp án; HVE1F2C5 xin ví dụ 4 lần (T01725–T01728) → Snoop lặp đúng một câu phán quiz. Từ chối nhầm: T00833 (HVFE6ABE, vừa được giải thích chi phí chìm thì lại bị bảo "chưa được nhắc tới"), T01378 (HV2F457E), T01141 (HVE1F2C5). Người dùng nhiều nhất là người gặp lỗi nhiều nhất → lỗi này đánh trúng nhóm có giá trị nhất, và làm số tin "hỏi sâu" phình lên vì phải hỏi lại (output tăng, outcome không tăng).

**Đề xuất cho sản phẩm:** (1) **Sửa ngay** định tuyến của Snoop: khi `dang_lam_bai = da_lam` nhưng câu hỏi không nhắc tới câu quiz, trả lời câu hỏi chứ không phán đáp án; thêm kiểm "đã trả lời câu y hệt cho người này chưa" để không lặp. Đo bằng chỉ số canh chừng mới: % lượt người học phải hỏi lại cùng ý trong 5 phút. (2) **Chuyển người Học đều từ bấm nút sang trả lời**: sau mỗi lần bấm "giải thích đoạn này", cho một bạn học AI hỏi ngược đúng 1 câu ngắn về chính đoạn đó (giới hạn 2 lượt dồn hỏi), rồi đo tỷ lệ tin `neu_y_rieng` và retention W2 của nhóm Học đều trước/sau.

**Sự kiện còn thiếu:** **`quiz_answered`** — mỗi lần trả lời câu hỏi bật lên: mã câu, đáp án chọn, đúng/sai, lần thử thứ mấy, có hỏi Snoop trước khi trả lời không. Hiện log chỉ có nút "Vì sao mình chọn sai" (chỉ thấy một phần câu **sai**), không có câu đúng → không đo được "hiểu bài". Kèm theo: nút **"Đã hiểu / Chưa hiểu"** dưới mỗi câu trả lời của Snoop (`tutor_answer_rated`) và `video_visible_seconds` (giây video phát khi tab đang hiển thị).

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận:** **Chưa đủ chứng cứ để nói "giúp hiểu bài"** — Preclass đang giúp được một nhóm nhỏ *chuẩn bị bài* (xem trọn, tự giải thích lại), nhưng log không ghi được người học có hiểu hay không; **tính năng AI đáng đầu tư tiếp, nhưng đầu tư vào chất lượng và cách hỏi ngược, không phải vào số tin nhắn**.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **27,3%** activation 7 ngày; North Star 0,39 → 0,48 → **0,16** bài chuẩn bị trọn/người/tuần | Xem hết ≥1 video (≥90% phát thật) trong 7 ngày từ dấu vết học đầu tiên · bài có ≥½ video xem hết / người học trong tuần | 527 người có đủ 7 ngày quan sát · người có hành vi học trong tuần (393 / 198 / 240) |
| **15,7%** tin nhắn AI là hỏi sâu hoặc nêu ý riêng (40,7% bị động, 19,0% không về bài); tin **trả lời bạn học AI**: **37,5%** nêu ý riêng vs 1,2% tin tự hỏi | Nhãn A (ICAP rút gọn) gắn bằng Claude Opus 5.5, prompt v2 | Mẫu ngẫu nhiên 300 tin (seed 20) sau lọc N1; reply n = 32, question n = 260 |
| Retention tuần 2: **67,8%** ở nhóm học chủ động với AI/Sổ vs **56,8%** nhóm Học đều (cùng ≥3 ngày học) vs 5,0% nhóm Ghé qua | Có hành vi học ở tuần +2 sau tuần học đầu tiên | Người có đủ 2 tuần quan sát: 59 / 206 / 259 |

**Một đề xuất cho đội sản phẩm:** sửa lỗi Snoop trả lời "phán quiz" / từ chối nhầm (gặp ở 3/4 pro user) **và** gắn một câu hỏi ngược của bạn học AI sau mỗi lần người học bấm nút giải thích — rồi đo tỷ lệ `neu_y_rieng` và retention W2 của nhóm Học đều (211 người, 75,7% tin là bấm nút) trước/sau trong 2 tuần.

**Một điều tracking còn thiếu:** sự kiện **trả lời câu hỏi bật lên (đúng/sai, lần thử)** — không có nó thì không có outcome "hiểu bài" nào ngoài proxy hành vi; cùng với đánh giá "đã hiểu / chưa hiểu" cho từng câu trả lời của Snoop.
