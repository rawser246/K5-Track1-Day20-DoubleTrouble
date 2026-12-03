"""Tính toàn bộ số cho Chặng 1, 2 (và phần số của Chặng 4).

python work/analysis/metrics.py   -> in số ra màn hình + ghi work/analysis/out/*.csv|json (chỉ số tổng hợp)
"""
import json
import re
import numpy as np
import pandas as pd
from common import *

D = load_all()
L, S, VD, V, C, A, NE, NV = (D[k] for k in ["L", "S", "VD", "V", "C", "A", "NE", "NV"])
R = {}  # kết quả để ghi json


def pct(a, b):
    return round(100 * a / b, 1) if b else float("nan")


def say(k, v):
    R[k] = v
    print(f"{k}: {v}")


# =====================================================================
# 0. Dấu vết theo người (mọi file)
# =====================================================================
def traces(ids=None, start=None, end=END):
    """Bảng (ma_hv, ngày, nguồn) từ mọi file hành vi."""
    parts = []
    for name, df in [("02", S), ("04", V), ("05", C), ("06", A), ("08", NV)]:
        x = df[["ma_hv", "thoi_diem_vn"]].copy()
        x["src"] = name
        parts.append(x)
    t = pd.concat(parts)
    if ids is not None:
        t = t[t.ma_hv.isin(ids)]
    if start is not None:
        t = t[t.thoi_diem_vn >= start]
    t = t[t.thoi_diem_vn <= end]
    t["d"] = t.thoi_diem_vn.dt.normalize()
    return t


T_all = traces()
active_any = set(T_all.ma_hv)

# =====================================================================
# 1. N1 lọc tài khoản
# =====================================================================
g = L.groupby("nhom_lop").agg(tai_khoan=("ma_hv", "size"))
g["co_dau_vet"] = L.groupby("nhom_lop").ma_hv.apply(lambda s: s.isin(active_any).sum())
g["tin_chat"] = C.merge(L, on="ma_hv").groupby("nhom_lop").size()
g["tin_chat_moi_nguoi_hd"] = (g.tin_chat / g.co_dau_vet).round(1)
g = g.fillna(0)
print(g)
g.to_csv(OUT / "n1_groups.csv")

ids_main = learner_ids(L)                      # bỏ dev, labcoach, (không ghi)
ids_keep_unl = learner_ids(L, keep_unlabeled=True)
ids_nofilter = set(L.ma_hv)
say("n_accounts", len(L))
say("n_learner_accounts_main", len(ids_main))
say("dev_chat_share_pct", pct(C[C.ma_hv.isin(L[L.nhom_lop == 'dev'].ma_hv)].shape[0], len(C)))

# =====================================================================
# 2. N2 người hoạt động
# =====================================================================
def active_set(ids, start=None, src=None):
    t = traces(ids, start)
    if src:
        t = t[t.src.isin(src)]
    return set(t.ma_hv)

act_main = active_set(ids_main, COMMON_START)          # chọn: mọi file, khoảng chung 07/10–30/11
act_full = active_set(ids_main)                          # bỏ: toàn bộ data từ 16/09
act_sess = active_set(ids_main, COMMON_START, ["02"])    # bỏ: chỉ tính ai có phiên app
say("N2_active_common_window_anyfile", len(act_main))
say("N2_active_full_period_anyfile", len(act_full))
say("N2_active_common_window_sessions_only", len(act_sess))
chat_only = active_set(ids_main, COMMON_START) - active_set(ids_main, COMMON_START, ["02", "04"])
say("N2_chat_or_classmate_only_no_session_no_video", len(chat_only))
say("N1_active_nofilter_common", len(active_set(ids_nofilter, COMMON_START)))
say("N1_active_keep_unlabeled_common", len(active_set(ids_keep_unl, COMMON_START)))
say("never_any_trace_main_pct", pct(len(ids_main - act_full), len(ids_main)))

# =====================================================================
# 3. N3 xem hết
# =====================================================================
P = video_pairs(V, VD)
P = P[P.do_dai_giay.notna()]   # 6 video thiếu độ dài -> không tính được %, bỏ khỏi mẫu số
Pm = P[P.ma_hv.isin(act_main)]
opens = V[(V.su_kien == "video_opened") & V.ma_hv.isin(act_main) & V.video.isin(P.video)]
ended = V[(V.su_kien == "video_ended") & V.ma_hv.isin(act_main) & V.video.isin(P.video)]
say("N3_pairs", len(Pm))
say("N3_A_per_open_ended_over_opened_pct", pct(len(ended), len(opens)))
say("N3_B_pair_has_ended_pct", pct((Pm.n_ended > 0).sum(), len(Pm)))
for thr in (0.8, 0.9, 0.95):
    say(f"N3_C_pair_union_ge_{int(thr*100)}_pct", pct((Pm.cov_union >= thr).sum(), len(Pm)))
