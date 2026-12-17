# Giải thích bộ slide HUST 21 trang

Giữ bố cục và phần trình chiếu của bộ 21 slide cũ. Phần dưới dùng để hiểu và tập nói; không cần đọc hết thành lời. Trong PowerPoint, mở Notes để xem lời dẫn theo từng trang.

Mạch kể: vấn đề đường khoanh → dữ liệu và mô hình → cách đo → giãn chọn lọc → xử lý bất đồng → kết quả và giới hạn.

## Slide 1. Ảnh hưởng của đường khoanh đến phân loại tổn thương vú trên ảnh siêu âm

Điều cần người nghe hiểu: Hãy hình dung hai người cùng khoanh một vết mực. Họ có thể chênh nhau một chút ở mép. Nhóm muốn đo xem máy phản ứng ra sao với chênh lệch ấy, sau đó thử giãn đường khoanh có chọn lọc.

Lời dẫn và cách giải thích:

- Kính thưa thầy cô và các bạn, nhóm 5 xin trình bày nghiên cứu về đường khoanh tổn thương trên ảnh siêu âm vú.
- Nếu cùng một ảnh mà đường khoanh lệch đi một chút, liệu máy còn xếp tổn thương vào cùng một nhóm? Chúng em kiểm tra điều đó trên BUS-BRA và thử một cách giảm sai số.
- Cách dẫn giải: Hãy hình dung hai người cùng khoanh một vết mực. Họ có thể chênh nhau một chút ở mép. Nhóm muốn đo xem máy phản ứng ra sao với chênh lệch ấy, sau đó thử giãn đường khoanh có chọn lọc.
- Nếu được hỏi “Nhóm có tự tìm khối u trên ảnh không?”: Bộ dữ liệu đã có vùng tổn thương. Nhóm phân loại lành hay ác cho tổn thương đã khoanh.

Nguồn đối chiếu:
- Gómez-Flores và cộng sự, BUS-BRA. https://doi.org/10.1002/mp.16812
- Nhóm 5, nghiên cứu mô phỏng trên đường khoanh có sẵn, tháng 12/2026.

## Slide 2. I. Đường khoanh cho mô hình biết điều gì?

Điều cần người nghe hiểu: Chỉ vào một vị trí trên ảnh bên trái rồi chỉ sang vị trí tương ứng ở bên phải. “Mặt nạ” là bản đánh dấu vị trí. Màu trắng chỉ có nghĩa là ở trong vùng khoanh.

Lời dẫn và cách giải thích:

- Hai hình này thuộc cùng một ca. Bên trái là ảnh siêu âm. Bên phải, vùng trắng đánh dấu các điểm ảnh nằm trong tổn thương. Phần đen là vùng còn lại.
- Em xin mời thầy cô nhìn vào rìa vùng trắng. Nếu dịch đường rìa đó, một số điểm ảnh ở sát mép sẽ đi vào hoặc ra khỏi vùng mà mô hình sử dụng.
- Cách dẫn giải: Chỉ vào một vị trí trên ảnh bên trái rồi chỉ sang vị trí tương ứng ở bên phải. “Mặt nạ” là bản đánh dấu vị trí. Màu trắng chỉ có nghĩa là ở trong vùng khoanh.
- Vùng khoanh được cung cấp sẵn trong BUS-BRA. Bài này không tìm tổn thương trên toàn bộ vú; bài này phân loại lành hay ác cho tổn thương đã được đánh dấu. Nhãn lành/ác là đáp án đối chiếu, không được suy ra chỉ từ màu trắng của mặt nạ.
- Nếu được hỏi “Vùng trắng có phải là ung thư không?”: Vùng trắng chỉ vị trí tổn thương. Muốn biết nhóm dự đoán đúng hay sai, phải so với nhãn lành hoặc ác của bộ dữ liệu.

Nguồn đối chiếu:
- Gómez-Flores W., Gregorio-Calas M. J., Pereira W. C. A. BUS-BRA. Medical Physics, 2024. https://doi.org/10.1002/mp.16812
- BUS-BRA, Images/bus_0077-s.png và Masks/mask_0077-s.png.

## Slide 3. I. Một ảnh có thể cho hai kết luận

Điều cần người nghe hiểu: Dùng ngón tay đi theo đường ngang 0,5. Hai lần ở trên ngưỡng chứng minh rằng chỉ đổi đường khoanh cũng đủ đổi nhãn dự đoán trong ví dụ này. Mỗi lần là một đường phụ, không phải lúc sau bệnh nặng hơn.

Lời dẫn và cách giải thích:

- Điểm mô hình nằm từ 0 đến 1. Điểm cao hơn nghĩa là mô hình nghiêng về ác tính hơn. Nhóm dùng mốc giữa 0,5 để so sánh nhất quán và chưa xác định ngưỡng tối ưu cho lâm sàng.
- Tám điểm trên biểu đồ đều thuộc ca 0077 vừa xem. Đường ngang màu đỏ là ngưỡng phân loại của nghiên cứu. Hai điểm nằm trên ngưỡng, sáu điểm nằm dưới.
- Nếu chỉ báo cáo độ chính xác với đường khoanh gốc, chúng em chưa biết có bao nhiêu người gặp tình huống này. Đó là câu hỏi còn bỏ ngỏ trong phần đánh giá ban đầu của nhóm.
- Cách dẫn giải: Dùng ngón tay đi theo đường ngang 0,5. Hai lần ở trên ngưỡng chứng minh rằng chỉ đổi đường khoanh cũng đủ đổi nhãn dự đoán trong ví dụ này. Mỗi lần là một đường phụ, không phải lúc sau bệnh nặng hơn.
- Ta có hai tầng lấy trung bình: trung bình hai nhánh trên từng ảnh, rồi trung bình các ảnh của một người. Người chỉ có một ảnh thì giữ điểm ảnh đó.
- 0,5 là ngưỡng phân loại quy ước để các phép thử cùng một mốc so sánh. Đây không phải ngưỡng đã tối ưu về lâm sàng.
- Trong nghiên cứu này, điểm trên 0,5 được gọi là ác; từ 0,5 trở xuống gọi là lành. Hai điểm trong bảng được làm tròn nên phép cộng tay có thể lệch 0,001 so với điểm dùng phân loại.
- Trọng số ghép 50–50 là lựa chọn của nhóm, khác với hàng triệu trọng số bên trong mạng đã học khi huấn luyện. Việc chia đều không chứng minh hai mạng đáng tin ngang nhau. Các phép học trọng số đã thử được ghi ở phụ lục.
- Điểm ở đây là điểm ghép của mô hình. Điểm lớn hơn 0,5 được xếp ác, còn lại là lành. Đây là mốc quy ước để so các phép thử, chưa phải ngưỡng tối ưu lâm sàng.
- Nếu được hỏi “Vậy hai trên tám có nghĩa xác suất ung thư là 25% không?”: Không. Đó là tần suất mô hình xếp vào nhóm ác với tám đường mô phỏng. Tình trạng thực của người này vẫn giữ nguyên.

Nguồn đối chiếu:
- Nhóm 5, score_variation/original_draws.csv, series 1, radius 1, case_id 77, probe_1 đến probe_8.
- Biểu đồ làm tròn đến ba chữ số thập phân. Đường nối chỉ giúp theo dõi các lần mô phỏng, không biểu diễn thời gian.
- Gómez-Flores W., Gregorio-Calas M. J., Pereira W. C. A. BUS-BRA. Medical Physics, 2024. https://doi.org/10.1002/mp.16812
- Nhóm 5, dilate2_all/image_scores.csv, bus_0530-l và bus_0530-r. Điểm hai ảnh 0,484783434 và 0,485876722, trung bình 0,485330078.

