"""Dựng work/dashboard/dashboard.png (A tổng quan, B theo tính năng, C phân nhóm) + bảng tổng hợp .xlsx.
Chỉ dùng bảng đã tổng hợp trong work/analysis/out (không có chữ người học)."""
import json
import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from common import *

plt.rcParams.update({"font.family": "Segoe UI", "font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": "#b5b4ae", "axes.labelcolor": "#52514e",
                     "xtick.color": "#52514e", "ytick.color": "#52514e", "axes.titleweight": "bold",
                     "axes.titlesize": 11, "axes.titlelocation": "left"})
S1, S2, S3, S4 = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"
INK, INK2, SURF = "#0b0b0b", "#52514e", "#fcfcfb"
R = json.load(open(OUT / "metrics.json", encoding="utf-8"))
DASH = ROOT / "work" / "dashboard"

fig = plt.figure(figsize=(18, 22), facecolor=SURF)
gs = fig.add_gridspec(5, 6, height_ratios=[0.08, 0.95, 1.5, 1.5, 1.55], hspace=0.72, wspace=0.22,
                      left=0.04, right=0.98, top=0.965, bottom=0.055)
fig.suptitle("Preclass · Dashboard đo việc 'hiểu bài trước buổi lớp'   (data 07/10–30/11/2026, đã lọc dev, labcoach-k3, nhóm (không ghi))",
             fontsize=15, fontweight="bold", x=0.04, ha="left", color=INK)

# ---------------- A. KPI cards ----------------
ax = fig.add_subplot(gs[0, :]); ax.axis("off")
ax.text(0, 0.2, "A. Tổng quan (6 thẻ) — người hoạt động = có ≥1 dấu vết ở 02/04/05/06/08 trong 07/10–30/11; 588 / 2.036 tài khoản người học",
        fontsize=12.5, fontweight="bold", color=INK2)
ns = pd.read_csv(OUT / "north_star_weekly.csv", index_col=0)
seg = pd.read_csv(OUT / "segments_table.csv", index_col=0)
cards = [
    ("NORTH STAR · outcome (proxy)", " → ".join(f"{v:.2f}".replace(".", ",") for v in ns.bai_tron_moi_nguoi.iloc[5:8]),
     "Bài học chuẩn bị trọn / người học trong tuần\n(tuần 9–15/11 → 16–22/11 → 23–29/11)",
     "Bài trọn = ngày học có ≥ ½ số video xem hết (≥90% phát thật).\nMẫu số: người có hành vi học trong tuần (393 / 198 / 240)."),
    ("ACTIVATION 7 NGÀY · outcome", "27,3%",
     "144 / 527 người xem hết ≥1 video\ntrong 7 ngày từ lần học đầu tiên",
     "Mốc bắt đầu = dấu vết học đầu tiên, KHÔNG phải ngày tạo TK\n(tính từ ngày tạo TK chỉ ra 14,2%). Mẫu số: người có đủ 7 ngày."),
    ("RETENTION TUẦN 2 · outcome", "32,4%",
     "170 / 524 quay lại học ở tuần thứ 2\nsau tuần học đầu tiên (W1 39,1% · W3 17,6%)",
     "Quay lại = có xem video / nhắn AI / dùng sổ trong tuần đó.\nĐếm theo số phiên (session_started) chỉ ra 18,7%."),
    ("XEM HẾT VIDEO · output→outcome", "40,2%",
     "1.982 / 4.930 cặp người × video đã mở\ncó ≥90% độ dài được phát thật",
     "Hợp đoạn (không tính trùng), bỏ lượt phát nhanh hơn 2× đồng hồ.\n40% cặp mở ra nhưng không phát giây nào."),
    ("DÙNG TRỢ GIẢNG AI · output", "29,8%",
     "175 / 588 người hoạt động có ≥1 tin TỰ VIẾT\n(tính cả tin bấm nút: 34,9%)",
     "Trong mẫu 300 tin: chỉ 15,7% là hỏi sâu / nêu ý riêng;\n33,3% là bấm nút hoặc chép câu gợi ý slide."),
    ("CANH CHỪNG · guardrail", "8,7%",
     "tin tự viết bị Snoop từ chối 'ngoài bài'\n(p90 độ trễ trả lời 4,7 giây)",
     "Mẫu số: 1.109 tin tự viết (07/10–30/11). Đọc tay thấy có\ntừ chối nhầm & trả lời phán quiz thay vì trả lời câu hỏi."),
]
for i, (k, big, l1, l2) in enumerate(cards):
    a = fig.add_subplot(gs[1, i]); a.axis("off")
    a.add_patch(plt.Rectangle((0, 0), 1, 1, transform=a.transAxes, facecolor="white", edgecolor="#dddcd6", lw=1.2))
    a.text(0.05, 0.9, k, fontsize=9, color=INK2, fontweight="bold", transform=a.transAxes)
    a.text(0.05, 0.62, big, fontsize=22 if len(big) < 8 else 16, color=INK, fontweight="bold", transform=a.transAxes)
    a.text(0.05, 0.42, l1, fontsize=9, color=INK, transform=a.transAxes, va="top")
    a.text(0.05, 0.2, textwrap.fill(l2.replace(chr(10), " "), 52), fontsize=7.6, color=INK2, transform=a.transAxes, va="top", wrap=True)

