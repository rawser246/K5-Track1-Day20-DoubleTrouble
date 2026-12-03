# Chặng 2 · Đo và dựng dashboard · khoảng 75 phút

Chặng này đi từ câu hỏi "đo gì" tới con số và dashboard: chọn bộ metric, làm sạch data, quyết định ở các ngã rẽ, kiểm lại, rồi trình bày.

## Bước 1 · Bộ metric

Mục tiêu: một bộ 6–8 metric **tính được từ data đang có**, mỗi metric nối với core action ở Chặng 1, và ghi rõ là đo **output** hay **outcome**.

### Activation

> **Hiểu nhanh · Activation**
> - **Là gì:** lúc người học mới **lần đầu thật sự nhận được giá trị**. Chỉ xảy ra một lần với mỗi người.
> - **Dễ nhầm:** lấy "đăng nhập" hay "mở video lần đầu" làm activation. Lẫn activation (một lần) với active (xét lại theo từng kỳ).
> - **Hỏi mình:** người học mới làm gì thì lần đầu thấy "à, cái này có ích"? Trong bao lâu kể từ lúc bắt đầu? Chú ý: phần lớn tài khoản được tạo hàng loạt cùng một ngày khi nhập danh sách lớp, nên "ngày tạo tài khoản" chưa chắc là lúc người học bắt đầu. Bạn chọn mốc bắt đầu nào?

Viết: **sự kiện bắt đầu · sự kiện activation · khung thời gian**.

### Engagement

> **Hiểu nhanh · Engagement**
> - **Là gì:** dùng nhiều và sâu tới đâu, theo ba góc: **tần suất** (bao nhiêu lần trong một nhịp), **độ sâu** (mỗi lần được bao nhiêu giá trị), **độ rộng** (dùng bao nhiêu tính năng).
> - **Dễ nhầm:** engagement cao chưa chắc tốt. Hỏi AI rất nhiều có khi vì AI mãi chưa trả lời đúng điều người học cần. Xem video rất lâu có khi vì để video chạy ở tab khác.
> - **Hỏi mình:** với Preclass, "dùng nhiều hơn" có nghĩa là người học được lợi nhiều hơn không? Góc nào nói đúng nhất chuyện họ được lợi?

### Retention đủ 6 thành phần

Định nghĩa retention của bạn phải có đủ:
1. **Ai:** nhóm người nào được tính (có lọc ai ra không?).
2. **Mốc bắt đầu:** tính từ đâu (ngày tạo tài khoản? ngày activation?).
3. **Hành vi tính là "quay lại":** làm gì thì được tính.
4. **Nhịp:** theo kết luận nhịp ở Chặng 1.
5. **Kỳ đo:** kỳ thứ mấy (ví dụ kỳ 1, kỳ 2…).
6. **Mẫu số:** chia cho ai.

### North Star, chỉ báo sớm, chỉ số canh chừng

> **Hiểu nhanh · North Star, chỉ báo sớm, chỉ số canh chừng**
> - **North Star:** một con số đi theo giá trị người học nhận được. Tăng con số này thì sản phẩm thật sự tốt lên.
> - **Chỉ báo sớm:** con số nhích trước North Star, đo được sớm, để biết mình đang đi đúng hướng.
> - **Chỉ số canh chừng (counter-metric, guardrail):** con số có thể xấu đi khi bạn cố đẩy North Star lên.
> - **Dễ nhầm:** chọn "số tin nhắn với AI" làm North Star. Đó là output: tăng mạnh có khi vì AI trả lời kém, người học phải hỏi lại.
> - **Hỏi mình:** nếu đội sản phẩm được thưởng theo con số bạn chọn, họ có thể "gian" bằng cách nào? Cái gì sẽ xấu đi?

### Bảng metric

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | | | | | |

Có ít nhất: 1 activation, 1 engagement, 1 retention (đủ 6 thành phần), 1 North Star, 1 chỉ số canh chừng, và ít nhất một metric cho **mỗi** tính năng.

**Ba giả thuyết** bạn muốn kiểm bằng data. Ví dụ dạng: "Người học … thì … nhiều hơn, vì …." Các bước sau và Chặng 3, 4 sẽ kiểm chúng.

## Bước 2–4 · Tính từ data

Bạn biến bộ metric ở Bước 1 thành con số. Đây là chặng có nhiều **ngã rẽ** nhất: cùng một câu hỏi, tính theo hai cách ra hai số khác nhau. Không có cách nào "đúng sẵn". Bạn chọn, ghi lại, và bảo vệ.

**Thứ tự làm:**
1. Viết luật bằng chữ.
2. Rồi mới tính, bằng Sheets, Python hay nhờ AI viết code.
3. Cuối cùng kiểm tay.

Luật là phần của bạn. AI chỉ chạy luật.

## Bước 2 · Làm sạch data trước khi tính