## Slide 4. I. Câu hỏi và mục tiêu nghiên cứu

Điều cần người nghe hiểu: Nhấn vào hai ý khác nhau. Ổn định nghĩa là các lần cho kết luận giống nhau. Chính xác nghĩa là kết luận phù hợp với nhãn thật. Máy có thể rất ổn định nhưng luôn sai ở một ca.

Lời dẫn và cách giải thích:

- Câu hỏi đầu đo độ ổn định. Mô hình có thể đổi ý khi đường khoanh thay đổi, nhưng đổi ý có thể làm đúng hơn hoặc sai hơn.
- Vì vậy, ở câu hỏi thứ hai, chúng em đối chiếu với nhãn thật. Chúng em chỉ tính là đạt mục tiêu khi phát hiện thêm ca ác và tổng số ca lành bị báo nhầm không tăng trong cùng lượt.
- Bước thứ nhất thay đổi vùng khoanh đầu vào. Bước thứ hai chỉ thay đổi quyết định cuối ở những ca hai mạng bất đồng mạnh.
- Cách dẫn giải: Nhấn vào hai ý khác nhau. Ổn định nghĩa là các lần cho kết luận giống nhau. Chính xác nghĩa là kết luận phù hợp với nhãn thật. Máy có thể rất ổn định nhưng luôn sai ở một ca.
- Nếu được hỏi “Nếu phát hiện thêm một ca ác nhưng báo nhầm thêm một ca lành thì sao?”: Theo tiêu chí của nhóm, lượt đó chưa đạt mục tiêu vì số báo nhầm đã tăng.

Nguồn đối chiếu:
- Nhóm 5, selective/contours/PROTOCOL.md và selective/KET_QUA.md, mục 2.

## Slide 5. II. BUS-BRA có 1.875 ảnh của 1.064 người

Điều cần người nghe hiểu: Bắt đầu từ hai cột. 722 và 342 cộng lại thành 1.064. Sau đó dùng bảng giải thích vì sao có nhiều ảnh hơn số người. Một người có hai ảnh vẫn chỉ có một kết luận.

Lời dẫn và cách giải thích:

- Bộ dữ liệu có 1.875 ảnh, nhưng chỉ có 1.064 người. Có 253 người có một ảnh và 811 người có hai ảnh. Nhân đôi 811 rồi cộng 253 sẽ ra đúng 1.875.
- Trong 1.064 người, có 342 người thuộc nhóm ác và 722 người thuộc nhóm lành. Đây là hai mẫu số để tính độ nhạy và độ đặc hiệu ở phần kết quả.
- Cách dẫn giải: Bắt đầu từ hai cột. 722 và 342 cộng lại thành 1.064. Sau đó dùng bảng giải thích vì sao có nhiều ảnh hơn số người. Một người có hai ảnh vẫn chỉ có một kết luận.
- Kiểm tra chéo 5 phần nghĩa là chia người thành 5 nhóm. Ở một lượt, dùng mô hình phù hợp để dự đoán nhóm bị giữ lại; làm đủ 5 lượt rồi ghép các dự đoán kiểm tra. Không chia ngẫu nhiên theo ảnh vì hai ảnh của một người có thể lọt vào cả huấn luyện và kiểm tra.
- Điểm R50 lấy từ mô hình tác giả; nhánh R18 là tổ hợp ba mạng nhóm đã huấn luyện. Đánh giá ở đây dùng các dự đoán ngoài phần huấn luyện tương ứng. Các quy tắc tiền xử lý được khảo sát sau đó vẫn có nguy cơ chọn sau khi xem lỗi.
- Nếu được hỏi “Vì sao trước đây nhóm từng nói 88,37%?”: Con số trước đây tính trên từng ảnh. Phần này gộp điểm theo người rồi mới phân loại. Hai tỷ lệ có đơn vị phân tích khác nhau nên không lấy hiệu để kết luận mức cải thiện.

Nguồn đối chiếu:
- Gómez-Flores W., Gregorio-Calas M. J., Pereira W. C. A. BUS-BRA. Medical Physics, 2024. https://doi.org/10.1002/mp.16812
- BUS-BRA, bus_data.csv, các cột Case và Pathology. Nhóm 5, selective/view_check.csv, mỗi hàng một người.

## Slide 6. II. Từ hai mô hình đến một kết luận

Điều cần người nghe hiểu: Hai nhánh có tiếng nói ngang nhau. Nếu lấy trung bình thẳng cả bốn mạng thì ba R18 sẽ chiếm ba phần tư, khác công thức của nhóm. Tên R18 và R50 là cách gọi tắt hai kiến trúc ResNet.

Lời dẫn và cách giải thích:

- R18 và R50 là hai mạng phân loại ảnh. Nhóm lấy trung bình điểm của ba mạng R18 thành một điểm rồi cho điểm này và điểm R50 trọng số bằng nhau.
- Ở ảnh thứ nhất, R18 cho khoảng 0,932 nhưng R50 chỉ cho khoảng 0,038. Trung bình là 0,485. Sau khi gộp cả hai ảnh bằng điểm chưa làm tròn, kết quả của người này vẫn dưới 0,5.
- Nhãn bộ dữ liệu là ác tính. Đây là một trường hợp bỏ sót mà chúng em sẽ quay lại khi trình bày cách giãn.
- Điểm trung bình gần 0,5 có thể xuất phát từ hai điểm đều gần 0,5 hoặc từ hai điểm rất xa nhau. Sau phần giãn, chúng em sẽ xem riêng trường hợp thứ hai.
- Cách dẫn giải: Hai nhánh có tiếng nói ngang nhau. Nếu lấy trung bình thẳng cả bốn mạng thì ba R18 sẽ chiếm ba phần tư, khác công thức của nhóm. Tên R18 và R50 là cách gọi tắt hai kiến trúc ResNet.
- Ta có hai tầng lấy trung bình: trung bình hai nhánh trên từng ảnh, rồi trung bình các ảnh của một người. Người chỉ có một ảnh thì giữ điểm ảnh đó.
- 0,5 là ngưỡng phân loại quy ước để các phép thử cùng một mốc so sánh. Đây không phải ngưỡng đã tối ưu về lâm sàng.
- Trong nghiên cứu này, điểm trên 0,5 được gọi là ác; từ 0,5 trở xuống gọi là lành. Hai điểm trong bảng được làm tròn nên phép cộng tay có thể lệch 0,001 so với điểm dùng phân loại.
- Trọng số ghép 50–50 là lựa chọn của nhóm, khác với hàng triệu trọng số bên trong mạng đã học khi huấn luyện. Việc chia đều không chứng minh hai mạng đáng tin ngang nhau. Các phép học trọng số đã thử được ghi ở phụ lục.
- Không nói trọng số ghép được thừa hưởng từ tác giả. Đây là lựa chọn của nhóm, đã thử thay bằng cách học từ dữ liệu nhưng chưa cải thiện mục tiêu.
- Hàng 2 thay ngưỡng phân loại, vẫn chia đều hai nhánh. Hàng 3 thay cả w lẫn ngưỡng. Vì vậy không gán mọi thay đổi của hàng 3 chỉ cho trọng số.
- Mỗi người được chấm trong nhóm giữ lại, không chọn w trực tiếp để tối ưu toàn bộ 1.064 đáp án. Giới hạn báo nhầm trên tập hiệu chỉnh không bảo đảm đạt giới hạn đó trên tập chấm.
- Các kết quả này không chứng minh 50–50 tối ưu trong mọi hoàn cảnh. Nó là mốc dễ giải thích mà các phương án học trọng số đang thử chưa vượt qua theo cả hai loại lỗi.
- Kết quả vòng học trọng số trên điểm gốc: giữ w=0,5 và ngưỡng 0,5 cho 50 ca ác bỏ sót/62 ca lành báo nhầm; giữ w=0,5 nhưng học ngưỡng cho 59/58; học cả w và ngưỡng cho 61/66. Vì chưa giảm bỏ sót theo mục tiêu, nhóm giữ chia đều làm mốc. Không nói 50–50 là trọng số tối ưu được chứng minh.
- Nếu được hỏi “0,485 có phải người này có 48,5% nguy cơ mắc bệnh?”: Không thể diễn giải như vậy. Nhóm dùng điểm của mạng để phân loại và chưa chứng minh điểm này khớp với xác suất bệnh thực tế.

