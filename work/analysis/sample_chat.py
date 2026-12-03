"""Lấy mẫu tin cho Chặng 3. Chỉ ghi MÃ TIN vào repo; bản có chữ ghi ra thư mục tạm ngoài repo để đọc/gắn nhãn.
- Lọc: bỏ tài khoản dev, labcoach-k3, (không ghi) (như N1).
- Mẫu 300 (chạy model): random_state=20. Mẫu 50 (dựng bộ nhãn B): random_state=7, lấy từ phần còn lại.
"""
import sys, tempfile, os
import pandas as pd
from common import *
D = load_all()
C = D["C"][D["C"].ma_hv.isin(learner_ids(D["L"]))].sort_values(["ma_hv", "thoi_diem_vn"]).copy()
# tin trước của cùng người, cùng video, cách <= 45 phút (giống phiếu tay)
C["prev_txt"] = C.groupby(["ma_hv", "video"]).cau_hoc_vien_viet.shift()
C["prev_t"] = C.groupby(["ma_hv", "video"]).thoi_diem_vn.shift()
C.loc[(C.thoi_diem_vn - C.prev_t) > pd.Timedelta(minutes=45), "prev_txt"] = None
C["prev_ai"] = C.groupby(["ma_hv", "video"]).cau_ai_tra_loi.shift()
C.loc[C.prev_txt.isna(), "prev_ai"] = None
s300 = C.sample(300, random_state=20)
s50 = C.drop(s300.index).sample(50, random_state=7)
s300[["ma_tin"]].to_csv(OUT / "sample_300_ids.csv", index=False)
s50[["ma_tin"]].to_csv(OUT / "sample_50_ids.csv", index=False)
tmp = sys.argv[1] if len(sys.argv) > 1 else tempfile.gettempdir()
def cut(x, n):
    return "" if pd.isna(x) else str(x).replace("\n", " ")[:n]
for name, df in [("s300", s300), ("s50", s50)]:
    with open(os.path.join(tmp, f"lab20_{name}.txt"), "w", encoding="utf-8") as f:
        for r in df.sort_values("ma_tin").itertuples():
            f.write(f"{r.ma_tin} | {r.kieu} | {r.kenh} | bai={r.dang_lam_bai if pd.notna(r.dang_lam_bai) else ''}\n")
            if pd.notna(r.loi_ai_dang_duoc_tra_loi): f.write(f"   AI_HOI: {cut(r.loi_ai_dang_duoc_tra_loi,160)}\n")
            if r.prev_txt: f.write(f"   TRUOC: {cut(r.prev_txt,100)} || AI_DA_TRA_LOI: {cut(r.prev_ai,120)}\n")
            f.write(f"   TIN: {cut(r.cau_hoc_vien_viet,220)}\n")
print("ok", len(s300), len(s50))
