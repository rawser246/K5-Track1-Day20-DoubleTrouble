"""Chặng 4: phân nhóm người hoạt động (588, khoảng 07/10–30/11, đã lọc N1) theo số đếm hành vi.

Trục dùng để CHIA nhóm: số ngày học (04/05/08), số tuần học, số tin TỰ VIẾT (bỏ bấm nút + chép gợi ý slide),
số lần trả lời bạn học AI, số ý viết trong Sổ hiểu bài.
Trục dùng để SO SÁNH (không dùng để chia -> tránh vòng lặp): tỷ lệ video xem hết, retention tuần 2,
tỷ lệ tin bấm nút, mức nhãn A trên mẫu 300 tin.
"""
import json
import pandas as pd
from common import *

D = load_all()
C = D["C"]
sugg = slide_suggestions(C)
per = pd.read_csv(OUT / "per_learner.csv", index_col=0)
Cm = C[C.ma_hv.isin(per.index) & (C.thoi_diem_vn >= COMMON_START)].copy()
Cm["btn"] = Cm.cau_hoc_vien_viet.map(is_button)
Cm["cp"] = Cm.cau_hoc_vien_viet.map(lambda t: (not is_button(t)) and is_copied(t, sugg))
Cm["passive"] = Cm["btn"] | Cm["cp"]
per["own_msgs"] = Cm[~Cm.passive].groupby("ma_hv").size().reindex(per.index).fillna(0)
per["all_msgs"] = Cm.groupby("ma_hv").size().reindex(per.index).fillna(0)
per["passive_msgs"] = Cm[Cm.passive].groupby("ma_hv").size().reindex(per.index).fillna(0)


def seg(r):
    if r.days <= 2:
        return "1 Ghé qua"
    if r.weeks >= 2 and (r.own_msgs >= 5 or r.replies >= 2 or r.nb_entries >= 1):
        return "3 Học chủ động (pro)"
    return "2 Học đều"


per["nhom"] = per.apply(seg, axis=1)

# retention tuần 2 (để so sánh, KHÔNG dùng để chia)
V = D["V"]
learn = pd.concat([V[["ma_hv", "thoi_diem_vn"]], C[["ma_hv", "thoi_diem_vn"]],
                   D["NV"][["ma_hv", "thoi_diem_vn"]]])
learn = learn[learn.ma_hv.isin(per.index) & (learn.thoi_diem_vn >= COMMON_START)]
learn["w"] = learn.thoi_diem_vn.dt.to_period("W-SUN")
w0 = learn.groupby("ma_hv").w.min()
ws = learn.groupby("ma_hv").w.apply(set)
last_w = pd.Timestamp("2026-11-30").to_period("W-SUN")
per["elig_w2"] = [w0[h] + 2 <= last_w if h in w0 else False for h in per.index]
per["ret_w2"] = [(w0[h] + 2) in ws[h] if h in w0 else False for h in per.index]

# nhãn A của các tin trong mẫu 300
lab = pd.read_csv(ROOT / "work" / "3-labeling" / "labels.csv").merge(C[["ma_tin", "ma_hv"]], on="ma_tin")
lab["nhom"] = lab.ma_hv.map(per.nhom)
deep = lab.groupby("nhom").apply(lambda x: pd.Series({
    "tin_mau": len(x),
    "pct_hoi_sau_neu_y": round(100 * x.nhan_A.isin(["hoi_sau", "neu_y_rieng"]).mean(), 1),
    "pct_bam_nut": round(100 * (x.nhan_A == "bam_nut").mean(), 1),
    "pct_khong_ve_bai": round(100 * x.nhan_A.isin(["coc_loc", "ngoai_bai"]).mean(), 1)}))

g = per.groupby("nhom")
tab = pd.DataFrame({
    "so_nguoi": g.size(),
    "pct_nguoi_hd": (100 * g.size() / len(per)).round(1),
    "ngay_hoc_tv": g.days.median(),
    "video_mo_tv": g.opened_pairs.median(),
    "ty_le_xem_het_cap": (100 * g.full_videos.sum() / g.opened_pairs.sum()).round(1),
    "video_xem_het_tv": g.full_videos.median(),
    "pct_dung_AI": (100 * g.all_msgs.apply(lambda s: (s > 0).mean())).round(1),
    "tin_tu_viet_tv": g.own_msgs.median(),
    "pct_tin_bi_dong": (100 * g.passive_msgs.sum() / g.all_msgs.sum()).round(1),
    "pct_tra_loi_ban_hoc_AI": (100 * g.replies.apply(lambda s: (s > 0).mean())).round(1),
    "pct_mo_so": (100 * g.nb_open.apply(lambda s: (s > 0).mean())).round(1),
    "pct_viet_so": (100 * g.nb_entries.apply(lambda s: (s > 0).mean())).round(1),
    "ret_w2": g.apply(lambda x: f"{x[x.elig_w2].ret_w2.sum()}/{x.elig_w2.sum()} = {100 * x[x.elig_w2].ret_w2.mean():.1f}%"),
}).join(deep)
pd.set_option("display.width", 250)
print(tab.T)
tab.to_csv(OUT / "segments_table.csv")
per.to_csv(OUT / "per_learner_seg.csv")

pro = per[per.nhom.str.startswith("3")]
print("pro by nhom_lop:", pro.nhom_lop.value_counts().to_dict())
print(pro.sort_values("own_msgs", ascending=False)[["nhom_lop", "days", "weeks", "full_videos", "own_msgs", "passive_msgs", "replies", "nb_entries"]].head(20))
# pro nhắn nhiều nhưng chủ yếu bị động?
print("pro co >50% tin bi dong:", int((pro.passive_msgs > pro.own_msgs).sum()))
json.dump({"segments": tab.reset_index().to_dict("records")}, open(OUT / "segments.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1, default=str)