say("N3_E_pair_real_union_ge_90_pct_MAIN", pct((Pm.cov_real >= 0.9).sum(), len(Pm)))
say("N3_pairs_with_implausible_play", int((Pm.n_implausible_plays > 0).sum()))
say("N3_union90_but_real_lt90", int(((Pm.cov_union >= 0.9) & (Pm.cov_real < 0.9)).sum()))
say("N3_D_pair_raw_sum_ge_90_pct", pct((Pm.cov_raw >= 0.9).sum(), len(Pm)))
say("N3_pairs_raw_over_100pct", int((Pm.cov_raw > 1.0).sum()))
fake_end = Pm[(Pm.n_ended > 0) & (Pm.cov_union < 0.9)]
say("N3_ended_but_union_lt90", len(fake_end))
say("N3_ended_but_union_lt50", int((fake_end.cov_union < 0.5).sum()))
say("N3_union_ge90_but_no_ended", int(((Pm.cov_union >= 0.9) & (Pm.n_ended == 0)).sum()))
say("N3_pairs_opened_zero_played", int((Pm.watched_union == 0).sum()))
Pm = Pm.assign(full=watched_full(Pm))
# Câu hỏi "bao nhiêu % người học xem hết video" theo mức người
per_person = Pm.groupby("ma_hv").full.agg(["sum", "size"])
viewers = per_person.index
say("people_opened_video", len(viewers))
say("people_ge1_full_pct_of_viewers", pct((per_person["sum"] >= 1).sum(), len(viewers)))
say("people_ge1_full_pct_of_active", pct((per_person["sum"] >= 1).sum(), len(act_main)))
Pm[["ma_hv", "video", "ngay_hoc", "n_open", "n_ended", "n_seek", "seek_skip_q",
    "watched_union", "watched_raw", "watched_real", "n_implausible_plays", "do_dai_giay", "cov_union", "cov_raw", "cov_real", "full"]].to_csv(OUT / "video_pairs.csv", index=False)

# =====================================================================
# 4. Chat: tin tự viết vs bấm nút; canh chừng
# =====================================================================
Cm = C[C.ma_hv.isin(act_main) & (C.thoi_diem_vn >= COMMON_START)].copy()
Cm["btn"] = Cm.cau_hoc_vien_viet.map(is_button)
REFUSE = re.compile(r"chỉ (trả lời|giải đáp)[^.\n]{0,40}phạm vi|nằm ngoài bài|ngoài bài (đang|học)|không trả lời được|không có căn cứ", re.I)
Cm["refuse"] = Cm.cau_ai_tra_loi.fillna("").str.contains(REFUSE)
say("chat_msgs_common", len(Cm))
say("chat_button_pct", pct(Cm.btn.sum(), len(Cm)))
users_any = set(Cm.ma_hv)
users_self = set(Cm[~Cm.btn].ma_hv)
users_reply = set(Cm[Cm.kieu == "reply"].ma_hv)
say("ai_users_incl_button_pct_active", pct(len(users_any), len(act_main)))
say("ai_users_selfwritten_pct_active", pct(len(users_self), len(act_main)))
say("ai_users_reply_classmate_pct_active", pct(len(users_reply), len(act_main)))
say("ai_users_count_incl_button", len(users_any))
say("ai_users_count_self", len(users_self))
say("guard_refusal_pct_selfwritten", pct(Cm[~Cm.btn].refuse.sum(), (~Cm.btn).sum()))
lat = Cm.do_tre_ms.dropna()
say("guard_latency_p50_s", round(lat.quantile(.5) / 1000, 2))
say("guard_latency_p90_s", round(lat.quantile(.9) / 1000, 2))
# canh chừng video: tỷ lệ cặp có tua vượt câu hỏi
say("guard_pairs_seek_skip_question_pct", pct((Pm.seek_skip_q > 0).sum(), len(Pm)))