# ---------------- B. Feature charts ----------------
d = pd.read_csv(OUT / "video_dropoff.csv")
a = fig.add_subplot(gs[2, 0:2])
a.plot(d.pct_video, d.so_cap_dang_xem, color=S1, lw=2)
a.set_ylim(0, d.so_cap_dang_xem.max() * 1.1)
a.set_title("B1. Video: người học bỏ dở ở đâu?")
a.set_xlabel("% độ dài video"); a.set_ylabel("số cặp người×video còn đang được phát")
a.annotate(f"đầu video: {d.so_cap_dang_xem.iloc[0]:,}", (0, d.so_cap_dang_xem.iloc[0]), xytext=(8, 8), textcoords="offset points", color=INK2, fontsize=8.5)
a.annotate(f"98%: {d.so_cap_dang_xem.iloc[-2]:,}", (98, d.so_cap_dang_xem.iloc[-2]), xytext=(-60, -18), textcoords="offset points", color=INK2, fontsize=8.5)
a.text(0, -0.28, f"Mẫu: {int(d.tren_tong_cap.iloc[0]):,} cặp đã mở (gồm {R['N3_pairs_opened_zero_played']:,} cặp mở mà không phát giây nào → không có trên đường).\n"
       "Rơi mạnh nhất ở 10% đầu; sau đó đường gần phẳng: ai đã xem qua đoạn đầu thường xem tới cuối.", transform=a.transAxes, fontsize=8, color=INK2, va="top")

cp = pd.read_csv(OUT / "chat_positions.csv")
a = fig.add_subplot(gs[2, 2:4])
for btn, col, lab in [(False, S2, "tin tự viết"), (True, S1, "tin bấm nút")]:
    x = cp[cp.btn == btn]
    a.scatter(x.vi_tri_trong_video_giay, x.ngay_hoc + (0.18 if btn else -0.18), s=10, alpha=0.45, color=col, label=lab, edgecolors="none")
a.set_title("B2. Trợ giảng AI: được hỏi ở đoạn nào của bài?")
a.set_xlabel("vị trí trong video khi gửi tin (giây)"); a.set_ylabel("ngày học"); a.set_xlim(-10, 420)
a.legend(loc="upper center", frameon=False, fontsize=8.5, ncol=2)
a.text(0, -0.28, f"Mỗi chấm = 1 tin (07/10–30/11, có vị trí). {R['chat_selfwritten_first_120s_pct']}% tin tự viết gửi ở 2 phút đầu video\n"
       "(nhiều tin ở giây 0 là chào hỏi/hỏi 'hôm nay học gì'). Tin dồn nhiều ở ngày 1–5.", transform=a.transAxes, fontsize=8, color=INK2, va="top")

lab = pd.read_csv(OUT / "labelA_dist_300.csv", index_col=0)
a = fig.add_subplot(gs[2, 4:6])
order = ["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng"]
cols = ["#b5b4ae", "#b5b4ae", S1, S1, S4, S3, S3]
vals = lab.loc[order, "v2"] / 3
a.barh(range(7), vals, color=cols, height=0.62)
for i, v in enumerate(vals):
    a.text(v + 0.5, i, f"{v:.1f}%", va="center", fontsize=8.5, color=INK)
