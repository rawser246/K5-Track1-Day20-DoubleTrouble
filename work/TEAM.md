# Nhóm DoubleTrouble

| | Họ tên | GitHub |
|---|---|---|
| Người 1 | Đoàn Công Hải (2A202603739) | rawser246 |
| Người 2 | Bùi Văn Lâm (2A202603400) | **[CẦN ĐIỀN]** |

## Ai làm phần nào

| Phần | Người làm chính | Người soát |
|---|---|---|
| Chặng 1 · Hiểu sản phẩm | Cả hai (mỗi người tự dùng thử, tự chụp ảnh Snoop) | Cả hai |
| Chặng 2 · Bộ metric | Người 1 | Người 2 |
| Chặng 2 · Tính từ data, ngã rẽ | Người 1 | Người 2 |
| Chặng 2 · Dashboard | Người 2 | Người 1 |
| Chặng 3 · Gắn tay 30 tin | Cả hai (gắn riêng từng người, không dùng AI) | — |
| Chặng 3 · Bộ nhãn B, chạy model, độ khớp | Người 2 | Người 1 |
| Chặng 4 · Phân nhóm, pro user | Cả hai (Người 1 đọc HV2F457E, HV2CCF09; Người 2 đọc HVFE6ABE, HVE1F2C5) | Chéo |
| Chặng 4 · Trả lời sếp | Người 1 | Người 2 |

Hai người đều phải bảo vệ được mọi phần.

## Cách chạy lại mọi con số

```
pip install pandas matplotlib openpyxl
cd work/analysis
python metrics.py        # Chặng 1–2: N1–N5, metric, out/metrics.json
python handcheck_sample.py   # 10 cặp kiểm tay
python labels_build.py   # Chặng 3: labels.csv, phân bố, độ khớp (khi đã có nhãn tay)
python segments.py       # Chặng 4: phân nhóm
python pro_stats.py      # Chặng 4: nhãn A của 4 pro user, độ sâu theo kênh
python dashboard.py      # work/dashboard/dashboard.png + dashboard-source.xlsx
```
(`sample_chat.py`, `pro_dump.py` ghi bản có chữ người học ra thư mục tạm **ngoài repo** để đọc; không commit các bản đó.)