Nguồn đối chiếu:
- Gómez-Flores W., Gregorio-Calas M. J., Pereira W. C. A. BUS-BRA. Medical Physics, 2024. https://doi.org/10.1002/mp.16812
- Nhóm 5, dilate2_all/image_scores.csv, bus_0530-l và bus_0530-r. Điểm hai ảnh 0,484783434 và 0,485876722, trung bình 0,485330078.
- outputs/busbra_constrained_fusion_20261215/PLAN.md; summary.csv

## Slide 7. II. Mô hình nhận ba kênh ảnh

Điều cần người nghe hiểu: Nhìn ảnh giữa để hiểu đường khoanh tạo ra thông tin gì. Chỗ màu đen bên ngoài đã bị che. Nới biên cho mô hình thấy thêm một dải mô xung quanh trong kênh này.

Lời dẫn và cách giải thích:

- Bên trái là ảnh xám đã cắt, ở giữa là phần nằm trong đường khoanh, bên phải là mặt nạ. Cả ba hình đều xuất phát từ một ảnh.
- Hãy hình dung mặt nạ như một khuôn cắt. Khi nới khuôn, ảnh ở giữa có thêm các điểm ảnh sát mép. Ảnh xám bên trái vẫn y nguyên.
- Nhóm kế thừa cách tạo ba kênh, sau đó thay đổi phần mặt nạ để đo ảnh hưởng lên kết quả cuối.
- Cách dẫn giải: Nhìn ảnh giữa để hiểu đường khoanh tạo ra thông tin gì. Chỗ màu đen bên ngoài đã bị che. Nới biên cho mô hình thấy thêm một dải mô xung quanh trong kênh này.
- Nếu được hỏi “Nhóm có chỉnh độ sáng cho ảnh sau giãn không?”: Không. Trong phép so sánh này cùng một điểm ảnh trên kênh xám giữ giá trị cũ. Điều thay đổi là nó có thuộc vùng khoanh hay không.

Nguồn đối chiếu:
- Gómez-Flores W., Gregorio-Calas M. J., Pereira W. C. A. BUS-BRA. Medical Physics, 2024. https://doi.org/10.1002/mp.16812
- Ba kênh được đọc trực tiếp từ dữ liệu đầu vào đã lưu, work/author_preprocessing_224/dataset/bus_0530-r.png. Quy trình đối chiếu tại dilate2_all/prepare.py và PROTOCOL.md.

## Slide 8. II. Khoanh lệch và giãn đều khác nhau ra sao?

Điều cần người nghe hiểu: Hãy chỉ màu cam và xanh ở hình giữa rồi sang hình phải chỉ có màu xanh viền ngoài. Người nghe sẽ phân biệt được phép thử độ ổn định với biện pháp can thiệp.

Lời dẫn và cách giải thích:

- Em xin chỉ vào hình giữa. Có chỗ đường khoanh đi ra ngoài, có chỗ đi vào trong. Nhóm mô phỏng như vậy để kiểm tra độ ổn định.
- Ở hình bên phải, đường khoanh nới ra toàn bộ quanh mép. Đây là can thiệp mà nhóm muốn thử. Hai hình đều so với hình bên trái.
- Mỗi ảnh chỉ có một mặt nạ gốc. Các biến thể là mô phỏng do nhóm tạo ra, chưa phải dữ liệu hai bác sĩ khoanh độc lập.
- Cách dẫn giải: Hãy chỉ màu cam và xanh ở hình giữa rồi sang hình phải chỉ có màu xanh viền ngoài. Người nghe sẽ phân biệt được phép thử độ ổn định với biện pháp can thiệp.
- Phân biệt một thử nghiệm gây nhiễu để đo độ ổn định với một can thiệp có chủ đích. Cả hai bắt đầu từ mặt nạ gốc nhưng không phải hai bước nối tiếp trong hình minh họa.
- Thử khoanh lệch tính lại điểm hai nhánh. Can thiệp giãn chọn lọc chỉ cập nhật đầu vào nhánh R50, giữ điểm R18 cố định. Vì thế không dùng một cặp hình để kết luận hai thao tác có hiệu quả giống nhau.
- Các kết quả toàn bộ mẫu sẽ được trình bày ngay sau phần định nghĩa cách đo. Hình ba đường khoanh của ca 0461 chuyển sang phụ lục, kèm số điểm và kết luận thực tế.
- Hình giữa và phải cùng bắt đầu từ đường gốc; không phải giãn tiếp hình giữa.
- Các điểm là của một ảnh 0461-r, không phải trung bình cả người 0461. Người này có hai ảnh, điểm theo người gốc khoảng 0,2774 và sau giãn khoảng 0,4731, vẫn dưới 0,5.
- Đây là ví dụ minh họa cơ chế, không dùng để chứng minh hiệu quả. Việc thay điểm giữa hai phép thử còn khác ở nhánh tính lại, nên không quy toàn bộ chênh lệch cho hình dạng đường biên.
- Số cụ thể trên ảnh 0461-r: điểm ghép gốc 0,1141; lệch cục bộ 2 pixel là 0,1313; giãn đều 2 pixel là 0,3532. Cả ba đều dưới 0,5. Ảnh này chỉ giúp thấy thao tác, không phải ví dụ được sửa thành đúng.
- Lời chuyển: “Hình này giải thích cách làm. Muốn biết có hữu ích không, chúng em phải kiểm tra trên toàn bộ 1.064 người; kết quả đó trình bày ở các slide sau.” Nếu không cần giải thích hình học, có thể lướt slide này trong khoảng 15 giây.
- Nếu được hỏi “Có phải làm hình giữa trước rồi giãn tiếp thành hình bên phải?”: Trong hình minh họa, cả hai đều tính từ mặt nạ gốc. Trong thử nghiệm độ ổn định, nhóm còn so trước và sau giãn trên từng đường đầu vào bị lệch.