> **Hiểu nhanh · Lọc tài khoản không phải người dùng thật**
> - **Là gì:** log thật luôn lẫn tài khoản của đội làm sản phẩm: tài khoản **test**, tài khoản **UAT** (dùng để kiểm thử trước khi phát hành), tài khoản nội bộ, tài khoản của người hỗ trợ. Họ dùng app rất nhiều, theo cách người học thật không bao giờ dùng.
> - **Ví dụ:** ở các đội phân tích sản phẩm, gần như query nào cũng có một dòng lọc tài khoản test hoặc UAT. Quên dòng đó thì "người dùng tích cực nhất" có khi là chính kỹ sư của đội.
> - **Dễ nhầm:** chỉ lọc khi thấy tên tài khoản lạ. Hãy chủ động tìm: nhóm tài khoản nào trông không giống lớp học? Ai có hành vi bất thường (nhắn rất nhiều tin, hỏi kiểu thử hệ thống)?
> - **Hỏi mình:** trong `01_learners.csv`, những nhóm tài khoản nào không phải lớp học? Tên nhóm test hay UAT không phải lúc nào cũng có chữ "test": hãy nhìn tên lạ và hành vi lạ. Nhóm không ghi tên thì bạn giữ hay bỏ, vì sao? Bỏ họ ra thì các số chính đổi bao nhiêu?

> **Hiểu nhanh · Tài khoản có sẵn nhưng chưa từng dùng**
> - **Là gì:** danh sách lớp được nhập vào hệ thống, nên nhiều tài khoản tồn tại mà chủ nhân chưa từng mở app.
> - **Hỏi mình:** bao nhiêu tài khoản không có dấu vết nào? Có nhóm lớp nào gần như không hoạt động không? Chia cho tổng số tài khoản thì tỷ lệ của bạn nói lên điều gì?

> **Hiểu nhanh · Hai nguồn, hai mốc thời gian**
> - **Là gì:** các file không bắt đầu ghi cùng một ngày. Xem lại mục "Quy ước chung" trong mô tả data.
> - **Dễ nhầm:** lấy tử số từ file này, mẫu số từ file kia, khác khoảng thời gian. Kết quả là một tỷ lệ vô nghĩa.
> - **Hỏi mình:** tử số và mẫu số của mỗi tỷ lệ có cùng nhóm người, cùng khoảng thời gian không?

## Bước 3 · Năm ngã rẽ

Với **mỗi ngã rẽ**, ghi vào `work/2-metrics-dashboard.md`, mục "Ngã rẽ":
- phương án bạn chọn và phương án bạn bỏ;
- số tính theo **cả hai** phương án;
- vì sao chọn.

| # | Ngã rẽ | Câu hỏi gợi mở |
|---|---|---|
| N1 | **Lọc tài khoản** | Lọc nhóm nào ra (test, UAT, nội bộ, người hỗ trợ)? Dựa vào cột nào, hành vi nào? |
| N2 | **Ai là người hoạt động, trong khoảng thời gian nào** | Có dấu vết ở file nào thì tính? Các file bắt đầu ghi ở những ngày khác nhau: bạn tính trên toàn bộ data, hay chỉ khoảng mọi file đều có ghi? Một người chỉ có tin chat mà không có phiên dùng app thì sao? |
| N3 | **Thế nào là "xem hết"** | Trước hết: một "lượt xem" là mỗi lần mở video, hay mỗi cặp người × video? Rồi: dùng sự kiện "xem tới cuối", hay dùng phần video đã thật sự phát? Ngưỡng bao nhiêu %? **Có cách nào sinh ra sự kiện "xem tới cuối" mà không xem hết không?** Khi cộng các đoạn đã xem, đoạn xem lại tính một hay hai lần? |
| N4 | **Ai là người dùng Sổ hiểu bài** | Mở tab sổ là dùng, hay phải viết ít nhất một ý? Mẫu số là toàn bộ tài khoản, người hoạt động, hay người hoạt động **từ ngày sổ ra mắt**? |
| N5 | **Thế nào là "quay lại"** | Đếm số phiên, hay đếm số ngày có hoạt động? Một người mở app một lần rồi để tab cả tuần thì có bao nhiêu phiên? |

Câu "tin nào tính là người học hỏi AI" (có tính câu do app tự điền khi bấm nút không) được xử lý ở Chặng 3, bằng bộ nhãn A. Trên dashboard, khi đưa thẻ "dùng trợ giảng AI", ghi rõ bạn có tính tin bấm nút hay không.

> **Hiểu nhanh · Mẫu số**
> - **Là gì:** con số bạn chia cho. Cùng một tử số, đổi mẫu số thì tỷ lệ có thể đổi gấp năm, gấp mười lần.
> - **Ví dụ:** "10% người dùng tính năng X" có thể là 10% tổng tài khoản, 10% người hoạt động, hay 10% người đã thấy tính năng X. Ba con số kể ba chuyện khác nhau.
> - **Hỏi mình:** với mỗi tỷ lệ trên dashboard, người đọc có biết bạn chia cho ai không? Mẫu số đó có công bằng với tính năng mới ra mắt không?

