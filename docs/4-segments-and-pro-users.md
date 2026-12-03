# Chặng 4 · Phân nhóm người dùng, đào sâu pro user, trả lời sếp · khoảng 30 phút

Con số trung bình giấu đi sự khác nhau giữa các nhóm người dùng. Một số ít người dùng rất nhiều có thể kéo cả bức tranh đi. Chặng này tách các nhóm ra và đọc kỹ nhóm dùng sâu nhất.

## Bước 1 · Phân nhóm người dùng

> **Hiểu nhanh · Phân nhóm (segmentation)**
> - **Là gì:** chia người dùng thành vài nhóm theo **hành vi**, để mỗi nhóm có nhu cầu và cách phục vụ khác nhau.
> - **Dễ nhầm:** chia theo đúng một con số đếm (ví dụ số tin nhắn). Người nhắn nhiều có thể chỉ bấm nút nhiều, hoặc là tài khoản thử của đội.
> - **Dễ nhầm (vòng lặp):** định nghĩa nhóm bằng một chỉ số, rồi "phát hiện" nhóm đó cao hơn ở chính chỉ số ấy. Chỉ số dùng để chia nhóm thì không dùng để kết luận nhóm khác nhau.
> - **Hỏi mình:** hai nhóm của bạn có thật sự khác nhau về hành vi không, hay chỉ khác nhau ở đúng cái ngưỡng bạn đặt? Mỗi nhóm đủ đông để kết luận chưa?

Gợi ý **ba trục** để chia (chọn 2–3, hoặc tự đề xuất):

| Trục | Đo bằng (số đếm hành vi, không cần nhãn) | Lấy từ |
|---|---|---|
| Độ đều đặn | Số ngày có hoạt động | 02, 04, 05, 06, 08 |
| Mức học | Số video xem hết, theo luật ở Chặng 2 | 03, 04 |
| **Mức chủ động với AI** | Số tin **tự viết** (bỏ tin do bấm nút); số lần **trả lời bạn học AI** | 05 |
| Mức dùng Sổ hiểu bài | Số ý đã viết, số lần nhờ nhận xét | 07 |

> **Hiểu nhanh · Mức chủ động chưa phải độ sâu**
> - **Là gì:** số đếm cho biết người học **làm nhiều tới đâu**: tự viết bao nhiêu tin, trả lời AI bao nhiêu lần. Nó không cho biết những tin đó **sâu** hay chỉ là "ok", "chào bạn".
> - **Dễ nhầm:** gọi người nhắn nhiều là "học sâu". Muốn biết sâu hay không, phải **đọc**: đó là việc của Bước 2.
> - **Hỏi mình:** trong nhóm chủ động nhất, bao nhiêu người thật sự hỏi đào sâu hay nêu ý riêng, bao nhiêu người chỉ nhắn nhiều?

Một khung để bắt đầu (bạn tự đặt ngưỡng và đổi tên nếu muốn):
- **Ghé qua:** vào vài lần rồi thôi.
- **Học đều:** quay lại theo nhịp buổi học, xem video, ít hỏi AI.
- **Học chủ động (pro user):** quay lại đều **và** chủ động với AI (tự viết nhiều tin, trả lời bạn học AI) hoặc dùng Sổ hiểu bài.

Với mỗi nhóm: số người, % trên người hoạt động, và cách họ dùng **ba tính năng**. Thêm phần **C. Phân nhóm người dùng** vào dashboard.

**Trước khi kết luận ai là pro user:**
- Đã lọc tài khoản test, UAT, tài khoản nội bộ chưa?
- Có ai "nhiều" chỉ vì bấm nút có sẵn, hay để video chạy ở tab khác?


## Bước 2 · Đào sâu pro user

1. Chọn **4 pro user** theo định nghĩa của bạn (nhóm dưới 4 người thì đọc hết). Kiểm từng người thuộc nhóm lớp nào để chắc không phải tài khoản test. Mỗi người trong cặp đọc 2.
2. Với mỗi pro user, đọc **toàn bộ** hội thoại với AI (05), dấu vết xem video (04), Sổ hiểu bài (07, 08). **Gắn bộ nhãn A cho mọi tin của 4 người này** (tay hoặc model): đây là chỗ đo **độ sâu**. Họ chủ động, nhưng có sâu không?
3. Ghi **chân dung hành vi** (không đoán danh tính):
   - Học lúc nào, bao lâu một lần?
   - Hỏi gì? Ở đoạn nào của bài? Dừng ở đâu?
   - Dùng AI để **hiểu** hay để **lấy đáp án**? Có tự nêu ý, có phản biện AI không?
   - Tự chấm **5 câu trả lời** của AI cho người này: có trả lời đúng điều được hỏi không, có rõ không, có từ chối nhầm (bảo "ngoài bài" trong khi đó là nội dung bài) không?
