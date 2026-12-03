"""Hàm dùng chung cho toàn bộ phân tích lab ngày 20 (Preclass).

Chạy từ thư mục gốc repo:  python work/analysis/<script>.py
Mọi script chỉ ĐỌC data/ và ghi bảng tổng hợp vào work/ (không chép chữ người học).
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
OUT = ROOT / "work" / "analysis" / "out"
OUT.mkdir(parents=True, exist_ok=True)

# ---- Luật lọc tài khoản (ngã rẽ N1) -------------------------------------
NON_LEARNER_GROUPS = {"dev", "labcoach-k3"}          # nội bộ / người hỗ trợ: luôn bỏ
UNLABELED = "(không ghi)"                             # không có nhóm lớp: bỏ ở phương án chính
LAUNCH_NOTEBOOK = pd.Timestamp("2026-11-17")
# Khoảng mọi file chính (02 phiên, 04 video, 05 chat, 06 bạn học AI) đều có ghi
COMMON_START = pd.Timestamp("2026-10-07")
END = pd.Timestamp("2026-11-30 23:59:59")


def read(name):
    df = pd.read_csv(DATA / name, encoding="utf-8-sig")
    if "thoi_diem_vn" in df.columns:
        df["thoi_diem_vn"] = pd.to_datetime(df["thoi_diem_vn"])
    return df


def load_all():
    L = read("01_learners.csv")
    L["nhom_lop"] = L["nhom_lop"].fillna(UNLABELED)
    return dict(
        L=L,
        S=read("02_app_sessions.csv"),
        VD=read("03_videos.csv"),
        V=read("04_video_events.csv"),
        C=read("05_tutor_chat.csv"),
        A=read("06_ai_classmate_messages.csv"),
        NE=read("07_notebook_entries.csv"),
        NV=read("08_notebook_events.csv"),
    )


def learner_ids(L, keep_unlabeled=False):
    """Phương án chính: bỏ dev, labcoach-k3 và nhóm (không ghi)."""
    drop = set(NON_LEARNER_GROUPS)
    if not keep_unlabeled:
        drop.add(UNLABELED)
    return set(L.loc[~L.nhom_lop.isin(drop), "ma_hv"])


# ---- Chat: tách tin do bấm nút ------------------------------------------
BUTTON_PREFIXES = ("giải thích giúp mình đoạn này trong bài giảng", "vì sao mình chọn sai câu này")


def is_button(text):
    t = str(text).strip().lower()
    return t.startswith(BUTTON_PREFIXES)


def _norm(s):
    import re
    return re.sub(r"[^\w ]", "", re.sub(r"\s+", " ", str(s).lower())).strip()


def slide_suggestions(C):
    """Tập câu gợi ý trên slide = phần trong ngoặc kép của các tin bấm nút 'giải thích giúp mình đoạn này…'."""
    import re
    out = set()
    for t in C.loc[C.cau_hoc_vien_viet.map(is_button), "cau_hoc_vien_viet"]:
        m = re.search(r'["“](.+)["”]', str(t), re.S)
        if m and len(_norm(m.group(1))) > 12:
            out.add(_norm(m.group(1)))
    return out


def is_copied(text, sugg):
    """Tin gõ/dán lại NGUYÊN câu gợi ý trên slide (một hoặc nhiều câu nối nhau), không thêm gì (luật 10 bộ nhãn A)."""
    n = _norm(text)
    if n in sugg:
        return True
    rest, hit = n, 0
    for s in sorted(sugg, key=len, reverse=True):
        if s in rest:
            rest, hit = rest.replace(s, " "), hit + 1
    return hit > 0 and len(rest.strip()) <= 10


# ---- Video: hợp các đoạn đã xem (đoạn trùng chỉ tính 1 lần) ---------------
def parse_segments(s):
    out = []
    if not isinstance(s, str) or not s.strip():
        return out
    for part in s.split(";"):
        part = part.strip()
        if "-" not in part:
            continue
        a, b = part.split("-", 1)
        try:
            a, b = float(a), float(b)
        except ValueError:
            continue
        if b > a:
            out.append((a, b))
    return out


def union_length(segs):
    if not segs:
        return 0.0
    segs = sorted(segs)
    total, (cs, ce) = 0.0, segs[0]
    for s, e in segs[1:]:
        if s <= ce:
            ce = max(ce, e)
        else:
            total += ce - cs
            cs, ce = s, e
    return total + (ce - cs)


def raw_length(segs):
    return sum(e - s for s, e in segs)


def video_pairs(V, VD):
    """Một dòng = một cặp người × video, kèm các cờ dùng cho luật 'xem hết'."""
    dur = VD.set_index("video")["do_dai_giay"]
    fl = V[V.su_kien == "video_segments_flushed"].copy()
    fl["segs"] = fl["cac_doan_da_xem"].map(parse_segments)
    seg = fl.groupby(["ma_hv", "video"])["segs"].sum()
    g = V.groupby(["ma_hv", "video"])
    pairs = pd.DataFrame({
        "n_open": g.apply(lambda x: (x.su_kien == "video_opened").sum()),
        "n_ended": g.apply(lambda x: (x.su_kien == "video_ended").sum()),
        "n_seek": g.apply(lambda x: (x.su_kien == "video_seeked").sum()),
        "seek_skip_q": g["tua_qua_cau_hoi"].sum(),
        "first_ts": g["thoi_diem_vn"].min(),
        "ngay_hoc": g["ngay_hoc"].first(),
    })
    # --- kiểm thời gian đồng hồ: một "lượt phát" = từ 1 video_opened tới trước video_opened kế tiếp.
    # Nếu tổng giây video ghi là đã phát > 2 x thời gian đồng hồ của lượt đó + 10s => đoạn bị ghi do tua lướt,
    # không phải xem thật -> bỏ các đoạn của lượt đó khỏi phép hợp "real".
    Vs = V.sort_values(["ma_hv", "video", "thoi_diem_vn"]).copy()
    Vs["sess"] = (Vs.su_kien == "video_opened").groupby([Vs.ma_hv, Vs.video]).cumsum()
    Vs["segs"] = Vs["cac_doan_da_xem"].map(parse_segments)
    Vs["len"] = Vs["segs"].map(raw_length)
    gs = Vs.groupby(["ma_hv", "video", "sess"])
    ps = pd.DataFrame({"played": gs["len"].sum(),
                       "wall": (gs.thoi_diem_vn.max() - gs.thoi_diem_vn.min()).dt.total_seconds(),
                       "sp": gs.toc_do_phat.max().fillna(1.0),
                       "segs": gs["segs"].sum()})
    ps["plausible"] = ps.played <= ps.wall * ps.sp * 2 + 10
    real = ps[ps.plausible].groupby(level=[0, 1])["segs"].sum()
    n_bad = ps[~ps.plausible & (ps.played > 0)].groupby(level=[0, 1]).size()
    pairs["segs"] = seg.reindex(pairs.index)
    pairs["segs_real"] = real.reindex(pairs.index)
    pairs["n_implausible_plays"] = n_bad.reindex(pairs.index).fillna(0).astype(int)
    pairs["segs_real"] = pairs["segs_real"].apply(lambda x: x if isinstance(x, list) else [])
    pairs["segs"] = pairs["segs"].apply(lambda x: x if isinstance(x, list) else [])
    pairs["watched_union"] = pairs["segs"].map(union_length)
    pairs["watched_raw"] = pairs["segs"].map(raw_length)
    pairs["watched_real"] = pairs["segs_real"].map(union_length)
    pairs = pairs.reset_index()
    pairs["do_dai_giay"] = pairs["video"].map(dur)
    pairs["cov_union"] = pairs.watched_union / pairs.do_dai_giay
    pairs["cov_real"] = pairs.watched_real / pairs.do_dai_giay
    pairs["cov_raw"] = pairs.watched_raw / pairs.do_dai_giay
    return pairs


def watched_full(pairs, thr=0.9):
    """Luật chính (v2, sau kiểm tay): hợp các đoạn đã phát (đoạn trùng tính 1 lần), CHỈ lấy các lượt phát
    hợp lý theo thời gian đồng hồ, >= 90% độ dài video."""
    return pairs["cov_real"] >= thr
