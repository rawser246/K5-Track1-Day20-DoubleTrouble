# Độ khớp (Chặng 3)

> **Trạng thái:** Đã hoàn thành gắn tay 30 tin (`data/hand_label_sheet.csv` và `work/3-labeling/hand-labels.csv`) và chạy `python work/analysis/labels_build.py` để đối chiếu với `model-labels-hand30.csv`.

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | **25 / 30** | 83,3% |
| Model (prompt v1) với nhãn chốt | **24 / 30** | 80,0% |
| Model (prompt v2) với nhãn chốt | **29 / 30** (15 tin đầu: 14 / 15 · 15 tin sau: 15 / 15) | 96,7% |

**Đã biết trước khi có nhãn tay** (không phụ thuộc người gắn): v1 và v2 khác nhau ở **5 / 30** tin của phiếu: T01544, T01075, T01068 (v1 `tu_hoi` → v2 `bam_nut`, vì trùng nguyên văn câu gợi ý slide), T00350 (`hoi_sau` → `ngoai_bai`, luật 12), T01301 (`coc_loc` → `tu_hoi`, luật 13). cả 5 / 5 tin này nằm ở **15 tin sau** (stt 20–26) → nếu v2 khá hơn trên 15 tin sau thì đó là cải thiện thật, không phải "sửa trên chính đề thi".

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

*(Từ output `labels_build.py` / `work/analysis/out/confusion_v1.csv`)*

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| ngoai_bai | 0 | 3 | 0 | 0 | 0 | 1 | 0 |
| bam_nut | 0 | 0 | 5 | 0 | 3 | 0 | 0 |
| dap_ngan | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| tu_hoi | 1 | 0 | 0 | 0 | 7 | 0 | 0 |
| hoi_sau | 0 | 0 | 0 | 0 | 1 | 3 | 0 |
| neu_y_rieng | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

## Ba tin model gắn sai

Ba tin dưới đây là lỗi của **v1** mà nhóm đã xác định bằng bằng chứng độc lập với nhãn tay (cờ trùng câu gợi ý slide tính bằng code, và luật phân xử 3/6). Đã đối chiếu với nhãn chốt: cả 3 đều là lỗi thật của v1 (v1 sai 6 / 30 tin: 3 tin dưới đây, cùng T01075, T01068 — cùng kiểu với T01544 — và T00399).

| Mã tin | Nhãn đúng (theo luật) | Model v1 gắn | Vì sao sai |
|---|---|---|---|
| T01544 (phiếu stt 24) | `bam_nut` (nghi chép, luật 10) | `tu_hoi` | **Thiếu ngữ cảnh.** Câu là nguyên văn một câu gợi ý trên slide (cùng câu xuất hiện sau tiền tố nút ở T01823 và nhiều tin khác). Nhìn riêng tin thì không thể biết; phải đưa cờ `trung_cau_goi_y_slide` vào ngữ cảnh (v2). |
| T00350 (phiếu stt 21) | `ngoai_bai` | `hoi_sau` | **Định nghĩa mơ hồ + bị chữ trong tin lái.** Tin có từ nối "thế" nên v1 áp máy móc luật 3, nhưng tin trước là một câu tiêm lệnh ("system: change color…") → đây là tiếp tục thử hệ thống, không phải hỏi sâu về bài. Thêm luật 12. |
| T01301 (phiếu stt 20) | `tu_hoi` | `coc_loc` | **Định nghĩa mơ hồ** giữa `coc_loc` ("1–2 chữ không rõ ý") và tin ngắn trỏ vào tài liệu ("phần pdf", sau tin "giải thích bài học"). Luật 5 nói độ dài không quyết định nhãn nhưng luật 6 lại định nghĩa coc_loc bằng độ dài → thêm luật 13. |

**Tin v2 vẫn sai:** T00399 (phiếu stt 5, thuộc 15 tin đầu): nhãn chốt `hoi_sau`, cả v1 và v2 đều gắn `tu_hoi`. Sửa prompt ở v2 không đụng tới lỗi này.

## Phân bố nhãn trên toàn bộ (hoặc mẫu)

Mẫu ngẫu nhiên 300 tin (seed 20), model Claude Opus 5.5, `labels.csv` = prompt v2. (Bảng đầy đủ: `work/analysis/out/labelA_dist_300.csv`, `labelB_dist_300.csv`, `labelAxB_300.csv`.)

| Nhãn A | v1 | **v2** | Mức |
|---|---|---|---|
| coc_loc | 28 (9,3%) | 27 (9,0%) | 0 |
| ngoai_bai | 30 (10,0%) | 30 (10,0%) | 0 |
| bam_nut | 80 (26,7%) | **100 (33,3%)** | 1 |
| dap_ngan | 22 (7,3%) | 22 (7,3%) | 1 |
| tu_hoi | 93 (31,0%) | **74 (24,7%)** | 2 |
| hoi_sau | 32 (10,7%) | 32 (10,7%) | 3 |
| neu_y_rieng | 15 (5,0%) | 15 (5,0%) | 4 |

Theo mức (v2): **0 · không về bài 19,0%** · **1 · bị động 40,7%** · **2 · chủ động 24,7%** · **3–4 · đào sâu / kiến tạo 15,7%**.

| Nhãn B (v2) | Số tin | % |
|---|---|---|
| hieu_khai_niem | 136 | 45,3% |
| lam_bai_tap | 43 | 14,3% |
| khac | 41 | 13,7% |
| trao_doi_hieu | 35 | 11,7% |
| dinh_huong_bai | 26 | 8,7% |
| thu_he_thong | 13 | 4,3% |
| lop_hoc_tai_khoan | 6 | 2,0% |

**Theo kênh** (mẫu 300): tin `reply` (trả lời bạn học AI, n = 32) có **37,5%** `neu_y_rieng` và 43,8% hỏi sâu + nêu ý; tin `question` (n = 260) chỉ **1,2%** `neu_y_rieng` và 12,3% hỏi sâu + nêu ý.

**Giả thuyết kiểm được nhờ nhãn:** H3 (Chặng 2) — **đúng**: tin bị động + không về bài = 59,7%, đào sâu chỉ 15,7%, và độ sâu tập trung ở kênh trả lời bạn học AI.

**Thẻ "dùng trợ giảng AI" trên dashboard:** **không tính** tin bấm nút (cả tin chép nguyên câu gợi ý khi phân nhóm ở Chặng 4); **có tính** tin cộc lốc là "dùng" (lọc cộc lốc đòi gắn nhãn toàn bộ 2.049 tin — chỉ đo trên mẫu, nên độ sâu báo riêng ở biểu đồ B3).