Nguồn đối chiếu:
- Gómez-Flores W., Gregorio-Calas M. J., Pereira W. C. A. BUS-BRA. Medical Physics, 2024. https://doi.org/10.1002/mp.16812
- Ảnh bus_0461-r. Từ selective/contours/masks.py, local2_1 và phép giãn đĩa bán kính 2 pixel của dilate2_all. Màu hiển thị biểu diễn chênh lệch hai mặt nạ.
- Nhóm 5, selective/view_check.csv. So score_original, score_all và score_shape_edge_agree với nhãn thật ở ngưỡng > 0,5.
- Độ chính xác trước và sau lần lượt là 952/1.064 và 956/1.064. Độ nhạy 292/342 và 295/342. Độ đặc hiệu 660/722 và 661/722.
- Ca 0461-r: local2_1; original R18/R50 0,21309796/0,01501103; local 0,17628967/0,08621609; dilate2 R50 0,49321842, R18 cố định.

## Slide 9. II. Cách đo độ dao động và so sánh lỗi

Điều cần người nghe hiểu: Có hai tầng. Tầng một lấy tám điểm của một người để ra V. Tầng hai lấy 1.064 giá trị V để tìm trung vị và Q1–Q3. Q1 là mốc 25%, Q3 là mốc 75%. Khoảng Q1–Q3 chứa nửa giữa của mẫu. Độ rộng khoảng tứ phân vị bằng Q3 trừ Q1.

Lời dẫn và cách giải thích:

- Ở từng người, nhóm sắp xếp tám điểm từ thấp đến cao. Phân vị 10 ở gần đầu thấp, phân vị 90 ở gần đầu cao. Lấy hiệu hai mốc cho biết điểm dao động rộng hay hẹp.
- Mỗi người có một giá trị V. Sau đó nhóm tính trung vị và hai tứ phân vị của 1.064 giá trị V. Đây là hai bước tính khác nhau.
- Để so hiệu quả giãn, nhóm đối chiếu từng người với chính họ. McNemar xét các trường hợp đổi đúng sai. Bootstrap lấy mẫu lại theo người để ước lượng khoảng dao động của chênh lệch lỗi trong mô phỏng.
- Cách dẫn giải: Có hai tầng. Tầng một lấy tám điểm của một người để ra V. Tầng hai lấy 1.064 giá trị V để tìm trung vị và Q1–Q3. Q1 là mốc 25%, Q3 là mốc 75%. Khoảng Q1–Q3 chứa nửa giữa của mẫu. Độ rộng khoảng tứ phân vị bằng Q3 trừ Q1.
- Ví dụ 8 người có V là 1, 2, 3, 4, 5, 6, 7, 20 thì trung vị là (4+5)/2=4,5. Trung vị ít bị giá trị 20 kéo lệch hơn trung bình. Các phân vị trong tính toán dùng cùng một quy ước nội suy.
- V là độ rộng dao động của điểm mô hình. Nhân 100 chỉ đổi thang trình bày; không khẳng định xác suất bệnh thực tế dao động tương ứng.
- Cách hiểu tứ phân vị: xếp các giá trị theo thứ tự. Q1 ở mốc 25%, trung vị ở mốc 50%, Q3 ở mốc 75%. Khoảng Q1–Q3 chứa nửa giữa của mẫu; IQR là Q3 trừ Q1. Không nhầm khoảng tứ phân vị với khoảng tin cậy.
- Nếu được hỏi “Tại sao không coi tám lần khoanh là tám bệnh nhân?”: Tám lần đều xuất phát từ cùng một người nên chúng liên quan với nhau. Đếm riêng sẽ làm số người có vẻ lớn hơn thực tế.

Nguồn đối chiếu:
- Nhóm 5, score_variation/variation.py, dispersion và describe. Bootstrap phân tầng theo nhãn và phần kiểm tra, contours/results.py, boot_weights.
- Fagerland, Lydersen và Laake (2013), DOI 10.1186/1471-2288-13-91.

## Slide 10. III. Đường khoanh lệch làm điểm dao động

Điều cần người nghe hiểu: Bộ 1 và bộ 2 là hai bộ đường mô phỏng khác nhau trên cùng những người này. 39 và 61 là số người có cả điểm trên 0,5 lẫn điểm không quá 0,5 trong tám lần. Không cộng số ở hai cột vì một người có thể xuất hiện ở cả hai.

Lời dẫn và cách giải thích:

- Hãy nhìn hai cột màu xanh. Khi lệch tối đa một pixel, 39 người có lúc nhận nhãn lành, có lúc nhận nhãn ác. Khi lệch tối đa hai pixel, con số tăng lên 61. Ở bộ mô phỏng thứ hai, xu hướng tương tự.
- Bảng bên phải cho thấy mức dao động trung vị tăng từ 2,49 lên 3,44 điểm phần trăm. Ở mức một pixel, nửa giữa của mẫu có độ dao động từ 0,68 đến 6,05 điểm phần trăm.
- Có 61 người đổi nhãn qua các lần khoanh. Không thể từ đó kết luận rằng mô hình sai thêm 61 ca.
- Cách dẫn giải: Bộ 1 và bộ 2 là hai bộ đường mô phỏng khác nhau trên cùng những người này. 39 và 61 là số người có cả điểm trên 0,5 lẫn điểm không quá 0,5 trong tám lần. Không cộng số ở hai cột vì một người có thể xuất hiện ở cả hai.
- Nếu được hỏi “Khi tăng mức lệch, có đúng 22 người mới đổi nhãn không?”: Chỉ kết luận số đếm tăng 22. Muốn biết những ai mới đổi nhãn phải đối chiếu mã người ở hai mức lệch.

Nguồn đối chiếu:
- Nhóm 5, score_variation/variation_summary.csv. Chọn group = all, hai bộ series 1 và 2, radius 1 và 2. Biểu đồ dùng both_sides. Bảng dùng phân vị 25, 50 và 75 của V nhân 100.

## Slide 11. III. Khi nào nhóm giãn đường khoanh?

Điều cần người nghe hiểu: Ba số cuối là số còn lại sau từng điều kiện, không cộng lại. Hình dạng và độ sáng đo trên ảnh. Điều kiện thứ ba dùng kết quả của mô hình nên đây là một quy trình kết hợp, không phải tiền xử lý thuần túy.

Lời dẫn và cách giải thích:

