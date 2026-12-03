# Chặng 1 · Hiểu sản phẩm · khoảng 30 phút

Người làm sản phẩm giỏi dùng sản phẩm trước rồi mới nhìn số. Chặng này: dùng thử Preclass, xem mỗi thao tác để lại dấu vết gì, rồi trả lời hai câu nền tảng: người học thật sự cần gì (core action), và họ cần nó bao lâu một lần (nhịp).

## Bước 1 · Dùng thử và đọc dấu vết

### Dùng thử

Đăng nhập Preclass bằng tài khoản của bạn: https://preclass-online.com/

Mỗi người trong cặp tự làm, bằng tài khoản của mình, trên máy của mình:
1. Vào **Lớp học AI**, chọn một module bất kỳ, xem video ít nhất 3 phút.
2. Trả lời một câu hỏi bật lên giữa video (nếu có).
3. Hỏi trợ giảng **Snoop** một câu bạn thật sự thắc mắc. Đọc câu trả lời.
4. Đợi tới lúc một bạn học AI (Ducky, Naveen, Cụt, Dino) lên tiếng. Trả lời bạn ấy một câu.
5. Nếu bài là slide: bôi đen một câu gợi ý trên slide và bấm hỏi, xem câu hỏi được tự điền ra sao. Nếu bài là video thì bỏ qua bước này.
6. Mở tab **Sổ hiểu bài**, viết lại một ý chính bằng lời của bạn, nhờ Snoop nhận xét.

**Chụp màn hình** câu bạn hỏi Snoop và câu Snoop trả lời. Ghi một câu: câu trả lời đó có giúp bạn hiểu không, vì sao.

### Đọc dấu vết

Mở [mô tả data](data-dictionary.md). Với mỗi việc bạn vừa làm ở trên, tìm xem nó để lại **dòng dữ liệu nào**: file nào, sự kiện nào, cột nào.

> **Hiểu nhanh · Dấu vết (event)**
> - **Là gì:** một dòng dữ liệu hệ thống ghi lại khi một việc **đã xảy ra**: mở video, gửi tin nhắn, đóng tab sổ. Bộ data gồm hàng chục nghìn dấu vết như vậy.
> - **Ví dụ:** bạn bấm mở một video → một dòng `video_opened`. Bạn dừng video hay chuyển tab → trình phát gửi một dòng ghi các đoạn bạn vừa xem.
> - **Dễ nhầm:** dấu vết ghi **hành động**, không ghi **ý nghĩ**. Log không biết bạn có hiểu bài hay không, không biết bạn đang xem hay đã đi pha cà phê. Muốn suy ra "hiểu" hay "xem thật", bạn phải tự đặt luật.
> - **Hỏi mình:** việc nào bạn vừa làm **không** để lại dấu vết nào? Việc nào để lại dấu vết nhưng dấu vết đó có thể nói sai về điều bạn thật sự làm?

**Ghi vào `work/1-product.md`, mục "Bản đồ dấu vết":**

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| … | … | … | … |

Tối thiểu 5 dòng, kèm ảnh chụp ở bước 1.3.

## Bước 2 · Core action

> **Hiểu nhanh · Core job, core action, core value event**
> - **Core job:** việc người học đang cố làm xong, có hay không có Preclass.
> - **Core action:** việc người học **làm** trong app để tiến gần tới giá trị. Làm xong là đã tiến gần rõ rệt.
> - **Core value event:** điều **đã xảy ra** chứng minh giá trị tới tay người học. Thường là một trạng thái ghi lại được.
> - **Dễ nhầm:** lấy thao tác giao diện ("mở app", "mở video", "gửi tin cho AI") làm core action. Đó là **output** của sản phẩm, chưa chắc là giá trị (deck AI ngày 20, slide 5–6).
> - **Hỏi mình:** người học "thuê" Preclass để làm việc gì trước buổi lớp? Nếu ngày mai Preclass biến mất, họ mất điều gì? Một người mở video rồi bỏ đi có nhận được giá trị không?

Điền **Core Action Card** cho cả sản phẩm và cho từng tính năng:

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | | | |
| Xem video | | | |
| Trợ giảng AI | | | |
| Sổ hiểu bài | | | |

> **Hiểu nhanh · Với sản phẩm AI, "AI đã trả lời" chưa phải là xong**
> - **Là gì:** sản phẩm thường chỉ có AI tạo ra **output** (một câu trả lời). Giá trị nằm ở chỗ người học **làm được gì sau đó**: hiểu ra, tự giải thích được, trả lời đúng câu sau.
> - **Hỏi mình:** với trợ giảng AI, khi nào bạn tin là một lượt hỏi đáp đã "xong việc" cho người học? Data có dấu vết nào gần với điều đó không, hay phải tự suy?

## Bước 3 · Nhịp tự nhiên

> **Hiểu nhanh · Nhịp tự nhiên và nhịp đo**
> - **Là gì:** người học tự cần Preclass bao lâu một lần khi chưa ai nhắc. Nhịp đo (cadence) là khung thời gian bạn dùng để hỏi "họ có quay lại không": ngày, tuần, theo buổi học, theo chặng khoá học.
> - **Dễ nhầm:** chọn DAU vì dashboard nào cũng có DAU. App học theo lịch khoá thì nhịp có thể đi theo lịch buổi học, không theo ngày.
> - **Hỏi mình:** người học vào Preclass theo từng đợt hay rải đều? Nội dung của ngày học N được xem vào những ngày nào? Nếu một người chỉ vào app 2 lần mỗi tuần, đúng đợt học bài mới, họ là người dùng tốt hay kém?

Viết **kết luận nhịp**:

> Với người học Preclass, core action … thường xảy ra …, vì …. Vì vậy nhịp đo hợp là …, không phải ….

Kèm **một quan sát từ data**: mở `02_app_sessions.csv` hoặc `04_video_events.csv`, xem người học vào app những ngày nào, giờ nào, và nội dung từng ngày học được xem vào lúc nào. Nhịp thật có khớp với điều bạn đoán không? (Data không có lịch buổi lớp; hãy suy từ chính hành vi.)

**Ghi vào `work/1-product.md`.**

> **GATE 1 · Hiểu sản phẩm trước khi đo** · Qua gate khi: mỗi bước đã làm có dòng dữ liệu tương ứng (hoặc ghi rõ là không có), và có ít nhất một chỗ dấu vết có thể nói sai; core action có người làm, đối tượng, quy tắc "xong", và giải thích được vì sao "mở video" hay "nhắn AI" chưa phải core action; kết luận nhịp có lý do và một quan sát từ data.
