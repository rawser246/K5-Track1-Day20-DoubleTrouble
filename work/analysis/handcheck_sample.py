"""In toàn bộ dấu vết của 10 cặp người × video chọn ngẫu nhiên (seed=20) để kiểm tay luật 'xem hết'."""
import pandas as pd
from common import *
D = load_all()
P = pd.read_csv(OUT / "video_pairs.csv")
s = P.sample(10, random_state=20)
V = D["V"]
cols = ["thoi_diem_vn", "su_kien", "mo_tu_giay", "cac_doan_da_xem", "ly_do_ghi", "tua_tu_giay", "tua_den_giay"]
for i, r in enumerate(s.itertuples(), 1):
    print(f"\n#{i} {r.ma_hv} {r.video} dur={r.do_dai_giay} | rule: union={r.cov_union:.2f} real={r.cov_real:.2f} full={r.full} ended={r.n_ended}")
    x = V[(V.ma_hv == r.ma_hv) & (V.video == r.video)][cols]
    print(x.to_string(index=False, max_colwidth=90))
s[["ma_hv", "video", "do_dai_giay", "cov_union", "cov_raw", "cov_real", "n_implausible_plays", "n_ended", "full"]].to_csv(OUT / "handcheck_sample.csv", index=False)