- Trong 1.064 người, 533 người qua điều kiện hình dạng, 326 người qua thêm điều kiện mức xám và 299 người qua cả ba. Nhóm chỉ nới đường khoanh ở nhánh R50 cho 299 người này.
- Mức xám cho biết độ sáng tối của điểm ảnh. Nhóm so sánh hai dải hẹp sát biên, lấy trị tuyệt đối của hiệu hai trung vị. 13 là ngưỡng chênh xám. Còn 0,5 là ngưỡng để xếp lành hay ác.
- Ca 0530 có cả hai ảnh cùng dưới 0,5. Sau giãn, điểm trung bình qua mốc 0,5. Lần này mô hình nhận ra đúng ca ác.
- Cách dẫn giải: Ba số cuối là số còn lại sau từng điều kiện, không cộng lại. Hình dạng và độ sáng đo trên ảnh. Điều kiện thứ ba dùng kết quả của mô hình nên đây là một quy trình kết hợp, không phải tiền xử lý thuần túy.
- Chiều cao đo từ hàng trên cùng tới hàng dưới cùng có vùng trắng; chiều rộng tương tự theo cột. Không đo bằng mắt trên ảnh đã co giãn trong slide.
- Mỗi ảnh cho một tỷ lệ. Người có hai ảnh đóng góp trung bình hai tỷ lệ, không gộp chiều cao của ảnh này với chiều rộng ảnh kia.
- So với trung vị tham chiếu là một cách chia mẫu thành mức tương đối thấp và cao; không có nghĩa tỷ lệ phải lớn hơn 1. Chi tiết cách tính trung vị sẽ quay lại ở ví dụ quyết định cuối.
- Tưởng tượng một vành khăn mỏng ngay trong đường khoanh và một vành khăn ngay ngoài. Mỗi dải chứa nhiều pixel, nên lấy trung vị mức sáng của dải.
- Chênh nhỏ nghĩa là hai phía sát biên khá giống nhau về sáng tối. Đó là lý do nhóm khảo sát giãn ở những ca này; không chứng minh chúng chắc chắn ác.
- 31 và 34 chỉ là ví dụ phép tính, không phải số đo thực tế của ca 0508. Điểm cần phân biệt: đo tương phản ở biên không đồng nghĩa chỉnh tương phản ảnh.
- Mốc 13 được tính từ các phần tham chiếu và đều bằng 13 trong 5 phần. Tuy nhiên việc chọn đặc trưng và cách ghép điều kiện được hình thành sau khi xem lỗi, nên vẫn gọi là thăm dò.
- Sơ đồ tròn chỉ minh họa vị trí hai dải. Độ rộng và hình tròn không theo tỷ lệ ảnh thật. Mức xám vẫn lấy từ ảnh siêu âm gốc dưới hai dải, không lấy từ màu xanh và cam minh họa.
- Các số 533, 326 và 299 là số người còn lại sau khi lọc lần lượt, không phải ba nhóm độc lập để cộng lại. Sau cùng chọn 299 người, tương ứng 513 ảnh.
- Đồng thuận ở đây là các ảnh của cùng người cho cùng nhãn theo điểm ghép gốc. Nó khác với R18 và R50 có đồng ý với nhau hay không.
- Với mỗi phần kiểm tra, trung vị hình dạng và chênh xám lấy từ bốn phần tham chiếu còn lại. Việc không dùng nhãn để tính trung vị không loại bỏ được thiên lệch do đã xem lỗi khi thiết kế cả quy tắc.
- Đây là điều kiện VÀ: phải đạt cả hình dạng, chênh xám ở biên và sự đồng thuận giữa các ảnh của cùng người. Số 533→326→299 là số còn lại sau từng bước lọc, không cộng ba số lại. Có 299 người được chọn, tương ứng 513 ảnh.
- Nếu được hỏi “Tại sao chọn mốc 13?”: Ở mỗi phần trong năm phần kiểm tra, nhóm tính trung vị chênh xám của bốn phần kia. Cả năm lần đều ra 13. Đây là mốc của mẫu này, không phải chuẩn y khoa.

Nguồn đối chiếu:
- Nhóm 5, selective/view_check.csv, pass_height, pass_edge, agree, use_shape_edge_agree và case_id 530.
- Ngưỡng theo phần trong selective/audit/core.py và score_variation/cutoffs.csv. Nhóm xây dựng quy tắc sau khi xem các ca sai.
- Gómez-Flores W., Gregorio-Calas M. J., Pereira W. C. A. BUS-BRA. Medical Physics, 2024. https://doi.org/10.1002/mp.16812
- Nhóm 5, phân tích theo người trên BUS-BRA. BUS-BRA Images và Masks của bus_0508-l, bus_0508-r. view_check.csv, cutoffs.csv và original_disagreements.csv.

## Slide 12. III. Giãn chọn lọc giúp sửa đúng bốn ca

Điều cần người nghe hiểu: Đọc biểu đồ bên trái trước. Cột càng thấp thì số lỗi càng nhỏ. Cặp cột bên phải cho thấy giãn toàn bộ làm tăng báo nhầm. Chỉ sau đó mới chuyển sang bảng tỷ lệ.

Lời dẫn và cách giải thích:

- Nếu giãn cho tất cả, mô hình giảm một ca bỏ sót nhưng số báo nhầm tăng từ 62 lên 70. Điều này giải thích vì sao chúng em phải chọn ca để giãn.
- Khi giãn chọn lọc, số ca ác bị bỏ sót còn 47, số ca lành bị báo nhầm còn 61. Tổng lỗi giảm từ 112 xuống 108. Độ chính xác tăng khoảng 0,38 điểm phần trăm.
- Độ nhạy trả lời trong 342 ca ác, mô hình tìm đúng bao nhiêu. Độ đặc hiệu trả lời trong 722 ca lành, mô hình nhận đúng bao nhiêu.
- Cách dẫn giải: Đọc biểu đồ bên trái trước. Cột càng thấp thì số lỗi càng nhỏ. Cặp cột bên phải cho thấy giãn toàn bộ làm tăng báo nhầm. Chỉ sau đó mới chuyển sang bảng tỷ lệ.
- Đừng chỉ nhìn 50 xuống 49 rồi kết luận tốt hơn. Cần xem điều gì xảy ra với người lành: 62 lên 70.
- Số ròng che giấu hai hướng đổi: có ca được sửa và có ca đang đúng lại thành sai. Vì vậy nhóm chuyển sang tìm điều kiện giãn có chọn lọc.
- Nếu được hỏi “89,85% có đạt mục tiêu trên 90% không?”: Chưa đạt. Đây là kết quả thăm dò trên cùng dữ liệu. Chênh lệch 0,38 điểm phần trăm tương ứng bốn người trong mẫu.

Nguồn đối chiếu:
- Nhóm 5, selective/view_check.csv. So score_original, score_all và score_shape_edge_agree với nhãn thật ở ngưỡng > 0,5.
- Độ chính xác trước và sau lần lượt là 952/1.064 và 956/1.064. Độ nhạy 292/342 và 295/342. Độ đặc hiệu 660/722 và 661/722.

## Slide 13. III. Bốn ca sửa đúng đã đủ thuyết phục?

Điều cần người nghe hiểu: Nếu hai cách ngang nhau về hướng đổi, hãy hình dung tung đồng xu bốn lần. Có 16 chuỗi kết quả, trong đó hai chuỗi cùng một mặt cả bốn lần. 2 chia 16 bằng 0,125. Đây là cách hiểu phép kiểm định hai phía cho đúng bảng này.

Lời dẫn và cách giải thích:

- Hàng là kết quả trước giãn, cột là kết quả sau giãn. Có 952 người đúng cả hai lần và 108 người sai cả hai lần. Hai nhóm này không giúp phân biệt cách nào tốt hơn.
- Hai ô cần nhìn là 4 và 0. Nếu hai hướng thay đổi có cơ hội ngang nhau, trong bốn trường hợp thay đổi vẫn có thể xảy ra cả bốn cùng một hướng. Kiểm định chính xác hai phía cho p bằng 0,125.
- Vì p lớn hơn 0,05, chúng em chưa đủ bằng chứng kết luận quy tắc giảm lỗi một cách ổn định. Điều đó cũng không chứng minh hai cách hoàn toàn giống nhau.
- Cách dẫn giải: Nếu hai cách ngang nhau về hướng đổi, hãy hình dung tung đồng xu bốn lần. Có 16 chuỗi kết quả, trong đó hai chuỗi cùng một mặt cả bốn lần. 2 chia 16 bằng 0,125. Đây là cách hiểu phép kiểm định hai phía cho đúng bảng này.
- Trong bảng, 952 người vốn đúng vẫn đúng; 108 người vốn sai vẫn sai. McNemar chỉ dùng hai ô đổi trạng thái: sai→đúng là 4, đúng→sai là 0.
- Với chỉ 4 người thay đổi, phép kiểm định chính xác hai phía cho p=2×(1/2)^4=0,125. Đây là phép tính có điều kiện cho so sánh đang xét, không phải xác suất giả thuyết nghiên cứu sai. Do quy tắc đã được chọn sau nhiều thử nghiệm, p cũng không nên xem là kiểm định xác nhận độc lập.
- Nếu được hỏi “Có phải p = 0,125 nghĩa là khả năng phương pháp sai là 12,5%?”: Không. Giả sử hai hướng đổi có cơ hội bằng nhau và đã có đúng bốn cặp thay đổi, xác suất thấy chênh lệch ít nhất cực đoan như vậy theo hai hướng là 12,5%.