# =====================================================================
# 5. N4 Sổ hiểu bài
# =====================================================================
NVm = NV[NV.ma_hv.isin(ids_main)]
NEm = NE[NE.ma_hv.isin(ids_main)]
nb_open = set(NVm[NVm.su_kien == "so_hieu_bai_opened"].ma_hv)
nb_write = set(NEm.ma_hv) | set(NVm[NVm.su_kien == "so_hieu_bai_reviewed"].ma_hv)
nb_rewrite = set(NEm[NEm.so_lan_nho_nhan_xet >= 2].ma_hv)
act_post = active_set(ids_main, LAUNCH_NOTEBOOK)
say("nb_open_users", len(nb_open))
say("nb_write_users", len(nb_write))
say("nb_rewrite_users", len(nb_rewrite))
say("active_since_launch", len(act_post))
for nm, num in [("open", nb_open), ("write", nb_write)]:
    say(f"N4_{nm}_over_all_accounts_pct", pct(len(num), len(ids_main)))
    say(f"N4_{nm}_over_active_common_pct", pct(len(num), len(act_main)))
    say(f"N4_{nm}_over_active_since_launch_pct", pct(len(num & act_post), len(act_post)))
say("nb_entries", len(NEm))
say("nb_entries_rewritten_pct", pct((NEm.so_lan_nho_nhan_xet >= 2).sum(), len(NEm)))

# =====================================================================
# 6. N5 quay lại + retention theo tuần
# =====================================================================
Tm = traces(act_main, COMMON_START)
LEARN = Tm[Tm.src.isin(["04", "05", "08"])]          # hành vi học, không chỉ đăng nhập
Tm["w"] = Tm.d.dt.to_period("W-SUN")
LEARN = LEARN.assign(w=LEARN.d.dt.to_period("W-SUN"))
first_w = LEARN.groupby("ma_hv").w.min()
last_w = pd.Timestamp("2026-11-30").to_period("W-SUN")
sess = S[S.ma_hv.isin(act_main) & (S.su_kien == "session_started") & (S.thoi_diem_vn >= COMMON_START)].copy()
sess["w"] = sess.thoi_diem_vn.dt.to_period("W-SUN")


def retention(k, source):
    elig = first_w[first_w + k <= last_w]
    if source == "days":
        back = LEARN.groupby("ma_hv").w.apply(set)
    else:
        back = sess.groupby("ma_hv").w.apply(set)
    got = sum(1 for h, w0 in elig.items() if (w0 + k) in back.get(h, set()))
    return got, len(elig)

for k in (1, 2, 3):
    a, b = retention(k, "days")
    say(f"ret_W{k}_learning_days", f"{a}/{b} = {pct(a, b)}%")
    a, b = retention(k, "sessions")
    say(f"ret_W{k}_session_started", f"{a}/{b} = {pct(a, b)}%")
# phiên dài bất thường: khoảng giữa 2 session_started của cùng người
ds = LEARN.groupby("ma_hv").d.nunique()
ss = sess.groupby("ma_hv").size().reindex(ds.index).fillna(0)
say("N5_median_active_learning_days", float(ds.median()))
say("N5_median_sessions", float(ss.median()))
say("N5_people_learning_days_gt_sessions_pct", pct((ds > ss).sum(), len(ds)))
say("N5_people_zero_session_but_learning", int((ss == 0).sum()))
# ví dụ "để tab": số ngày có dấu vết video giữa 2 session_started
# =====================================================================
# 7. Activation
# =====================================================================
first_trace = LEARN.groupby("ma_hv").thoi_diem_vn.min()
first_full = V.merge(Pm[Pm.full][["ma_hv", "video"]], on=["ma_hv", "video"])
first_full = first_full[first_full.su_kien == "video_segments_flushed"].groupby("ma_hv").thoi_diem_vn.max()
# mốc xem hết = lần flush cuối của video xem hết đầu tiên (xấp xỉ, lấy min theo video)
ff = (V[V.su_kien == "video_segments_flushed"].merge(Pm[Pm.full][["ma_hv", "video"]], on=["ma_hv", "video"])
      .groupby(["ma_hv", "video"]).thoi_diem_vn.max().groupby("ma_hv").min())
elig = first_trace[first_trace <= END - pd.Timedelta(days=7)]
act7 = [(h) for h, t0 in elig.items() if h in ff.index and ff[h] <= t0 + pd.Timedelta(days=7)]
say("activation_7d", f"{len(act7)}/{len(elig)} = {pct(len(act7), len(elig))}%")
act_ever = [h for h in first_trace.index if h in ff.index]
say("activation_ever", f"{len(act_ever)}/{len(first_trace)} = {pct(len(act_ever), len(first_trace))}%")
# phương án bỏ: mốc = ngày tạo tài khoản
created = L.set_index("ma_hv").ngay_tao_tai_khoan.map(pd.Timestamp)
elig2 = [h for h in first_trace.index if created[h] <= END - pd.Timedelta(days=7)]
act7b = [h for h in elig2 if h in ff.index and ff[h] <= created[h] + pd.Timedelta(days=8)]
say("activation_7d_from_account_creation", f"{len(act7b)}/{len(elig2)} = {pct(len(act7b), len(elig2))}%")