> **Hiểu nhanh · Đọc log bằng AI, tuỳ quy mô**
> - **Vài trăm tới vài nghìn tin** (như tin của 4 pro user, hay một nhóm nhỏ): lọc đúng phần cần đọc ra một file riêng, rồi nhờ AI đọc giúp. Có thể dùng AI coding agent (Claude Code, Codex…) đọc thẳng file, hoặc dán từng lô vào khung chat AI. Bảo AI phân loại, tóm tắt, tìm các kiểu lặp lại, và **dẫn mã tin cho mỗi kiểu**. Ở quy mô này, AI tìm pattern rất tốt.
> - **Rất lớn** (hàng trăm nghìn, hàng triệu tin): không đọc hết được, kể cả bằng AI. Phải đổi cách: lấy mẫu; gắn nhãn bằng model theo lô qua API; gom cụm các tin giống nhau; đếm theo nhãn, theo cụm; rồi chỉ đọc vài tin đại diện của mỗi cụm.
> - **Dễ nhầm:** chép nguyên tóm tắt của AI vào bài. AI có thể bịa ra pattern hoặc gom nhầm. Luôn mở lại vài tin AI dẫn chứng để kiểm.
> - **Hỏi mình:** pattern AI tìm được có lặp lại ở ít nhất 2–3 người không, hay chỉ đúng với một người?

4. **So với số đông:** điều gì pro user làm mà nhóm khác không làm? Điều đó có thể **dạy** cho nhóm khác không (qua thiết kế sản phẩm)?

> **Hiểu nhanh · Đọc log định tính**
> - **Là gì:** đọc kỹ ít người, để hiểu **vì sao** đằng sau con số. Số cho biết "bao nhiêu", log cho biết "như thế nào".
> - **Dễ nhầm:** lấy một hai câu ấn tượng làm kết luận cho cả nhóm. Mỗi điều bạn kết luận nên thấy ở ít nhất 2–3 người.
> - **Hỏi mình:** điều bạn thấy ở pro user có xuất hiện ở nhóm khác không, chỉ ít hơn? Hay hoàn toàn khác?

**Ghi vào `work/4-segments.md`:**
- 2 insight về pro user, mỗi insight dẫn ít nhất 2 mã tin (`T…`) làm chứng.
- 1 đề xuất cho sản phẩm.
- 1 sự kiện còn thiếu: điều bạn muốn biết mà log chưa ghi.

**Quy tắc trích dẫn:**
- Chỉ trích ngắn, dưới 20 chữ.
- Dẫn bằng mã tin, không chép cả đoạn.
- Không ghi chi tiết khiến người khác nhận ra người học.

## Bước 3 · Trả lời sếp

Quay lại câu hỏi ở đầu bài: **"Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?"**

Viết vào cuối `work/4-segments.md`, mục "Trả lời sếp", tối đa 1 trang:
- **Kết luận:** Có / Không / Chưa đủ chứng cứ. Một câu.
- **Ba con số chứng minh,** mỗi số kèm định nghĩa và mẫu số.
- **Một đề xuất** cho đội sản phẩm.
- **Một điều tracking còn thiếu** khiến bạn chưa trả lời chắc được.

> **GATE 4 · Insight có chứng cứ, câu trả lời có số** · Qua gate khi: mỗi nhóm có định nghĩa tính được và số người, có bảng so ba tính năng giữa các nhóm, đã kiểm nhóm pro user không lẫn tài khoản không phải người học; tin của 4 pro user đã gắn nhãn A và có kết luận họ sâu thật hay chỉ nhắn nhiều; mỗi insight về pro user có mã tin dẫn chứng từ ít nhất 2 người, có phần so với số đông, có đề xuất và sự kiện còn thiếu; phần trả lời sếp có kết luận và ba con số kèm định nghĩa, mẫu số.