Nguồn đối chiếu:
- Nhóm 5, selective/view_details.json, edge_hw_agree và selective/view_check.csv. Với 4 cặp bất đồng, xác suất hai phía là 2 × (1/2)⁴ = 0,125.
- Fagerland M. W., Lydersen S., Laake P. (2013). https://doi.org/10.1186/1471-2288-13-91

## Slide 14. IV. Giãn chọn lọc còn hiệu quả khi khoanh lệch?

Điều cần người nghe hiểu: Đọc hàng trên. Bỏ sót giảm trung bình 2,15 ca mỗi lượt. Khoảng ước lượng từ −4,50 đến −0,35 hoàn toàn dưới 0. Báo nhầm giảm trung bình một ca nhưng khoảng còn chạm tới +0,40, nên không thể cam kết không tăng. Mỗi lượt dùng lại cùng 1.064 người.

Lời dẫn và cách giải thích:

- Nhóm thử hai mức lệch, mỗi mức 20 lượt. Trong mỗi lượt, hai cách đều bắt đầu từ cùng đường khoanh bị lệch. Nhóm đếm số lượt giảm bỏ sót mà tổng báo nhầm không tăng.
- Khi lệch một pixel, nhóm đạt cả hai mục tiêu ở 17 trên 20 lượt. Khi lệch hai pixel, con số còn 13 trên 20. Số bỏ sót giảm trung bình ở cả hai mức.
- Khoảng 95% của báo nhầm có cả số âm và dương. Vì thế nhóm chưa thể cam kết rằng báo nhầm sẽ không tăng. Các lần này vẫn là cùng những người trong mẫu cũ.
- Có 47 ca ác vẫn bị bỏ sót trên đường khoanh gốc. Với từng ca này, cả điểm trước và sau giãn đều dưới 0,5. Do đó nhóm quay lại xem hai mạng có đồng ý với nhau không.
- Cách dẫn giải: Đọc hàng trên. Bỏ sót giảm trung bình 2,15 ca mỗi lượt. Khoảng ước lượng từ −4,50 đến −0,35 hoàn toàn dưới 0. Báo nhầm giảm trung bình một ca nhưng khoảng còn chạm tới +0,40, nên không thể cam kết không tăng. Mỗi lượt dùng lại cùng 1.064 người.
- Nếu được hỏi “Tại sao trang trước p > 0,05 mà trang này có khoảng hoàn toàn dưới 0?”: Trang 13 hỏi về tổng số lỗi trên đường gốc. Trang 14 hỏi riêng từng loại lỗi khi đầu vào bị mô phỏng lệch, rồi lấy trung bình theo người. Chúng đo hai đại lượng khác nhau. Các khoảng chỉ phản ánh biến thiên trong mẫu và điều kiện đã giữ cố định.

Nguồn đối chiếu:
- Nhóm 5, phân tích gộp bổ sung từ contours/scenarios.csv, contours/uncertainty/trials.csv và score_variation/trials.csv. So quy tắc chênh xám ≤ 13 với không giãn, 8 + 8 + 4 lượt ở mỗi biên độ.
- Khoảng bootstrap phân vị 95%, phân tầng theo nhãn và phần kiểm tra. Gộp theo người trước khi lấy mẫu lại. Efron (1979), https://doi.org/10.1214/aos/1176344552.

## Slide 15. V. Hai mạng bất đồng ở 87 người

Điều cần người nghe hiểu: Bảng chỉ gồm 87 người có hai mạng cho kết luận trái nhau. Trong 51 người được xếp lành, có 16 ca ác bị bỏ sót và 35 ca lành được xếp đúng.

Lời dẫn và cách giải thích:

- Bảng chỉ gồm 87 người có hai mạng cho kết luận trái nhau. Trong 51 người được xếp lành, có 16 ca ác bị bỏ sót và 35 ca lành được xếp đúng.
- Nếu chuyển cả 51 người sang nhóm ác, chúng em sẽ làm sai cả 35 ca lành. Vì thế, nhóm thử dùng độ chênh tuyệt đối giữa hai điểm kết hợp với hình dạng tổn thương.
- D đo khoảng cách giữa hai điểm. D bằng 0,8 không có nghĩa là xác suất ác tính bằng 80%.

Nguồn đối chiếu:
- Gómez-Flores W., Gregorio-Calas M. J., Pereira W. C. A. BUS-BRA. Medical Physics, 2024. https://doi.org/10.1002/mp.16812
- Nhóm 5, phân tích theo người trên BUS-BRA. disagreement/original_disagreements.csv và view_check.csv.

## Slide 16. V. Ca 0508 thỏa cả hai điều kiện

Điều cần người nghe hiểu: Chúng em đo chiều cao và chiều rộng của hình chữ nhật ôm sát vùng trắng. Mỗi ảnh cho một tỷ lệ. Người có hai ảnh được lấy trung bình hai tỷ lệ nên mỗi người chỉ đóng góp một giá trị.

Lời dẫn và cách giải thích:

- Chúng em đo chiều cao và chiều rộng của hình chữ nhật ôm sát vùng trắng. Mỗi ảnh cho một tỷ lệ. Người có hai ảnh được lấy trung bình hai tỷ lệ nên mỗi người chỉ đóng góp một giá trị.
- Với ca 0508 ở phần 2, chúng em loại phần 2 khỏi tập tham chiếu. Bốn phần còn lại có 851 người, giá trị giữa ở vị trí (851 + 1)/2 = 426. Nếu số người chẵn, lấy trung bình hai giá trị giữa. Năm trung vị nằm trong khoảng 0,612 đến 0,632.
- Độ chênh lấy từ điểm trước khi giãn. Sau giãn, chỉ xem xét các ca còn xếp lành. Quy tắc này đổi nhãn cuối và giữ nguyên trọng số hai mạng.
- Trình bày lần lượt hai điểm trước giãn. R18 nghiêng mạnh về ác, R50 nghiêng mạnh về lành. Độ bất đồng lấy trị tuyệt đối, nên không có số âm.
- Trung bình trước giãn khoảng 0,4225; sau giãn khoảng 0,4279, làm tròn là 0,428. Việc giãn chưa làm điểm vượt 0,5.
- Nhóm không tự động tin nhánh có điểm cao hơn. Quy tắc bổ sung chỉ xét người vẫn bị xếp lành sau giãn, hai nhánh ban đầu khác nhãn, D ít nhất 0,8 và hình dạng đạt điều kiện.
- Slide sau giải thích điều kiện thứ hai và nguồn của trung vị, sau đó mới kết luận về ca 0508.
- Với số người lẻ, lấy đúng giá trị ở vị trí giữa. Với số người chẵn, lấy trung bình hai giá trị giữa. Mỗi người góp một tỷ lệ, tránh người có hai ảnh được tính hai lần.
- Trung vị tham chiếu là của toàn bộ người ở bốn phần, không chỉ riêng ca ác. Đây không phải chiều cao/rộng trung bình của khối u ác, cũng không phải ngưỡng bệnh lý do bác sĩ quy định.
- 0,711 lớn hơn 0,632 nhưng nhỏ hơn 1. Ta chỉ nói tổn thương tương đối cao so với tập tham chiếu, không nói nó cao hơn rộng.
- Quy tắc cuối sửa nhãn chứ không tạo xác suất mới. Không vẽ lại điểm 0,428 thành trên 0,5 để minh họa.
- Trình bày điều kiện trước khi nêu đáp án: sau giãn vẫn dự đoán lành; R18 và R50 trước giãn khác nhãn; D≥0,8; tỷ lệ H/W đạt trung vị. Sau đó mới đối chiếu nhãn gốc để biết sửa đúng. Không dùng nhãn ác của 0508 làm điều kiện lựa chọn ca.

