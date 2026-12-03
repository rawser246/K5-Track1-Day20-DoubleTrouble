# Lab ngày 20 · Đo một sản phẩm AI thật: Preclass

**AI Thực Chiến · Track 1 · Ngày 20 · Product Metrics cho sản phẩm AI**

> Bạn vừa nhận làm PM cho **Preclass**, app học trước buổi lớp có trợ giảng AI. Đội sản phẩm đưa bạn log hành vi của khoảng 2.100 tài khoản. Sếp hỏi:
>
> **"Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?"**
>
> Bạn có tài khoản để dùng thử app ([preclass-online.com](https://preclass-online.com/)), có data, có bảng mô tả data. Việc của bạn là trả lời câu hỏi đó bằng số liệu bạn tự tính và tự bảo vệ được.

## Tóm tắt nhanh

| | |
|---|---|
| **Làm** | Theo cặp 2 người, trên lớp, khoảng 3 giờ, 4 chặng |
| **Nộp** | Link repo `K5-Track1-Day20-TênNhóm` của cặp, ở bài **"Lab Submission: Nộp link repo GitHub"** cuối ngày 20 trên LMS. Mỗi người nộp cùng một link |
| **Hạn** | **23:59 thứ Sáu, 4/12/2026** |
| **App** | [preclass-online.com](https://preclass-online.com/), đăng nhập bằng tài khoản Preclass của bạn |
| **Chấm** | Lựa chọn ở các ngã rẽ, kiểm chứng, và phần bảo vệ 5 phút. Không chấm việc ra số nhanh |

## Bắt đầu

1. Repo lớp: **[vinuni-ai20k/K5-Track1-Day20-Product-Metrics-Lab](https://github.com/vinuni-ai20k/K5-Track1-Day20-Product-Metrics-Lab)**. Repo có đủ: đề (file này), hướng dẫn từng chặng (`docs/`), data (`data/`) và khung bài nộp (`work/`).
2. **Một** bạn trong cặp bấm **Use this template → Create a new repository**:
   - Owner: tài khoản GitHub của bạn;
   - Tên: `K5-Track1-Day20-TênNhóm` (không dấu, không cách, ví dụ `K5-Track1-Day20-NhomAnBinh`);
   - Để **Public**.
3. Trong repo vừa tạo, vào **Settings → Collaborators**, mời bạn còn lại.
4. Hai bạn clone repo của cặp về máy, điền `work/TEAM.md`, rồi làm [Chặng 1](docs/1-understand-product.md).

Chưa quen GitHub? Bấm **Code → Download ZIP** ở repo lớp để làm trước trên máy. Cuối cùng vẫn phải đưa bài lên repo của cặp để nộp link.

## Sản phẩm có ba tính năng

| Tính năng | Người học làm gì |
|---|---|
| **Xem video bài giảng** | Mở video, xem, dừng, tua, có câu hỏi bật lên giữa video |
| **Trợ giảng AI** | Hỏi trợ giảng Snoop. Bốn bạn học AI (Ducky, Naveen, Cụt, Dino) tự lên tiếng theo mốc video, có khi hỏi ngược người học. Người học trả lời họ hoặc gọi `@tên` |
| **Sổ hiểu bài** (ra mắt 17/11/2026) | Viết lại ý chính của bài bằng lời mình, nhờ Snoop nhận xét, nghe lại đoạn giảng, ôn |

## Làm theo cặp, bốn chặng

**Cả bài làm theo cặp 2 người**, gồm phần cơ bản (Chặng 1–2) lẫn nâng cao (Chặng 3–4). Hai người đều phải hiểu và bảo vệ được **mọi phần**, không chỉ phần mình gõ.

| Chặng | Làm gì | Thời gian |
|---|---|---:|
| [**1 · Hiểu sản phẩm**](docs/1-understand-product.md) | Dùng thử app, đọc dấu vết; core action; nhịp tự nhiên | khoảng 30' |
| [**2 · Đo và dựng dashboard**](docs/2-measure-and-dashboard.md) | Bộ metric; làm sạch data, lọc tài khoản test và UAT; 5 ngã rẽ; kiểm tay và kiểm AI; dashboard và 3 insight | khoảng 75' |
| [**3 · Gắn nhãn log chat**](docs/3-chat-labeling.md) | Bộ nhãn có sẵn; **gắn tay 30 tin, không dùng AI**; tự dựng bộ nhãn thứ hai; chạy model trên 300 tin; đo độ khớp | khoảng 45' |
| [**4 · Phân nhóm, pro user, trả lời sếp**](docs/4-segments-and-pro-users.md) | Chia nhóm theo mức chủ động (số đếm hành vi); đọc kỹ 4 pro user để xem có sâu không; trả lời câu hỏi của sếp | khoảng 30' |

**Cả bài làm trên lớp,** tổng khoảng 3 giờ. Hai người trong cặp chia việc để chạy song song. Chưa xong trong giờ thì cặp tự sắp xếp làm tiếp, miễn nộp đúng hạn: **23:59 thứ Sáu, 4/12/2026**.

Mỗi chặng kết thúc bằng một **gate**: một ô tự kiểm. Qua gate thì đi tiếp; chưa qua thì quay lại hoặc hỏi coach.

## Data

- Data nằm sẵn trong thư mục [`data/`](data/): 8 file CSV và phiếu 30 tin để gắn tay ở Chặng 3. Đọc [mô tả data](docs/data-dictionary.md) trước khi làm Chặng 2.
- Đây là **log thật** của người học Preclass, có thể có cả bạn và bạn cùng lớp. Mã người học đã đổi; data không có tên, email, số điện thoại. **Không tìm cách đoán ai là ai**, và chỉ dùng data cho bài lab này.
- **Không sửa file gốc** trong `data/`. Bảng đã làm sạch, đã gắn nhãn thì lưu trong `work/`. Ngoại lệ duy nhất: điền nhãn vào phiếu `data/hand_label_sheet.csv` ở Chặng 3.
- Bản xuất ngày 30/11/2026, cũ hơn app bạn đang dùng. Thấy tính năng trên app mà data không có là chuyện bình thường. Ghi lại: đó là một phát hiện.

## Dùng AI thế nào

**Bạn được dùng AI**: để đọc data, viết công thức, viết code, vẽ biểu đồ. Chặng 3 **bắt buộc dùng** AI để gắn nhãn.

Bài này **không chấm việc bạn có ra số hay không**: AI ra số rất nhanh. Bài chấm ba thứ:
1. **Lựa chọn của bạn ở các ngã rẽ:** chỗ có nhiều cách tính, bạn chọn cách nào, bỏ cách nào, số đổi ra sao, vì sao.
2. **Chỗ bạn bắt được AI sai, hoặc data làm bạn hiểu sai,** kèm bằng chứng.
3. **Phần bạn bảo vệ được:** coach chỉ vào một con số bất kỳ và hỏi "tính từ đâu, bằng luật nào, sao không tính cách khác".

Đây cũng là bài học của ngày 20: đếm số file nộp là **output**; hiểu và bảo vệ được quyết định của mình mới là **outcome**.

## Bài nộp

Repo **`K5-Track1-Day20-TênNhóm`** (tên không dấu, không cách, ví dụ `K5-Track1-Day20-NhomAnBinh`). Nộp link repo ở bài **"Lab Submission: Nộp link repo GitHub"** cuối ngày 20 trên LMS; mỗi người trong cặp nộp cùng một link. **Hạn: 23:59 thứ Sáu, 4/12/2026.**

```
K5-Track1-Day20-TênNhóm/
├── README.md                   ← để nguyên đề bài này (hoặc thay bằng giới thiệu nhóm)
├── docs/                       ← hướng dẫn, không cần sửa
├── data/                       ← data của lab, có sẵn; không sửa
└── work/                       ← BÀI NỘP
    ├── TEAM.md                 ← hai người, ai làm phần nào
    ├── 1-product.md            ← Chặng 1
    ├── 2-metrics-dashboard.md  ← Chặng 2
    ├── dashboard/
    │   ├── dashboard.png       ← ảnh toàn bộ dashboard (bắt buộc)
    │   └── (file nguồn nếu có) ← .xlsx hoặc .html, chỉ chứa bảng đã tổng hợp
    ├── 3-labeling/             ← Chặng 3
    │   ├── hand-labels.csv     ← 30 nhãn tay của hai người + nhãn chốt
    │   ├── codebook-B.md
    │   ├── prompt.md           ← hai phiên bản prompt
    │   ├── agreement.md        ← số khớp, bảng nhầm lẫn, 3 tin model gắn sai
    │   └── labels.csv          ← nhãn model: chỉ mã tin và nhãn, không chép chữ
    ├── 4-segments.md           ← Chặng 4, cuối file là "Trả lời sếp"
    └── AI_SUPPORT_LOG.md
```

**Từng file cần có gì:**

| File | Phải có | Chặng |
|---|---|---|
| `1-product.md` | Bản đồ dấu vết (ít nhất 5 dòng); ảnh chụp câu hỏi Snoop và câu trả lời, kèm nhận xét; Core Action Card cho cả sản phẩm và 3 tính năng; kết luận nhịp kèm một quan sát từ data | 1 |
| `2-metrics-dashboard.md` | Bảng metric (6–8 metric, ghi output hay outcome); retention đủ 6 thành phần; 3 giả thuyết; lọc tài khoản (lọc gì, dựa vào đâu, số đổi bao nhiêu); **5 ngã rẽ, mỗi ngã rẽ có số theo hai phương án**; kiểm tay 10 dòng; đối chiếu với AI (dán nguyên câu trả lời); định nghĩa từng thẻ KPI; 3 insight | 2 |
| `dashboard/dashboard.png` | Ảnh **toàn bộ** dashboard: phần A (tối đa 6 thẻ), phần B (ba tính năng), phần C (phân nhóm) | 2, 4 |
| `3-labeling/` | Như cây thư mục ở trên | 3 |
| `4-segments.md` | Định nghĩa nhóm và số người; bảng so ba tính năng giữa các nhóm; chân dung 4 pro user; 2 insight có mã tin dẫn chứng; đề xuất; sự kiện còn thiếu; **trả lời sếp** (kết luận, 3 con số, 1 đề xuất, 1 điều tracking còn thiếu) | 4 |
| `AI_SUPPORT_LOG.md` | Mỗi chặng: dùng AI làm gì, AI sai ở đâu, nhóm sửa gì | Cả bài |

**Dashboard nộp ở dạng nào?** Dùng công cụ gì cũng được, **không bắt buộc HTML**. Chỉ cần:
- **Bắt buộc:** `dashboard/dashboard.png` (hoặc `.pdf`), ảnh chụp đủ ba phần, để coach chấm không cần mở công cụ.
- **Nguồn, chọn một:**
  - link Google Sheets hoặc Looker Studio, để quyền xem;
  - file `.xlsx`;
  - file `.html` (ví dụ nhờ AI dựng).
- File nguồn **chỉ chứa bảng đã tổng hợp** (số theo ngày, theo nhóm…). **Không dán data gốc hay chữ của người học vào.** Repo của bạn để Public.

**Trước khi push:**
- Không sửa hay thêm file nào trong `data/` (trừ nhãn trên phiếu 30 tin).
- Không file nào chứa chữ dài của người học. Trích dẫn dưới 20 chữ, dẫn bằng mã tin.

## Tự soi trước khi nộp

| # | Câu hỏi |
|---|---|
| 1 | Đã lọc tài khoản test, UAT, tài khoản nội bộ chưa? Ghi rõ lọc những gì, dựa vào đâu? |
| 2 | Mỗi tỷ lệ trên dashboard có ghi mẫu số không? |
| 3 | Tử số và mẫu số của mỗi tỷ lệ có cùng nhóm người, cùng khoảng thời gian không? |
| 4 | Luật "xem hết" đã kiểm tay chưa? Có tính trùng đoạn xem lại không? |
| 5 | Tin do bấm nút đã tách khỏi tin người học tự viết chưa? |
| 6 | Nhãn của model đã so với nhãn tay chưa, có số khớp không? |
| 7 | Mỗi insight có số, và có mã dẫn chứng không? |
| 8 | Bài nộp (`work/`, dashboard) có chép chữ dài của người học không? |

## Bảo vệ (5 phút mỗi cặp)

Coach sẽ:
1. Chỉ vào **một con số bất kỳ** trên dashboard: "Số này tính từ file nào, bằng luật nào? Nếu tính cách khác thì ra bao nhiêu?"
2. Chọn **một ngã rẽ**: "Sao bạn chọn cách này?"
3. Chọn **một tin model gắn sai**, hoặc một insight: "Bằng chứng ở đâu?"

**Cả hai người đều có thể bị hỏi** bất kỳ phần nào.

## Thang điểm

| Phần | Điểm |
|---|---:|
| Hiểu sản phẩm và bộ metric (Gate 1, phần đầu Gate 2) | 15 |
| **Ngã rẽ và kiểm chứng:** lọc tài khoản, 5 ngã rẽ có số hai phương án, kiểm tay, đối chiếu với AI, các lựa chọn ở Chặng 3–4 | **30** |
| Dashboard và insight | 15 |
| Gắn nhãn (Gate 3) | 15 |
| Phân nhóm, pro user, trả lời sếp (Gate 4) | 10 |
| **Bảo vệ** | **15** |
| **Tổng** | **100** |

**Cách chấm phần ngã rẽ:**
- Chọn khác đáp án của coach **không bị trừ**, miễn là bạn nói rõ có những cách nào, số đổi ra sao, và vì sao chọn.
- Bị trừ khi không thấy ngã rẽ: chỉ đưa một con số mà không biết còn cách tính khác.