# =====================================================================
# 8. North Star: bài (ngày học) đã chuẩn bị trọn mỗi tuần
# =====================================================================
vids_per_day = VD.dropna(subset=["do_dai_giay"]).groupby("ngay_hoc").size()
lp = Pm.groupby(["ma_hv", "ngay_hoc"]).agg(full=("full", "sum"), first=("first_ts", "min")).reset_index()
lp["n_vid"] = lp.ngay_hoc.map(vids_per_day)
lp["prepared"] = lp.full >= np.ceil(lp.n_vid / 2)
lp["w"] = lp["first"].dt.to_period("W-SUN")
ns = lp[lp.prepared].groupby("w").size()
wa = LEARN.groupby("w").ma_hv.nunique()
nsdf = pd.DataFrame({"bai_chuan_bi_tron": ns, "nguoi_hoc_tuan": wa}).fillna(0).astype(int)
nsdf["bai_tron_moi_nguoi"] = (nsdf.bai_chuan_bi_tron / nsdf.nguoi_hoc_tuan).round(2)
nsdf.index = nsdf.index.astype(str)
print(nsdf)
nsdf.to_csv(OUT / "north_star_weekly.csv")
say("NS_total_prepared_lessons", int(lp.prepared.sum()))
say("NS_people_with_ge1_prepared", int(lp[lp.prepared].ma_hv.nunique()))
say("lesson_pairs_opened", len(lp))
say("lesson_pairs_prepared_pct", pct(lp.prepared.sum(), len(lp)))

# =====================================================================
# 9. Engagement + giả thuyết
# =====================================================================
per = pd.DataFrame(index=sorted(act_main))
per["days"] = LEARN.groupby("ma_hv").d.nunique()
per["weeks"] = LEARN.groupby("ma_hv").w.nunique()
per["full_videos"] = Pm[Pm.full].groupby("ma_hv").size()
per["opened_pairs"] = Pm.groupby("ma_hv").size()
per["self_msgs"] = Cm[~Cm.btn].groupby("ma_hv").size()
per["btn_msgs"] = Cm[Cm.btn].groupby("ma_hv").size()
per["replies"] = Cm[Cm.kieu == "reply"].groupby("ma_hv").size()
per["nb_entries"] = NEm.groupby("ma_hv").size()
per["nb_open"] = NVm[NVm.su_kien == "so_hieu_bai_opened"].groupby("ma_hv").size()
per = per.fillna(0)
per["features"] = (per.opened_pairs > 0).astype(int) + ((per.self_msgs + per.btn_msgs) > 0) + (per.nb_open > 0)
per["nhom_lop"] = L.set_index("ma_hv").nhom_lop.reindex(per.index)
per.to_csv(OUT / "per_learner.csv")
say("eng_median_days", float(per.days.median()))
say("eng_mean_days", round(per.days.mean(), 2))
say("eng_median_full_videos_viewers", float(per[per.opened_pairs > 0].full_videos.median()))
say("eng_breadth_dist", per.features.value_counts().sort_index().to_dict())

# H1: người tự viết >=1 tin cho AI có tỷ lệ xem hết cao hơn?
vv = per[per.opened_pairs > 0].copy()
vv["rate"] = vv.full_videos / vv.opened_pairs
h1 = vv.groupby(vv.self_msgs > 0).agg(n=("rate", "size"), full_rate_median=("rate", "median"),
                                      full_rate_mean=("rate", "mean"), weeks_median=("weeks", "median"))
print("H1\n", h1)
R["H1"] = h1.round(3).reset_index().to_dict("records")
# H1 kiểm chéo: so tỷ lệ xem hết tính trên CẶP, chỉ những video người đó đã mở trước khi nhắn tin? (đơn giản: giữ như trên)
# H2: người viết sổ (sau 17/11) quay lại nhiều tuần hơn người hoạt động sau 17/11 không viết
post = per.loc[sorted(act_post & act_main)]
post_w = LEARN[LEARN.d >= LAUNCH_NOTEBOOK].groupby("ma_hv").d.nunique().reindex(post.index).fillna(0)
h2 = pd.DataFrame({"days_post": post_w, "writer": post.index.isin(list(nb_write))}).groupby("writer").days_post.agg(["size", "median", "mean"])
print("H2\n", h2)
R["H2"] = h2.round(2).reset_index().to_dict("records")