Nguồn đối chiếu:
- Gómez-Flores W., Gregorio-Calas M. J., Pereira W. C. A. BUS-BRA. Medical Physics, 2024. https://doi.org/10.1002/mp.16812
- Nhóm 5, phân tích theo người trên BUS-BRA. BUS-BRA Images và Masks của bus_0508-l, bus_0508-r. view_check.csv, cutoffs.csv và original_disagreements.csv.

## Slide 17. V. Vì sao nhóm thử ngưỡng chênh 0,80?

Điều cần người nghe hiểu: Chúng em giữ nguyên mốc phân loại 0,5. Mốc 0,80 chỉ áp dụng cho độ chênh giữa hai mạng. Nhóm chọn mốc này sau khi xem kết quả thực nghiệm, vì ưu tiên không tăng báo nhầm trong các lượt đã thử.

Lời dẫn và cách giải thích:

- Chúng em giữ nguyên mốc phân loại 0,5. Mốc 0,80 chỉ áp dụng cho độ chênh giữa hai mạng. Nhóm chọn mốc này sau khi xem kết quả thực nghiệm, vì ưu tiên không tăng báo nhầm trong các lượt đã thử.
- Ở ngưỡng 0,75 có thêm bốn lượt tăng báo nhầm. Ở 0,85 không sửa thêm ca nào trên đường gốc. Nhóm chưa chứng minh được 0,80 tối ưu.
- Nhóm đã xem lỗi của ca 0792 trước khi bổ sung điều kiện hình dạng. Vì thế 40 lượt mô phỏng là phép kiểm tra độ nhạy của quy tắc trên mẫu cũ. Ở mốc 0,80 có 14/20 lượt đạt mục tiêu khi lệch 1 pixel và 16/20 lượt khi lệch 2 pixel.
- Nếu thầy hỏi “0,8 từ đâu?”, trả lời: nhóm khảo sát lỗi, thử một số mức và hình thành quy tắc này. Không gán cho nó căn cứ thống kê có trước mà nhóm không thực sự dùng.
- Dùng trung vị giúp có mốc tương đối theo tập tham chiếu và ít chịu ảnh hưởng của ngoại lệ. Nhưng tính trung vị không dùng nhãn không làm cả quá trình chọn quy tắc trở thành độc lập với kết quả.
- Vì nhận ra hạn chế này, nhóm thực hiện thêm một quy trình chọn ngưỡng đã khóa trước. Kết quả ở slide tiếp theo cho biết nó có giải quyết được mục tiêu hay không.
- CNN giữ nguyên. Trong từng phần kiểm tra gốc của CNN, nhóm lại chia 5 phần ngoài. Ở mỗi lượt, giữ lại một phần; dữ liệu còn lại dùng kiểm tra 4 phần trong để chọn ngưỡng. Như vậy người dùng đánh giá ngưỡng không tham gia chọn ngưỡng của chính lượt đó.
- 24 lựa chọn gồm 8 mức D từ 0,5 đến 0,95 và 3 phân vị hình dạng 25%, 50%, 75%. Chọn mức giảm bỏ sót nhiều nhất mà không tăng báo nhầm trên các phần trong; nếu không cải thiện thì giữ quy tắc cũ.
- Kết quả 45/64 so với 45/61 không đạt mục tiêu. Ba báo nhầm mới là 0707, 0954 và 1020.
- Phép thử này làm quá trình chọn ngưỡng rõ ràng hơn, nhưng không biến dữ liệu đã xem trong lịch sử thành bộ kiểm tra hoàn toàn mới. Nó không chứng minh quy tắc cũ tối ưu.
- Bảng này chỉ mô tả các phép thử thăm dò đã làm. Chọn mức thể hiện tốt nhất trên cùng các người đã xem không phải là bằng chứng độc lập rằng mức đó tối ưu.
- Không dùng 40 lượt lặp như 40 bộ dữ liệu mới. Mọi lượt vẫn xuất phát từ cùng 1.064 người. Vì vậy bảng này đặt ở phụ lục, không thay cho quy trình chọn ngưỡng khóa trước.
- Phép thử chọn ngưỡng lồng nhau đã khóa quy trình trước: 24 lựa chọn, 25 lượt ngoài, bên trong chọn bằng 4 phần; 19/25 lượt không tìm được lựa chọn tốt hơn nên giữ quy tắc cũ. Kết quả cũ 45 bỏ sót/61 báo nhầm; chọn lồng nhau 45/64. Vì không giảm thêm bỏ sót và tăng 3 báo nhầm, chưa thay quy tắc. Không biến kết quả này thành bằng chứng ngưỡng 0,8 tối ưu.

Nguồn đối chiếu:
- Gómez-Flores W., Gregorio-Calas M. J., Pereira W. C. A. BUS-BRA. Medical Physics, 2024. https://doi.org/10.1002/mp.16812
- Nhóm 5, phân tích theo người trên BUS-BRA. disagreement/robustness.csv, changes.csv và comparisons.csv. Các dòng selective, gap75_shape, gap80_shape, gap85_shape và gap80.
- outputs/nested_thresholds_20261217/PROTOCOL.md; KET_QUA.md
- outputs/nested_thresholds_20261217/PROTOCOL.md; LOCK.json; thresholds.csv; summary.csv; paired.json; verified.json

## Slide 18. V. Quy tắc mới phát hiện thêm hai ca ác

Điều cần người nghe hiểu: Từ 50 ca ác bị bỏ sót, giãn chọn lọc đưa số này xuống 47. Bước xử lý bất đồng đưa số còn lại xuống 45. Tổng số báo nhầm giảm từ 62 xuống 61 nhờ giãn và giữ nguyên sau bước mới.

Lời dẫn và cách giải thích:

- Từ 50 ca ác bị bỏ sót, giãn chọn lọc đưa số này xuống 47. Bước xử lý bất đồng đưa số còn lại xuống 45. Tổng số báo nhầm giảm từ 62 xuống 61 nhờ giãn và giữ nguyên sau bước mới.
- Ca 0530 đã được sửa ở bước giãn nên không được tính thêm lần nữa. Hai ca mới là 0508 và 0766, đều ở phần 2. Mức tăng so với sau giãn là 2 trên 1.064 người, tương ứng khoảng 0,19 điểm phần trăm.
- Các tỷ lệ là kết quả thăm dò trên những người đã dùng để chọn quy tắc.
- Đọc kết quả theo chuỗi: ban đầu 50 FN/62 FP; giãn chọn lọc 47/61; thêm quy tắc bất đồng 45/61. Tổng cộng sửa đúng 5 người ác và 1 người lành. Mức tăng chính xác là 6/1.064×100≈0,56 điểm phần trăm, tính trước khi làm tròn tỷ lệ.