a.set_yticks(range(7)); a.set_yticklabels(["0 cộc lốc", "0 ngoài bài", "1 bấm nút", "1 đáp ngắn", "2 tự hỏi", "3 hỏi sâu", "4 nêu ý riêng"])
a.invert_yaxis(); a.set_xlabel("% tin trong mẫu 300 (nhãn A, prompt v2)")
a.set_title("B3. Trợ giảng AI: tin nhắn chủ động tới đâu?")
a.text(0, -0.28, "Mẫu ngẫu nhiên 300 tin (seed 20) sau lọc N1; model gắn = Claude Opus 5.5.\nTin trả lời bạn học AI: 37,5% nêu ý riêng; tin tự hỏi: 1,2%.", transform=a.transAxes, fontsize=8, color=INK2, va="top")

nb = pd.read_csv(OUT / "notebook_daily.csv")
a = fig.add_subplot(gs[3, 0:3])
x = range(len(nb)); w = 0.27
for j, (c, col, nm) in enumerate([("nguoi_mo_so", S1, "mở sổ"), ("nguoi_duoc_nhan_xet", S2, "viết & được Snoop nhận xét"),
                                   ("nguoi_nho_nhan_xet_lan2+", S3, "viết lại, nhờ nhận xét lần ≥2")]):
    a.bar([i + (j - 1) * w for i in x], nb[c], width=w - 0.03, color=col, label=nm)
a.set_xticks(list(x)); a.set_xticklabels([s[5:] for s in nb.d], fontsize=8)
a.set_ylabel("số người trong ngày"); a.legend(frameon=False, fontsize=8.5)
a.set_title("B4. Sổ hiểu bài từ ngày ra mắt 17/11: ai dùng, dùng tới đâu?")
f = R["nb_funnel"]
a.text(0, -0.2, f"Phễu 17–30/11: {f['active_since_launch']} người hoạt động → {f['mo_so']} mở sổ (36,0%) → {f['viet_duoc_nhan_xet']} viết & được nhận xét (8,0%) → {f['viet_lai_sau_nhan_xet']} viết lại sau nhận xét (5,1%).\n"
       "Đỉnh 27/11 (45 người mở) trùng ngày cả lớp học ngày 14–15. Snoop chỉ ra chỗ hiểu sai ở 13% bản viết.", transform=a.transAxes, fontsize=8, color=INK2, va="top")

a = fig.add_subplot(gs[3, 3:6])
a.plot(range(len(ns)), ns.bai_tron_moi_nguoi, color=S3, lw=2, marker="o", ms=6)
for i, (v, n) in enumerate(zip(ns.bai_tron_moi_nguoi, ns.nguoi_hoc_tuan)):
    a.annotate(f"{v:.2f}\n(n={n})", (i, v), xytext=(0, 8), textcoords="offset points", ha="center", fontsize=7.5, color=INK2)
a.set_xticks(range(len(ns))); a.set_xticklabels([s[5:10] for s in ns.index], fontsize=8)
a.set_ylim(0, 0.62); a.set_ylabel("bài chuẩn bị trọn / người học")
a.set_title("B5. North Star theo tuần (tuần bắt đầu thứ Hai)")
a.text(0, -0.2, "Tuần 30/11 chỉ có 1 ngày data. Tháng 10 gần 0: đợt K4 (3A/3B) học trước khi file 04 bắt đầu ghi (06/10).",
       transform=a.transAxes, fontsize=8, color=INK2, va="top")

# ---------------- C. Segments ----------------
a = fig.add_subplot(gs[4, 0:3])
groups = ["1 Ghé qua", "2 Học đều", "3 Học chủ động (pro)"]
mets = [("ty_le_xem_het_cap", "% cặp video xem hết"), ("pct_tin_bi_dong", "% tin bấm nút/chép"),
        ("pct_hoi_sau_neu_y", "% tin hỏi sâu/nêu ý (mẫu)"), ("pct_mo_so", "% mở Sổ hiểu bài")]