# =====================================================================
# 10. Phần B: biểu đồ
# =====================================================================
# Video drop-off: với mỗi mốc x% độ dài, số cặp có đoạn đã phát phủ mốc đó
grid = np.arange(0, 101, 2)
segs = P[P.ma_hv.isin(act_main)][["segs_real", "do_dai_giay"]]
cover = np.zeros(len(grid))
for s, dur in segs.itertuples(index=False):
    for i, x in enumerate(grid):
        pos = min(x / 100 * dur, dur - 0.5)
        if any(a <= pos < b + 0.5 for a, b in s):
            cover[i] += 1
pd.DataFrame({"pct_video": grid, "so_cap_dang_xem": cover.astype(int), "tren_tong_cap": len(segs)}).to_csv(OUT / "video_dropoff.csv", index=False)
say("dropoff_at_0", int(cover[0])); say("dropoff_at_10", int(cover[5])); say("dropoff_at_50", int(cover[25])); say("dropoff_at_98", int(cover[-2]))
# drop-off chỉ trong các cặp đã phát > 0 giây
# chat theo vị trí
cpos = Cm[Cm.vi_tri_trong_video_giay.notna()][["ngay_hoc", "vi_tri_trong_video_giay", "btn"]]
cpos.to_csv(OUT / "chat_positions.csv", index=False)
chat_day = Cm.groupby(["ngay_hoc", "btn"]).size().unstack(fill_value=0)
chat_day.columns = ["tu_viet" if not c else "bam_nut" for c in chat_day.columns]
chat_day.to_csv(OUT / "chat_by_day.csv")
hour_self = Cm[~Cm.btn].thoi_diem_vn.dt.hour.value_counts().sort_index()
say("chat_selfwritten_first_120s_pct", pct((Cm[~Cm.btn].vi_tri_trong_video_giay < 120).sum(), Cm[~Cm.btn].vi_tri_trong_video_giay.notna().sum()))
# Sổ hiểu bài theo ngày
nvd = NVm.assign(d=NVm.thoi_diem_vn.dt.date)
nbd = pd.DataFrame({
    "nguoi_mo_so": nvd[nvd.su_kien == "so_hieu_bai_opened"].groupby("d").ma_hv.nunique(),
    "nguoi_duoc_nhan_xet": nvd[nvd.su_kien == "so_hieu_bai_reviewed"].groupby("d").ma_hv.nunique(),
    "nguoi_nho_nhan_xet_lan2+": nvd[(nvd.su_kien == "so_hieu_bai_reviewed") & (nvd.lan_nho_nhan_xet >= 2)].groupby("d").ma_hv.nunique(),
}).fillna(0).astype(int)
nbd.to_csv(OUT / "notebook_daily.csv")
print(nbd)
# phễu sổ
say("nb_funnel", {"active_since_launch": len(act_post), "mo_so": len(nb_open & act_post),
                  "viet_duoc_nhan_xet": len(nb_write & act_post), "viet_lai_sau_nhan_xet": len(nb_rewrite & act_post)})
nb_events = NVm.su_kien.value_counts().to_dict(); say("nb_event_counts", nb_events)

# =====================================================================
# 11. Nhịp: quan sát
# =====================================================================
o = V[(V.su_kien == "video_opened") & V.ma_hv.isin(act_main)]
lag = o.groupby("ngay_hoc").thoi_diem_vn.agg(["min", "median", "max", "count"])
lag.to_csv(OUT / "content_day_timing.csv")
dd = LEARN.drop_duplicates(["ma_hv", "d"])
say("weekday_learning_person_days", dd.d.dt.day_name().value_counts().to_dict())
say("hour_video_events", V[V.ma_hv.isin(act_main)].thoi_diem_vn.dt.hour.value_counts().sort_index().to_dict())
daily = LEARN.groupby("d").ma_hv.nunique()
daily.index = daily.index.astype(str)
daily.to_csv(OUT / "daily_learners.csv")
# số ngày có hoạt động trong một tuần (người học tuần >=1)
pw = LEARN.groupby(["ma_hv", "w"]).d.nunique()
say("days_per_active_week_dist", pw.value_counts().sort_index().to_dict())
say("days_per_active_week_median", float(pw.median()))
# Theo nhóm lớp (đợt học)
say("active_by_group", per.nhom_lop.value_counts().to_dict())

json.dump(R, open(OUT / "metrics.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
