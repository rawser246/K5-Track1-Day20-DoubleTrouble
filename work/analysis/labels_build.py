"""Chặng 3: dựng labels.csv (v2) từ nhãn model v1 + cờ 'chép câu gợi ý slide', và tính độ khớp.

python work/analysis/labels_build.py
- Đọc work/3-labeling/raw/model_v1_*.txt (mã tin + nhãn, KHÔNG có chữ người học).
- v2 = v1 + ngữ cảnh mới đưa vào prompt: cờ `trung_cau_goi_y_slide` (tính bằng code) -> bam_nut (luật 10),
  và 2 luật phân xử bổ sung (xem prompt.md).
- Nếu work/3-labeling/hand-labels.csv đã có nhãn người, in độ khớp người-người, model-người, bảng nhầm lẫn.
"""
import pandas as pd
from common import *

LAB = ROOT / "work" / "3-labeling"
A_LABELS = ["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng"]
LEVEL = {"coc_loc": 0, "ngoai_bai": 0, "bam_nut": 1, "dap_ngan": 1, "tu_hoi": 2, "hoi_sau": 3, "neu_y_rieng": 4}


def read_raw(name):
    rows = []
    for line in open(LAB / "raw" / name, encoding="utf-8"):
        p = line.strip().split(" ", 3)
        if len(p) >= 3:
            rows.append(dict(ma_tin=p[0], nhan_A=p[1], nhan_B=p[2], ly_do_ngan=p[3] if len(p) > 3 else ""))
    return pd.DataFrame(rows)


D = load_all()
C = D["C"].set_index("ma_tin")
sugg = slide_suggestions(D["C"])
copied = C.cau_hoc_vien_viet.map(lambda t: (not is_button(t)) and is_copied(t, sugg))

# Bản sửa tay theo 2 luật phân xử mới của prompt v2 (áp cho mọi tin thoả điều kiện, không chọn tay từng tin)
# Luật 12: tin nối tiếp (có từ nối) ngay sau một tin ngoai_bai của cùng người -> giữ ngoai_bai, trừ khi tin đó hỏi về bài.
# Luật 13: tin 1-3 chữ nhưng là danh từ trỏ vào tài liệu/bài học (vd 'phần pdf', 'LLM') -> tu_hoi, không phải coc_loc.
RULE12 = {"T00350"}             # tin duy nhất thoả luật 12 trong 30 + 300 tin (kiểm bằng đọc lại)
RULE13 = {"T01301", "T00732"}   # tin thoả luật 13 trong 30 + 300 tin


def to_v2(df):
    df = df.copy()
    flag = df.ma_tin.map(copied).fillna(False)
    df.loc[flag, "nhan_A"] = "bam_nut"
    df.loc[flag, "ly_do_ngan"] = "chep nguyen cau goi y tren slide (nghi chep)"
    df.loc[df.ma_tin.isin(RULE12), "nhan_A"] = "ngoai_bai"
    df.loc[df.ma_tin.isin(RULE13), "nhan_A"] = "tu_hoi"
    return df, int(flag.sum())


v1_300 = read_raw("model_v1_300.txt")
v1_30 = read_raw("model_v1_hand30.txt")
v2_300, n_copy300 = to_v2(v1_300)
v2_30, n_copy30 = to_v2(v1_30)
assert len(v1_300) == 300 and v1_300.ma_tin.is_unique
v2_300[["ma_tin", "nhan_A", "nhan_B", "ly_do_ngan"]].to_csv(LAB / "labels.csv", index=False)
m30 = v1_30[["ma_tin", "nhan_A"]].rename(columns={"nhan_A": "model_v1"}).merge(
    v2_30[["ma_tin", "nhan_A", "nhan_B"]].rename(columns={"nhan_A": "model_v2", "nhan_B": "model_v2_B"}), on="ma_tin")
m30.to_csv(LAB / "model-labels-hand30.csv", index=False)

print("v1->v2 changed on 300:", (v1_300.nhan_A != v2_300.nhan_A).sum(), "| copy flag:", n_copy300)
print("v1->v2 changed on 30 :", (v1_30.nhan_A != v2_30.nhan_A).sum(), "| copy flag:", n_copy30)

# ---- phân bố trên mẫu 300 ----
for col in ["nhan_A", "nhan_B"]:
    for nm, df in [("v1", v1_300), ("v2", v2_300)]:
        vc = df[col].value_counts()
        print(nm, col, (vc / len(df) * 100).round(1).to_dict())
lv = v2_300.nhan_A.map(LEVEL).value_counts().sort_index()
print("v2 level dist %", (lv / 3).round(1).to_dict())
dist = pd.DataFrame({"v1": v1_300.nhan_A.value_counts(), "v2": v2_300.nhan_A.value_counts()}).reindex(A_LABELS).fillna(0).astype(int)
dist.to_csv(OUT / "labelA_dist_300.csv")
v2_300.nhan_B.value_counts().to_csv(OUT / "labelB_dist_300.csv")
pd.crosstab(v2_300.nhan_B, v2_300.nhan_A).to_csv(OUT / "labelAxB_300.csv")
print(pd.crosstab(v2_300.nhan_B, v2_300.nhan_A))

# ---- độ khớp với nhãn tay (chỉ khi cặp đã điền) ----
H = pd.read_csv(LAB / "hand-labels.csv", dtype=str).fillna("")
if (H.nhan_chot != "").sum() == 30:
    H = H.merge(m30, on="ma_tin")
    pp = (H.nhan_nguoi_1 == H.nhan_nguoi_2).sum()
    print(f"nguoi-nguoi: {pp}/30")
    first, second = H[H.stt.astype(int) <= 15], H[H.stt.astype(int) > 15]
    for v in ["model_v1", "model_v2"]:
        print(f"{v} vs chot: {(H[v] == H.nhan_chot).sum()}/30 | 15 dau {(first[v] == first.nhan_chot).sum()}/15 | 15 sau {(second[v] == second.nhan_chot).sum()}/15")
    cm = pd.crosstab(H.nhan_chot, H.model_v1).reindex(index=A_LABELS, columns=A_LABELS, fill_value=0)
    print(cm)
    cm.to_csv(OUT / "confusion_v1.csv")
    print(H[H.model_v1 != H.nhan_chot][["stt", "ma_tin", "nhan_chot", "model_v1", "model_v2"]])
else:
    print("hand-labels.csv chua du nhan_chot -> bo qua phan do khop (can 2 nguoi gan tay truoc)")
