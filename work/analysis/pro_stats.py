"""Chặng 4: thống kê nhãn A của 4 pro user, độ sâu theo kênh (mẫu 300), và tín hiệu 'hiểu sai được sửa' trong Sổ hiểu bài."""
import pandas as pd
from common import *
LAB = ROOT / "work" / "3-labeling"
D = load_all(); C = D["C"]
p = pd.read_csv(LAB / "raw" / "pro_users_labelA.txt", sep=" ", names=["ma_hv", "ma_tin", "nhan_A"])
t = pd.crosstab(p.ma_hv, p.nhan_A)
t["tong"] = t.sum(1)
t["pct_sau(hoi_sau+neu_y)"] = (100 * (t.get("hoi_sau", 0) + t.get("neu_y_rieng", 0)) / t.tong).round(0)
t["pct_khong_ve_bai"] = (100 * (t.get("coc_loc", 0) + t.get("ngoai_bai", 0)) / t.tong).round(0)
print(t); t.to_csv(OUT / "pro_labelA.csv")
p = p.merge(C[["ma_tin", "kieu"]], on="ma_tin")
print("pro: % sau theo kieu", p.groupby("kieu").nhan_A.apply(lambda s: round(100 * s.isin(["hoi_sau", "neu_y_rieng"]).mean(), 1)).to_dict(),
      "| neu_y_rieng nam o reply:", f"{(p[p.nhan_A=='neu_y_rieng'].kieu=='reply').sum()}/{(p.nhan_A=='neu_y_rieng').sum()}")
lab = pd.read_csv(LAB / "labels.csv").merge(C[["ma_tin", "kieu"]], on="ma_tin")
ch = lab.groupby("kieu").nhan_A.apply(lambda s: pd.Series({"n": len(s), "pct_neu_y": round(100 * (s == "neu_y_rieng").mean(), 1),
                                                          "pct_hoi_sau_neu_y": round(100 * s.isin(["hoi_sau", "neu_y_rieng"]).mean(), 1)})).unstack()
print("mau 300 theo kieu\n", ch); ch.to_csv(OUT / "depth_by_channel_300.csv")
# Sổ hiểu bài: Snoop chỉ ra chỗ hiểu sai
NE = D["NE"][D["NE"].ma_hv.isin(learner_ids(D["L"]))]
mis = NE.snoop_nhan_xet.fillna("").str.contains(r"hiểu nhầm|chưa khớp|nhầm|chưa đúng|lệch|chưa chính xác|bị rối", case=False)
print("so entries", len(NE), "nguoi", NE.ma_hv.nunique(), "| Snoop chi ra cho hieu sai:", int(mis.sum()), f"({100*mis.mean():.0f}%)",
      "| entries nho nhan xet >=2:", int((NE.so_lan_nho_nhan_xet >= 2).sum()),
      "| trong so bi chi ra sai, viet lai >=2 lan:", int((mis & (NE.so_lan_nho_nhan_xet >= 2)).sum()))