Nguồn đối chiếu:
- Gómez-Flores W., Gregorio-Calas M. J., Pereira W. C. A. BUS-BRA. Medical Physics, 2024. https://doi.org/10.1002/mp.16812
- Nhóm 5, phân tích theo người trên BUS-BRA. view_check.csv, disagreement/comparisons.csv và changes.csv. Đường khoanh gốc, quy tắc gap80_shape.

## Slide 19. V. Độ nhạy và độ đặc hiệu sau cải tiến

Điều cần người nghe hiểu: Khi nói đến độ nhạy, em chỉ nhìn hàng ác tính. Tử số là số ca ác phát hiện đúng và mẫu số là tất cả ca ác. Độ đặc hiệu cũng tính như vậy trên hàng lành tính.

Lời dẫn và cách giải thích:

- Khi nói đến độ nhạy, em chỉ nhìn hàng ác tính. Tử số là số ca ác phát hiện đúng và mẫu số là tất cả ca ác. Độ đặc hiệu cũng tính như vậy trên hàng lành tính.
- So với sau giãn, độ nhạy tăng từ 86,26% lên 86,84%. Độ đặc hiệu giữ nguyên 91,55%. Dù độ chính xác chung vượt 90% trên mẫu này, 45 trong 342 ca ác vẫn bị bỏ sót.
- FN là người thực tế ác nhưng bị dự đoán lành. FP là người thực tế lành nhưng bị dự đoán ác. Độ nhạy chỉ xét nhóm ác, độ đặc hiệu chỉ xét nhóm lành. Accuracy xét cả hai nhóm nên có thể che khuất mức bỏ sót còn cao.

Nguồn đối chiếu:
- Gómez-Flores W., Gregorio-Calas M. J., Pereira W. C. A. BUS-BRA. Medical Physics, 2024. https://doi.org/10.1002/mp.16812
- Nhóm 5, phân tích theo người trên BUS-BRA. disagreement/comparisons.csv. FDA, Statistical Guidance on Reporting Results from Studies Evaluating Diagnostic Tests. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda

## Slide 20. VI. Kết luận và giới hạn của nghiên cứu

Điều cần người nghe hiểu: Nhóm phát hiện một hạn chế của phép lấy trung bình. Khi hai mạng cho điểm rất xa nhau, hình dạng vùng khoanh có thể bổ sung thông tin cho quyết định cuối.

Lời dẫn và cách giải thích:

- Nhóm phát hiện một hạn chế của phép lấy trung bình. Khi hai mạng cho điểm rất xa nhau, hình dạng vùng khoanh có thể bổ sung thông tin cho quyết định cuối.
- Đối chiếu với giãn chọn lọc, chỉ hai người đổi từ sai sang đúng và không ai đổi ngược lại. Kiểm định McNemar chính xác hai phía cho p bằng 0,50. Đó là so sánh riêng cho bước mới, khác với p bằng 0,125 ở bước giãn.
- Vì nhóm đã thử nhiều ngưỡng sau khi xem nhãn, chúng em xem kết quả này là một giả thuyết cần kiểm chứng. Nhóm chưa thể đảm bảo rằng số báo nhầm sẽ không tăng ở người mới.
- Thông điệp của môn thống kê là từ một hiện tượng của mô hình, nhóm xác định đơn vị phân tích, đo biến động, dùng so sánh theo cặp và báo cáo độ bất định.
- 6 người là 3 ác và 1 lành do giãn, cộng 2 ác do quy tắc bất đồng. Không nói mọi ca đều được cải thiện, vì còn 45 ca ác bị bỏ sót và 61 ca lành bị báo nhầm.
- McNemar cho bước giãn p=0,125; bước thêm bất đồng có 2 ca sai thành đúng, 0 ca ngược lại, p=0,50. Sau nhiều phép thử, không lấy một p thuận lợi làm bằng chứng xác nhận.
- Nếu hỏi đã cải thiện mô hình chưa: đã cải thiện quyết định cuối trên mẫu khảo sát, không thay trọng số CNN ở vòng chính và chưa chứng minh khả năng áp dụng sang người mới.
- Mức tăng chính xác = (958−952)/1.064 × 100 = 0,5639 điểm phần trăm, làm tròn là 0,56. Không lấy hai tỷ lệ đã làm tròn 90,04 và 89,47 để tính mức tăng chính xác.

Nguồn đối chiếu:
- Gómez-Flores W., Gregorio-Calas M. J., Pereira W. C. A. BUS-BRA. Medical Physics, 2024. https://doi.org/10.1002/mp.16812
- Nhóm 5, phân tích theo người trên BUS-BRA. disagreement/changes.csv, comparisons.csv, robustness.csv. McNemar chính xác hai phía theo Fagerland và cộng sự, 2013, DOI 10.1186/1471-2288-13-91.
- outputs/nested_thresholds_20261217/KET_QUA.md

## Slide 21. Tài liệu tham khảo

Điều cần người nghe hiểu: Không cần đọc hết tên tác giả. Phân biệt rõ tài nguyên kế thừa và phần nhóm thực hiện. Trước khi mời câu hỏi, có thể nhắc lại con số bốn ca sửa đúng cùng giới hạn của nghiên cứu.

Lời dẫn và cách giải thích:

- Bộ ảnh và mặt nạ đến từ BUS-BRA. Nhóm dựa trên kiến trúc ResNet và các phương pháp thống kê đã công bố để thực hiện phép so sánh theo người.
- Các kết quả về giãn đường khoanh và xử lý bất đồng là phân tích thăm dò của nhóm. Chúng em xin cảm ơn thầy cô và các bạn đã lắng nghe.
- Cách dẫn giải: Không cần đọc hết tên tác giả. Phân biệt rõ tài nguyên kế thừa và phần nhóm thực hiện. Trước khi mời câu hỏi, có thể nhắc lại con số bốn ca sửa đúng cùng giới hạn của nghiên cứu.
- Nếu được hỏi “Phần đóng góp của nhóm nằm ở đâu?”: Nhóm kết hợp điểm hai nhánh, tạo các biến thể đường khoanh, đề xuất quy tắc chọn người để giãn và đo hiệu quả ghép cặp theo người. Nhóm kế thừa BUS-BRA, mặt nạ, kiến trúc ResNet và quy trình ảnh đầu vào.

Nguồn đối chiếu:
- Gómez-Flores W., Gregorio-Calas M. J., Pereira W. C. A. BUS-BRA. Medical Physics, 2024. https://doi.org/10.1002/mp.16812
- He và cộng sự (2016). https://www.cv-foundation.org/openaccess/content_cvpr_2016/html/He_Deep_Residual_Learning_CVPR_2016_paper.html
- Fagerland và cộng sự (2013). The McNemar test for binary matched-pairs data: mid-p and asymptotic are better than exact conditional. https://doi.org/10.1186/1471-2288-13-91
- Efron (1979). https://doi.org/10.1214/aos/1176344552