> **Hiểu nhanh · Đoạn trùng**
> - **Là gì:** trình phát ghi các đoạn đã phát. Người học tua lại xem tiếp thì một đoạn bị ghi nhiều lần.
> - **Dễ nhầm:** cộng thẳng độ dài các đoạn rồi chia cho độ dài video, được những con số trên 100%.
> - **Hỏi mình:** bạn muốn đo "đã xem bao nhiêu phần của video" hay "đã phát bao nhiêu giây"? Hai câu hỏi cần hai cách tính.

## Bước 4 · Kiểm tay và kiểm AI

**Kiểm tay:** chọn ngẫu nhiên 10 cặp người × video. Đọc từng dòng dấu vết của họ trong `04_video_events.csv`, tự kết luận "xem hết hay không", so với kết quả luật của bạn. Ghi số khớp trên 10.

**Kiểm AI:** đưa cho AI (cùng data) hai câu hỏi:
- "Bao nhiêu % người học xem hết video?"
- "Bao nhiêu % người học dùng trợ giảng AI?"

Dùng công cụ AI có chế độ không lấy dữ liệu để huấn luyện. Dán nguyên câu trả lời của AI vào `work/2-metrics-dashboard.md`. Đối chiếu với số của bạn. Nếu khác, giải thích vì sao. Bên nào đúng hơn, theo tiêu chí nào? Nếu giống, AI có giải thích được các ngã rẽ không, hay chỉ ra một con số?

## Bước 5 · Dashboard và ba insight

Dashboard trả lời câu hỏi của sếp, không trưng hết mọi con số bạn tính được.

**Dùng công cụ gì cũng được:** Google Sheets, Looker Studio, Excel, Python, hay một trang HTML nhờ AI dựng. Chấm ở việc chọn và đọc số, không chấm độ đẹp.

### Ba phần, đi từ tổng quát tới chi tiết

| Phần | Cho ai | Nội dung | Làm ở |
|---|---|---|---|
| **A. Tổng quan** | Sếp, đọc trong 30 giây | Tối đa **6 thẻ KPI**. Mỗi thẻ: con số, định nghĩa một dòng, so với gì (ví dụ trước và sau một mốc) | Bước này |
| **B. Theo tính năng** | PM của từng tính năng | **Video:** người học bỏ dở ở đâu. **Trợ giảng AI:** dùng lúc nào, ở đoạn nào của bài. **Sổ hiểu bài:** từ ngày ra mắt, ai dùng, dùng tới đâu | Bước này |
| **C. Phân nhóm người dùng** | Đội tăng trưởng | Các nhóm người dùng và họ khác nhau thế nào | Chặng 4 |

> **Hiểu nhanh · Thẻ KPI**
> - **Là gì:** một con số đứng riêng, đọc là hiểu, nối thẳng với câu hỏi kinh doanh.
> - **Dễ nhầm:** sáu thẻ đều là output (số tin nhắn, số lượt mở, số phút xem). Nhìn vào chỉ thấy app "bận", không biết người học có được lợi không.
> - **Hỏi mình:** nếu sếp chỉ nhìn sáu thẻ này, họ trả lời được câu "sản phẩm có giúp người học hiểu bài không" chưa? Thẻ nào là outcome?

### Gợi ý biểu đồ cho phần B

- **Video bỏ dở ở đâu:** trục ngang là % độ dài video (0–100), trục dọc là số người còn đang xem tới mốc đó. Đường tụt mạnh chỗ nào thì chỗ đó có chuyện.
- **Trợ giảng AI được hỏi ở đâu:** biểu đồ chấm (scatter). Trục ngang là vị trí trong video (giây hoặc %), trục dọc là ngày học hoặc từng video. Mỗi chấm là một tin nhắn. Chỗ chấm dồn lại là chỗ người học vướng.
- **Sổ hiểu bài sau ra mắt:** theo từng ngày từ 17/11: số người mở sổ, số người viết, số người viết lại sau khi được nhận xét.

> **Hiểu nhanh · Một biểu đồ, một câu hỏi**
> - **Hỏi mình:** mỗi biểu đồ trả lời câu hỏi nào? Nếu không viết được câu hỏi đó trong một dòng, bỏ biểu đồ đi.

### Ba insight

Dưới dashboard, viết **ba insight**. Mỗi insight gồm:
- **Điều thấy:** một câu, có số.
- **Vì sao có thể như vậy:** giả thuyết.
- **Nên làm gì hoặc kiểm gì tiếp.**

Ít nhất một insight kiểm một giả thuyết ở Bước 1: đúng, sai, hay chưa đủ data để nói?

**Ghi vào `work/2-metrics-dashboard.md`.**

> **GATE 2 · Số có luật, dashboard trả lời được câu hỏi** · Qua gate khi: mọi metric chỉ ra được file và cột để tính, có ít nhất một metric outcome và một chỉ số canh chừng, retention đủ 6 thành phần, có ba giả thuyết; đã lọc tài khoản không phải người học và nói rõ lọc gì; đủ 5 ngã rẽ, mỗi ngã rẽ có số theo hai phương án; có kiểm tay 10 dòng và phần đối chiếu với AI; dashboard phần A tối đa 6 thẻ (có ít nhất một thẻ outcome, mỗi thẻ ghi định nghĩa và mẫu số), phần B đủ ba tính năng; có ba insight.