w = 0.26
for j, (g, col) in enumerate(zip(groups, ["#b5b4ae", S1, S2])):
    v = [seg.loc[g, m] for m, _ in mets]
    a.bar([i + (j - 1) * w for i in range(len(mets))], v, width=w - 0.03, color=col,
          label=f"{g[2:]} (n={seg.loc[g, 'so_nguoi']}, {seg.loc[g, 'pct_nguoi_hd']}%)")
    for i, vv in enumerate(v):
        a.text(i + (j - 1) * w, vv + 1, f"{vv:.0f}", ha="center", fontsize=7.5, color=INK2)
a.set_xticks(range(len(mets))); a.set_xticklabels([n for _, n in mets], fontsize=9)
a.set_ylabel("%"); a.legend(frameon=False, fontsize=8.5, loc="upper left")
a.set_title("C1. Phân nhóm người hoạt động (588): ba nhóm khác nhau thế nào?")
a.text(0, -0.17, "Chia nhóm bằng: số ngày học, số tuần, số tin tự viết, số lần trả lời bạn học AI, số ý viết sổ. Các cột trên là chỉ số KHÔNG dùng để chia nhóm\n"
       "(trừ % mở sổ: gần với trục sổ, chỉ để tham khảo).", transform=a.transAxes, fontsize=8, color=INK2, va="top")

a = fig.add_subplot(gs[4, 3:6]); a.axis("off")
a.set_title("C2. Bảng so ba tính năng giữa các nhóm")
rows = [["", "Ghé qua", "Học đều", "Pro"],
        ["Định nghĩa", "≤2 ngày học", "≥3 ngày, chưa đạt pro", "≥3 ngày, ≥2 tuần, và (≥5 tin tự viết\nhoặc ≥2 lần trả lời AI hoặc ≥1 ý sổ)"]]
keys = [("so_nguoi", "Số người"), ("ngay_hoc_tv", "Ngày học (trung vị)"), ("video_xem_het_tv", "Video xem hết (tv)"),
        ("ty_le_xem_het_cap", "% cặp video xem hết"), ("pct_dung_AI", "% có nhắn AI"), ("tin_tu_viet_tv", "Tin tự viết (tv)"),
        ("pct_tin_bi_dong", "% tin bấm nút/chép"), ("pct_tra_loi_ban_hoc_AI", "% trả lời bạn học AI"),
        ("pct_viet_so", "% viết Sổ hiểu bài"), ("ret_w2", "Retention tuần 2")]
for k, n in keys:
    rows.append([n] + [str(seg.loc[g, k]).replace(".0", "") if k != "ret_w2" else str(seg.loc[g, k]).split("= ")[-1] for g in groups])
t = a.table(cellText=rows, loc="center", cellLoc="center", colWidths=[0.24, 0.17, 0.22, 0.37])
t.auto_set_font_size(False); t.set_fontsize(8.6); t.scale(1, 1.55)
for (r, c), cell in t.get_celld().items():
    cell.set_edgecolor("#dddcd6")
    if r == 0 or c == 0:
        cell.set_text_props(fontweight="bold", color=INK)
    if r == 1:
        cell.set_height(cell.get_height() * 1.7); cell.set_fontsize(7.4)

DASH.mkdir(exist_ok=True)
fig.savefig(DASH / "dashboard.png", dpi=110, facecolor=SURF)
with pd.ExcelWriter(DASH / "dashboard-source.xlsx") as xw:
    pd.DataFrame([(c[0], c[1], c[2].replace("\n", " "), c[3].replace("\n", " ")) for c in cards],
                 columns=["the", "so", "dinh_nghia", "mau_so_ghi_chu"]).to_excel(xw, sheet_name="A_KPI", index=False)
    d.to_excel(xw, sheet_name="B1_video_dropoff", index=False)
    cp.groupby(["ngay_hoc", "btn"]).vi_tri_trong_video_giay.describe().to_excel(xw, sheet_name="B2_chat_vi_tri")
    lab.to_excel(xw, sheet_name="B3_nhanA_mau300")
    nb.to_excel(xw, sheet_name="B4_so_hieu_bai", index=False)
    ns.to_excel(xw, sheet_name="B5_north_star")
    seg.to_excel(xw, sheet_name="C_phan_nhom")
print("saved")
