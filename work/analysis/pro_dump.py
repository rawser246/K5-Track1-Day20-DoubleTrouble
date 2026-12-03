"""Xuất toàn bộ tin + tóm tắt hành vi của 4 pro user ra thư mục TẠM ngoài repo để đọc (có chữ người học -> không commit)."""
import sys, os
import pandas as pd
from common import *
PRO = ["HV2F457E", "HV2CCF09", "HVFE6ABE", "HVE1F2C5"]
tmp = sys.argv[1]
D = load_all(); C = D["C"]; sugg = slide_suggestions(C)
P = pd.read_csv(OUT / "video_pairs.csv")
with open(os.path.join(tmp, "lab20_pro.txt"), "w", encoding="utf-8") as f:
    for h in PRO:
        L = D["L"].set_index("ma_hv").loc[h]
        f.write(f"\n######## {h} nhom_lop={L.nhom_lop} khoa={L.khoa} tao={L.ngay_tao_tai_khoan}\n")
        v = D["V"][D["V"].ma_hv == h]
        days = sorted(set(v.thoi_diem_vn.dt.date) | set(C[C.ma_hv == h].thoi_diem_vn.dt.date))
        f.write("ngay hoat dong: " + ", ".join(str(d)[5:] for d in days) + "\n")
        f.write("gio: " + str(v.thoi_diem_vn.dt.hour.value_counts().sort_index().to_dict()) + "\n")
        p = P[P.ma_hv == h]
        f.write(f"cap video {len(p)}, xem het {int(p.full.sum())}, theo ngay_hoc: {p.groupby('ngay_hoc').full.agg(['sum','size']).T.to_dict()}\n")
        ne = D["NE"][D["NE"].ma_hv == h]
        f.write(f"so: {len(ne)} y, nho nhan xet: {ne.so_lan_nho_nhan_xet.tolist()}\n")
        for r in ne.itertuples():
            f.write(f"   SO {r.y_chinh} | {str(r.hoc_vien_viet)[:160]} || SNOOP: {str(r.snoop_nhan_xet)[:200]}\n")
        for r in C[C.ma_hv == h].sort_values("thoi_diem_vn").itertuples():
            tag = "BTN" if is_button(r.cau_hoc_vien_viet) else ("COPY" if is_copied(r.cau_hoc_vien_viet, sugg) else "")
            f.write(f"{r.ma_tin} {str(r.thoi_diem_vn)[5:16]} d{r.ngay_hoc} pos={r.vi_tri_trong_video_giay} {r.kieu} {tag} bai={r.dang_lam_bai if pd.notna(r.dang_lam_bai) else ''}\n")
            if pd.notna(r.loi_ai_dang_duoc_tra_loi):
                f.write(f"   AI_HOI: {str(r.loi_ai_dang_duoc_tra_loi)[:140]}\n")
            f.write(f"   TIN: {str(r.cau_hoc_vien_viet)[:200]}\n   AI: {str(r.cau_ai_tra_loi)[:260]}\n".replace("\r", ""))
print("ok")
