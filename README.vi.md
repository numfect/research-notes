# NUMFECT | Thị trường đã phản ánh điều gì vào giá?

[English](README.md) · [Polski](README.pl.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-br.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · **Tiếng Việt** · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

**Đứng ngoài thị trường cũng là một lựa chọn.**

NUMFECT là nguyên mẫu dùng để kiểm tra các quyết định giao dịch mà không phải mạo hiểm tiền thật. Hướng dẫn công khai này giải thích những gì chúng tôi theo dõi trên thị trường tiền mã hóa, ngoại hối và các thị trường ít được chú ý hơn, những gì chúng tôi xem là bằng chứng, và lý do vì sao luôn so sánh việc mở vị thế với việc đứng ngoài. Mọi ví dụ bằng số dưới đây đều là giả định. Tài liệu không chứa mã nguồn, quy tắc khớp lệnh hay kết quả kiểm thử nội bộ.

**Thời gian đọc: khoảng 30 phút, bao gồm ví dụ và bài tập ngắn.**

### Mục lục

1. [Chúng tôi đang xây dựng gì và đã tiến đến đâu](#chapter-01)
2. [Chúng tôi theo dõi những gì](#chapter-02)
3. [Lúc ra quyết định đã biết những gì?](#chapter-03)
4. [Một thị trường có đi trước thị trường khác không?](#chapter-04)
5. [Sau chi phí còn lại gì?](#chapter-05)
6. [Khi nào nên đứng ngoài?](#chapter-06)
7. [Phân biệt kết quả thú vị và bằng chứng](#chapter-07)
8. [Ba tình huống nghiên cứu công khai](#chapter-08)
9. [Bạn sẽ thấy gì trong báo cáo của chúng tôi](#chapter-09)
10. [Thuật ngữ và nguồn](#chapter-10)

<a name="chapter-01"></a>

## 1. Chúng tôi đang xây dựng gì và đã tiến đến đâu

![Hình minh họa 1: Chúng tôi đang xây dựng gì và đã tiến đến đâu](figure-01-prototype.svg)

*Hình minh họa 1. Chúng tôi đang xây dựng gì và đã tiến đến đâu.*

Hãy tưởng tượng bạn mở biểu đồ vào buổi tối. Bạn thấy giá đã giảm ở đâu, bật lên ở đâu và chỗ nào “chỉ cần mua là được”. Đó là mô tả đúng về biểu đồ, nhưng không phải về quyết định lúc đó. Vào buổi sáng, bạn chưa biết chuyện gì sẽ xảy ra. Khi bạn thấy biến động, thị trường có thể đã phản ánh phần lớn thông tin vào giá. Mức giá trên màn hình có thể tốt hơn mức giá bạn thực sự mua được. Và ngay cả nếu đã vào lệnh, bạn cũng không biết chắc nên chờ hay thoát.

NUMFECT được xây dựng để giúp chúng ta quay lại thời điểm đó. Chúng tôi muốn thấy lúc ấy có những thông tin nào, chúng ủng hộ quyết định nào, điều gì có thể ngăn việc thực hiện và sau chi phí thì còn lại gì. Người dùng phải phân biệt được “hệ thống phát hiện một khả năng”, “trình mô phỏng đã mở vị thế” và “vị thế đó có lãi”. Ba câu này rất dễ bị đánh đồng.

Hiện tại, chúng tôi bắt đầu với tiền mã hóa ở chế độ **giao dịch mô phỏng** (PAPER), tức là dùng vốn ảo. Nguyên mẫu đã chạy hết một chu trình mua, bán và hạch toán phí trong điều kiện kiểm soát. Trong một phép thử riêng, nó không mở vị thế ở những thị trường mà phiên bản đó chưa hỗ trợ. Đây là hai kết quả kỹ thuật khác nhau: hạch toán đúng và từ chối giao dịch đúng. Cả hai đều chưa chứng minh chiến lược có lãi. Hướng dẫn này không cung cấp giao dịch thật, không công bố tín hiệu và không hứa hẹn lợi nhuận.

Sản phẩm về sau phải hữu ích ngay cả khi chiến lược thất bại. Nếu câu trả lời là “nhìn trên biểu đồ thì đẹp, nhưng sau chi phí quy tắc này thua”, phép thử vẫn hoàn thành nhiệm vụ. Nó cho phép loại bỏ một ý tưởng mà không mất tiền thật. Vì vậy, chúng tôi không muốn đo tiến độ chỉ bằng số lượng chỉ báo, tính năng tự động hóa hoặc giao dịch mới.

Chúng tôi phân biệt ba việc: **quan sát** mô tả điều đã xảy ra; **kiểm thử** xem xét một cách giải thích; **kết luận** nêu rõ phép thử thực sự giải quyết được gì. Một câu chuyện hay không thể thay phép thử, và phép thử kỹ thuật thành công cũng không thể thay cho lợi thế giao dịch. Sổ tay này nói về câu hỏi và tiêu chuẩn bằng chứng. Logic khớp lệnh, tham số và tài liệu nghiên cứu độc quyền vẫn được giữ kín.

<a name="chapter-02"></a>

## 2. Chúng tôi theo dõi những gì

![Hình minh họa 2: Chúng tôi theo dõi những gì](figure-02-markets.svg)

*Hình minh họa 2. Chúng tôi theo dõi những gì.*

| Lĩnh vực | Điều chúng tôi muốn hiểu | Vai trò hiện nay |
|---|---|---|
| Tiền mã hóa | Biến động diễn ra thế nào, thanh khoản khác nhau ra sao và giá còn dịch chuyển bao nhiêu sau phản ứng đầu tiên | Trọng tâm hiện tại của nguyên mẫu mô phỏng |
| Ngoại hối (FX) | Các phiên, thông tin chung và đồng tiền báo cáo ảnh hưởng thế nào đến việc so sánh | Hướng nghiên cứu tiếp theo |
| Năng lượng | Thời tiết, nhu cầu và giới hạn nguồn cung tác động ra sao đến giá điện, khí tự nhiên và dầu | Quan sát và đặt câu hỏi cho phép thử sau này |
| Phát thải, kim loại, vận tải và nước | Các chuỗi số liệu đo điều gì và khi nào chúng giúp giải thích một thị trường khác | Quan sát; số liệu công bố không nhất thiết là giá có thể giao dịch |

### Tiền mã hóa: biểu đồ giống nhau không có nghĩa thị trường giống nhau

Khi một tài sản mã hóa lớn dịch chuyển giá, nhiều tài sản khác có thể phản ứng gần như cùng lúc. Chúng tôi không quan tâm có bao nhiêu đường biểu đồ trông giống nhau. Điều cần phân biệt là một biến động chung với trường hợp thị trường này thực sự đi trước thị trường kia. Tài sản nhỏ có thể biến động mạnh hơn tính theo phần trăm nhưng thanh khoản thấp hơn. Nếu chỉ một giao dịch nhỏ cập nhật giá gần nhất, biểu đồ có thể gợi ra cơ hội mà một lệnh lớn hơn không thể tận dụng.

Chúng tôi cũng xem **kết quả được tính bằng đồng tiền nào**. Một tài sản có thể tăng tính theo zloty Ba Lan nhưng lại giảm so với tài sản dùng để mua nó. Nếu câu hỏi là “vị thế hiện trị giá bao nhiêu PLN?”, mức quy đổi sang zloty quan trọng. Nếu hỏi “sau khi đổi qua đổi lại, tôi có thêm đơn vị đồng tiền ban đầu hay không?”, cặp giao dịch mới là yếu tố chính. Hai câu trả lời có thể khác nhau mà đều đúng.

### Ngoại hối: đồng tiền biến động hay điều kiện thị trường thay đổi?

Hai cặp có thể phản ứng giống nhau do chung một đồng tiền hoặc cùng nhận tin kinh tế vĩ mô. Chúng tôi muốn phân biệt điều này với tình huống quan sát thị trường thứ nhất giúp dự đoán diễn biến đến sau ở thị trường thứ hai. Muốn vậy, cần so sánh cùng khoảng thời gian, nêu rõ điểm bắt đầu và kiểm tra điều gì đã được biết từ trước.

Tỷ giá tham chiếu hữu ích để định giá danh mục, nhưng không đồng nghĩa với giá chào mua hoặc chào bán tại thời điểm quyết định. Không thể dùng tỷ giá công bố muộn hơn để định giá một lệnh buổi sáng rồi giả vờ hệ thống đã biết tỷ giá đó. Báo cáo phải phân biệt tỷ giá dùng để hạch toán với dữ liệu thị trường dùng để tái hiện quyết định. Ngân hàng Quốc gia Ba Lan công bố [lịch phát hành tỷ giá](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/).

### Năng lượng: giá cả phản ánh điều kiện vật chất

Giá điện cho một ngày giao cụ thể có thể phụ thuộc vào nhu cầu dự kiến, công suất phát khả dụng, thời tiết và khả năng truyền tải. Đó không đơn thuần là một cây nến nữa để đặt cạnh biểu đồ tiền mã hóa. Với dữ liệu thị trường ngày tới, chúng tôi tách ngày giao điện khỏi thời điểm công bố kết quả đấu giá. “Hệ thống có thể biết gì trước đấu giá?” khác với “Thời tiết thực tế ra sao?”. [ENTSO-E](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/) giải thích thêm về việc liên kết các thị trường điện ngày tới ở châu Âu.

Đối với dầu và khí tự nhiên, chúng tôi phân biệt cú sốc tin tức với gián đoạn nguồn cung đã được xác nhận. Một giả thuyết là biến động dễ tiếp diễn hơn nếu vấn đề vật chất vẫn tồn tại. Nhưng cũng có lý do khiến thông tin đó không còn hữu ích: khi gián đoạn được xác nhận công khai, kỳ vọng về quy mô của nó có thể đã được phản ánh vào giá. Cả hai nhận định đều có thể đúng. So sánh các sự kiện tương tự mới cho biết sau khi có xác nhận, giá có thường còn dịch chuyển hay không.

### Thị trường ít được theo dõi: chỉ số cung cấp thông tin, không đặt lệnh

Chỉ số cước vận tải có thể phản ánh chi phí ở một phân khúc cụ thể, chứ không phải một giá chung cho mọi loại hàng và tuyến đường. Chỉ số nước mô tả một phần xác định của thị trường, không phải giá nước chung. Hợp đồng hàng hóa, chỉ số và sản phẩm niêm yết cho phép tiếp xúc với cùng một hàng hóa có thể có giá và hành vi khác nhau. Khác biệt không tự động nghĩa là dữ liệu sai. Trước tiên, hãy tìm hiểu mỗi chuỗi đo cái gì.

Nếu một chuỗi cập nhật theo phiên còn chuỗi kia cập nhật hằng tuần, việc lặp lại số liệu cuối cùng không tạo ra dữ liệu mới. Khi đổi kỳ hạn hợp đồng, phải nói rõ đang so sánh cùng một hợp đồng hay chuỗi được nối theo quy tắc minh bạch. Các chuỗi này giúp đặt câu hỏi hay hơn, nhưng không thể chứng minh lợi nhuận của một vị thế chưa từng được tái hiện.

### Cách đọc bản đồ theo dõi

Đây là bản đồ các hướng nghiên cứu, không phải danh mục tính năng đã hoàn thành. Quan tâm tới một thị trường không có nghĩa đã có dữ liệu đủ tốt, có thể đặt lệnh hoặc đã tìm ra lợi thế. Chúng tôi kiểm tra riêng từng điều. Đôi khi thị trường đáng chú ý vì nó giúp giải thích biến động ở nơi khác, ngay cả khi chưa bao giờ trở thành đối tượng giao dịch mô phỏng.

<a name="chapter-03"></a>

## 3. Lúc ra quyết định đã biết những gì?

![Hình minh họa 3: Lúc ra quyết định đã biết những gì?](figure-03-clock.svg)

*09:10 là thời điểm vào lệnh giả định. Giá đã tăng lên 108 trước đó.*

Một biểu đồ có thể che giấu nhiều mốc thời gian. Thứ nhất là thời điểm sự kiện xảy ra. Thứ hai là khi thông tin trở thành công khai. Thứ ba là khi xuất hiện báo giá có thể thực sự dùng được. Nếu nguồn dữ liệu bị trễ hoặc điều chỉnh số liệu sau lần công bố đầu tiên, còn phải tách phiên bản có sẵn lúc ấy khỏi phiên bản được nhìn thấy về sau.

**Ví dụ giả định:** thị trường A bắt đầu tăng lúc 09:00. Tin được công bố lúc 09:04. Báo giá đầu tiên có thể dùng trên thị trường B xuất hiện lúc 09:10. Khi đó, B đã tăng từ 100 lên 108; lúc 09:30 giá là 109. Nếu kiểm tra quyết định sau khi có tin, phần từ 100 đến 108 không phải kết quả của chúng ta. Từ điểm vào có thể dùng, giá chỉ tăng 1, tức khoảng 0,93% trước chi phí. Nếu giá chào bán thực tế còn cao hơn, phần còn lại càng nhỏ.

Điều đó không có nghĩa biến động ở A là vô ích. Nó có thể giúp một người có quy tắc khác, nguồn nhanh hơn hoặc công cụ giao dịch khác. Nó chỉ có nghĩa chúng ta không thể mượn một điểm vào tốt hơn trong quá khứ rồi ghi thành kết quả của quyết định đến sau.

Biểu đồ nến có cái bẫy riêng. Biết giá cao nhất và thấp nhất của một cây nến không cho biết chắc mức nào đến trước. Nếu chạm hai mức có thể dẫn tới kết quả trái ngược, không thể tùy ý chọn thứ tự có lợi. Dữ liệu chi tiết hơn có thể giải quyết việc này. Nếu không có dữ liệu, kết quả trung thực là một khoảng giá trị hoặc trạng thái chưa xác định.

**Bài tập:** Giao dịch gần nhất của B ở mức 108, nhưng giá chào bán đầu tiên mà bạn có thể mua là 108,50. Lúc 09:30, có thể thoát ở 108,70 chứ không phải 109. Còn lại bao nhiêu? Chỉ 0,20 mỗi đơn vị trước phí, không phải 1,00. Nếu phí cả lượt mua lẫn lượt bán là 0,25 mỗi đơn vị, vị thế bị lỗ. Đó là khác biệt giữa nhìn biểu đồ và mô hình hóa một kết quả có thể thực hiện.

Thời tiết là ví dụ khác. Để đánh giá quyết định trước phiên đấu giá điện, hãy so sánh dự báo có sẵn thời điểm đó với giá sau này. Không thay dự báo bằng sản lượng thực đo hoặc dự báo cập nhật ngày hôm sau. Dữ liệu thực tế hữu ích để giải thích kết quả, nhưng không thể dùng như thể nó đã được biết từ trước.

<a name="chapter-04"></a>

## 4. Một thị trường có đi trước thị trường khác không?

![Hình minh họa 4: Một thị trường có đi trước thị trường khác không?](figure-04-lead-lag.svg)

*① Nguyên nhân chung. ② A đi trước B: một giả thuyết riêng cần kiểm chứng.*

Cùng hướng biến động không chứng minh A dẫn dắt B. Hai mức giá có thể cùng tăng vì kỳ vọng thay đổi, tâm lý chấp nhận rủi ro chuyển biến hoặc cả hai nhận cùng một tin. Chúng cũng có thể chỉ đi cùng nhau trong một giai đoạn. Quan hệ đó có thể đảo chiều nếu thanh khoản thay đổi hoặc một nguồn thông tin khác trở nên quan trọng hơn.

Trong hướng dẫn này, **đi trước** là một câu hỏi thực tế: sau khi quan sát A, liệu còn nhận ra một biến động chưa xảy ra ở B và có thể tham gia ở mức giá hợp lý? Dấu thời gian sớm hơn ở A chưa đủ. Nếu một thị trường hoạt động cuối tuần còn thị trường kia mở cửa vào thứ Hai, khác biệt có thể chỉ do lịch giao dịch.

Hướng và tỷ lệ cũng là hai vấn đề khác nhau. “A tăng 1%, B tăng 2%” không thiết lập một quan hệ hai trên một. Cần xem liệu nó có lặp lại với biến động nhỏ hơn, lớn hơn, các đợt giảm, phiên yên ắng và nhiều loại tin hay không. Nếu chỉ xuất hiện trong một loại tình huống, kết quả vẫn có thể thú vị. Chỉ không thể gọi đó là quy tắc phổ quát.

Một đối chứng hữu ích là xem có thể suy ra gì chỉ từ B. Nếu hai phiên bản tương đương, thông tin bổ sung có thể nghe ấn tượng nhưng không mang lại gì trong thực tế. Nếu chênh lệch biến mất sau khi tính độ trễ và chi phí, đó chính là câu trả lời cho câu hỏi thông tin có ích cho giao dịch hay không.

**Bài tập:** Có sáu sự kiện A biến động trước. Trong bốn sự kiện, cả hai thị trường nhận cùng tin khi B đang đóng cửa. Trong hai sự kiện còn lại, B đã mở. Trường hợp nào là điểm xuất phát tốt hơn để tìm quan hệ đi trước? Hai trường hợp giao dịch đồng thời tốt hơn, nhưng quá ít để đưa ra khẳng định mạnh. Bốn trường hợp kia vẫn hữu ích để nghiên cứu sự khác biệt trong lịch giao dịch. Không cần bỏ chúng, chỉ cần gắn đúng nhãn.

Có thể đem cùng một phương pháp từ tiền mã hóa sang ngoại hối và năng lượng: theo dõi các mốc thời gian, so sánh với phương án đơn giản, tính chi phí và tìm ví dụ đi ngược giả thuyết. Chúng tôi không giả định quy tắc cụ thể cũng chuyển sang được. Lợi thế ở một nơi không phải lý do để áp dụng cùng một quyết định ở mọi nơi.

<a name="chapter-05"></a>

## 5. Sau chi phí còn lại gì?

![Hình minh họa 5: Sau chi phí còn lại gì?](figure-05-after-costs.svg)

*Biến động trên biểu đồ → chênh lệch giá có thể thực hiện → kết quả sau phí. Dữ liệu giả định.*

Trên biểu đồ, thay đổi giá dễ thấy nhất. Nhưng kết quả còn phụ thuộc vào chênh lệch giữa giá chào mua và chào bán, phí và quy mô lệnh. **Chênh lệch giá mua–bán** (spread) là khoảng cách giữa giá chào mua tốt nhất và giá chào bán tốt nhất. **Trượt giá** là chênh lệch giữa giá khớp kỳ vọng và giá có thể nhận được hoặc thực nhận trong điều kiện tương ứng. **Thanh khoản** không chỉ là có ai giao dịch hay không, mà còn là lượng có thể mua hoặc bán mà không làm giá thay đổi đáng kể.

**Ví dụ giả định theo PLN:** Biểu đồ gợi ý mua ở 100, bán ở 102. Báo giá thực hiện được cho thấy mua ở 100,60 và bán ở 101,40. Hai zloty thu hẹp còn 0,80 PLN. Nếu tổng phí là 0,90 PLN, kết quả là **−0,10 PLN**, dù biểu đồ tăng. Độ chênh giữa giá trên biểu đồ và báo giá có thể thực hiện đã được phản ánh trong giá khớp mô phỏng. Không trừ khoản đó lần nữa.

| Khoản đo | Giá trị giả định | Ý nghĩa |
|---|---:|---|
| Chênh giữa hai giá trên biểu đồ | +2,00 PLN | Mức biến động tham chiếu, không phải kết quả giao dịch |
| Chênh giữa giá bán và giá mua thực hiện được | +0,80 PLN | Kết quả trước phí |
| Tổng phí | −0,90 PLN | Chi phí của cả hai lượt |
| Kết quả sau phí | **−0,10 PLN** | Phần còn lại trong mô hình sau hạch toán |

Ví dụ đơn giản không thể hiện mọi loại chi phí. Công cụ có chi phí tài trợ có thể tốn nhiều hay ít tùy thời gian nắm giữ. Khi chuyển kỳ hạn hợp đồng, cần phân biệt biến động thị trường với hiệu ứng đổi hợp đồng. Nếu báo cáo theo PLN nhưng giao dịch bằng đồng khác, tỷ suất của riêng vị thế có thể khác thay đổi giá trị sau quy đổi. Nếu một thành phần có liên quan đến phép thử, nó nên có dòng riêng.

Quan trọng là so sánh đúng quy mô. Lãi của một giao dịch không có nghĩa cả danh mục hết lỗ. Cùng một khoản phí cố định có thể nhỏ đối với lệnh lớn nhưng đáng kể đối với lệnh nhỏ. Ngược lại, lệnh lớn có thể khớp với giá xấu hơn. “Vị thế lớn hơn vẫn kiếm cùng một tỷ lệ” và “giao dịch nhiều hơn tạo lãi theo tỷ lệ thuận” là giả định, không phải phát hiện.

Mô hình có thể trừ phí đến từng xu. Điều chưa chắc hơn là liệu khối lượng đã chọn có thực hiện được ở giá vào dự kiến hay không. Nếu chỉ biết giá giao dịch gần nhất, nên cho thấy giá khớp xấu hơn ảnh hưởng thế nào, hoặc nói rằng dữ liệu chưa đủ để trả lời. Thêm chữ số thập phân không làm một mức giá vào giả định đáng tin hơn.

**Bài tập:** Chiến lược thắng 8 lần, mỗi lần 1 PLN, và thua 2 lần, mỗi lần 5 PLN. Tỷ lệ thắng 80% có tạo lãi không? Không. 8 PLN lãi trừ 10 PLN lỗ cho **−2 PLN** trước phí. Bên cạnh tỷ lệ thắng, báo cáo cần quy mô mỗi khoản lãi lỗ và mức suy giảm danh mục trên đường đi.

<a name="chapter-06"></a>

## 6. Khi nào nên đứng ngoài?

![Hình minh họa 6: Khi nào nên đứng ngoài?](figure-06-no-trade.svg)

*Hình minh họa 6. Khi nào nên đứng ngoài?.*

Không có vị thế là một kết quả, nhưng không phải trường hợp nào cũng có cùng ý nghĩa. Nếu hệ thống có dữ liệu hợp lệ nhưng điều kiện không đủ để vào lệnh, đó là quyết định đứng ngoài. Không có báo giá mới là thiếu dữ liệu. Nếu thị trường không được hỗ trợ hoặc kiểm tra kỹ thuật không đạt, đó là chặn kỹ thuật. Với danh mục, ba trường hợp có thể trông giống nhau trong chốc lát. Với việc rút kinh nghiệm, chúng khác hẳn nhau.

| Điều đã xảy ra | “Không giao dịch” nghĩa là gì? |
|---|---|
| Có thông tin nhưng không đủ cơ sở để vào | Chủ động đứng ngoài |
| Thiếu báo giá hiện tại hoặc đầu vào quan trọng | Chưa đánh giá cơ hội vì thiếu dữ liệu |
| Công cụ chưa được hỗ trợ hoặc không qua kiểm tra | Chặn kỹ thuật, không phải tín hiệu thị trường |
| Đã định mở nhưng lệnh không khớp ở giá khả dụng | Không thực hiện; không ghi giao dịch tưởng tượng |

Khi đánh giá quy tắc bỏ qua cơ hội, chúng tôi không chỉ đếm khoản lỗ đã tránh. Cần tính cả khoản lãi đã bỏ lỡ. Nếu quy tắc bỏ được một khoản lỗ 8 PLN nhưng bỏ luôn ba khoản lãi 4 PLN, kết quả trong ví dụ đơn giản giảm 4 PLN. Điều đó không mặc nhiên làm bộ lọc vô dụng. Có thể nó giảm rủi ro trong điều kiện đặc biệt khó khăn. Hãy gọi đúng tên hiệu ứng ấy, thay vì nói rằng nó cải thiện lợi nhuận.

Ba so sánh riêng có ích: giữ tiền mặt, dùng cùng cách tiếp cận nhưng bỏ bộ lọc mới, và dùng một phương án tham chiếu đơn giản cho cùng thị trường. Tiền mặt cho thấy hành động có tạo thêm giá trị hay không. Phiên bản không lọc cho thấy bộ lọc có cải thiện quy trình không. Phương án đơn giản cho biết sự phức tạp có thêm giá trị gì. Mọi so sánh cần cùng thời kỳ, rủi ro có thể so sánh và cách tính chi phí nhất quán.

Khi đã mở vị thế, câu hỏi thay đổi. Lúc vào, chúng ta hỏi cơ hội có đủ cơ sở hay không. Sau đó, hỏi lý do ban đầu còn đúng không. Đây là hướng nghiên cứu, không phải tuyên bố tính năng đã hoạt động. Đặc biệt, suy nghĩ “rồi giá sẽ hồi” không thể chỉ dựa vào mức lỗ hiện tại. Muốn nghiên cứu quản lý vị thế đang mở, cần thông tin mới có sẵn khi đó và phân biệt quyết định của hệ thống với thời điểm kết thúc đã đặt trước của phép thử.

<a name="chapter-07"></a>

## 7. Phân biệt kết quả thú vị và bằng chứng

![Hình minh họa 7: Phân biệt kết quả thú vị và bằng chứng](figure-07-evidence.svg)

*Hình minh họa 7. Phân biệt kết quả thú vị và bằng chứng.*

Bắt đầu bằng một câu hỏi có thể bị bác bỏ. “Đôi khi thị trường A hữu ích” không có giới hạn rõ. “Trong những sự kiện tương đương, thêm thông tin A cải thiện kết quả sau chi phí so với cùng phương pháp không có A” là điều có thể không vượt qua phép thử. Vẫn phải quyết định trước thế nào là sự kiện tương đương và cải thiện nghĩa là gì. Sổ tay công khai chỉ giải thích nguyên tắc, không công bố tiêu chí nội bộ.

Tiếp theo, tách giai đoạn hình thành ý tưởng khỏi giai đoạn đánh giá nó. Khi đã xem kết quả rồi sửa quy tắc, phần dữ liệu đó không còn mới. Nó vẫn giúp học hỏi nhưng không còn là phép thử độc lập. Nếu thử nhiều phiên bản rồi chỉ kể về phiên bản tốt nhất, vấn đề càng nặng. [Bailey và các đồng tác giả](https://escholarship.org/uc/item/4w1110bb) bàn về hiện tượng khớp quá mức trong các phép thử lịch sử.

Tính độc lập cũng quan trọng. Năm lần biến động liên tiếp quanh cùng một mẩu tin có thể không phải năm bằng chứng độc lập. Mười tài sản phản ứng với một tiêu đề có thể cho biết nhiều về sự kiện đó nhưng ít cho biết liệu quan hệ có trở lại tháng sau. Kéo dài báo cáo không giải quyết được. Cần thêm sự kiện khác, giai đoạn khác và giới hạn rõ cho những điều có thể suy ra.

Chúng tôi cũng kiểm tra điều gì xảy ra khi thay đổi giả định. Kết luận có đứng vững khi giá khớp xấu đi không? Nó phụ thuộc vào một ngày đặc biệt không? Thị trường có tăng suốt thời gian thử không? Vài trường hợp tệ có xóa nhiều khoản lời nhỏ không? Phân tích độ nhạy phải chỉ ra khi nào ý tưởng ngừng hoạt động, không phải tìm bảng đẹp nhất.

Khi kết quả âm hoặc chưa rõ, có nhiều cách báo cáo trung thực. “Phiên bản này lỗ sau chi phí trên mẫu này” cụ thể hơn “chưa đủ dữ liệu”. Hai câu đó đều khác “không chạy được phép thử vì lý do kỹ thuật”. Không câu nào tự động chứng minh ý tưởng bất khả thi, hoặc khẳng định chỉnh vài chỗ là chắc chắn chạy. Chúng tôi ghi rõ bằng chứng đã giải đáp điều gì và chưa giải đáp điều gì.

### Điều gì ít hoặc nhiều sức thuyết phục hơn?

Một giao dịch có lãi, ảnh chụp một tuần đẹp, tỷ lệ thắng cao mà không biết quy mô lời lỗ, hay kết quả tốt trên chính dữ liệu đã dùng để xây quy tắc đều chưa thuyết phục. Bằng chứng tốt hơn cho thấy phép so sánh được chốt trước, có cả trường hợp thất bại và kết quả vẫn tồn tại trên dữ liệu mới sau chi phí thực tế. Dù vậy, điều kiện vẫn có thể thay đổi.

<a name="chapter-08"></a>

## 8. Ba tình huống nghiên cứu công khai

![Hình minh họa 8: Ba tình huống nghiên cứu công khai](figure-08-cases.svg)

*Hình minh họa 8. Ba tình huống nghiên cứu công khai. Ví dụ giả định.*

Toàn bộ số liệu dưới đây đều được đặt ra. Chúng không phải phần trích từ nhật ký nội bộ, cài đặt chiến lược hay hướng dẫn khi nào nên đặt lệnh.

### A. Tiền mã hóa cuối tuần, dầu vào thứ Hai

Thông tin quan trọng xuất hiện vào thứ Bảy. Tiền mã hóa đang giao dịch và giảm. Thứ Hai, dầu mở cao hơn mức đóng cửa thứ Sáu. Khi nhìn chung một biểu đồ, rất dễ nói tiền mã hóa “đi trước” dầu. Nhưng cả hai biến động có thể xuất phát từ cùng một tin. Ta thấy tiền mã hóa phản ứng trước vì thị trường mở cửa, trong khi giá dầu dùng trong ví dụ không có trong cuối tuần.

**Câu hỏi kiểm thử:** Sau khi dầu mở cửa thứ Hai, biến động của tiền mã hóa cuối tuần có thêm gì ngoài thông tin công khai và khoảng trống giá mở cửa? Nếu phần lớn biến động dầu xảy ra từ thứ Sáu đến thứ Hai, đừng cộng nó cho một lệnh chỉ được mở vào thứ Hai. Chỉ so sánh phần còn lại sau mức giá đầu tiên có thể thực hiện.

**Điều có thể bác bỏ:** Sau khi tính thông tin chung và chi phí giao dịch, quan sát tiền mã hóa không cải thiện kết quả. Biểu đồ vẫn có thể ấn tượng nhưng không chứng minh lợi thế. Dữ liệu theo ngày như [chuỗi Brent giao ngay của EIA](https://www.eia.gov/dnav/pet/hist/rbrteD.htm) cung cấp bối cảnh chứ không xác lập giá khớp của một công cụ cụ thể.

### B. Điện rẻ hơn vào thứ Bảy dù gió yếu

Giả sử giá điện bình quân giao thứ Sáu là 400 PLN/MWh, còn thứ Bảy là 240 PLN/MWh. Có người cho rằng chắc chắn gió đã trở lại. Trong ví dụ, dự báo gió vẫn yếu, nhưng nhu cầu dự kiến cuối tuần giảm. Một người khác thấy vùng lân cận cũng rẻ hơn và chọn đó làm nguyên nhân duy nhất. Họ có thể đúng, nhưng hai giá trung bình không nói được điều đó.

**Câu hỏi kiểm thử:** Với dự báo gió và mặt trời tương tự, chênh lệch nhu cầu dự kiến giúp giải thích chênh lệch giá không? Phân biệt dự báo có trước đấu giá, thông tin các thị trường xung quanh và dữ liệu thực tế ngày giao. Tách riêng giá mỗi vùng: liên kết thị trường không có nghĩa chúng là cùng sản phẩm hoặc mọi biến động do cùng nguyên nhân.

**Điều có thể bác bỏ:** Khi đưa các thay đổi khác vào, hiệu ứng cuối tuần biến mất, hoặc dự báo tương tự dẫn đến kết quả khác trong những phiên sau. Một ngày thứ Bảy thuyết phục chưa đủ tạo quy luật. Phép nghiên cứu vẫn hữu ích ngay cả khi chúng tôi chỉ quan sát điện mà không từng mô phỏng giao dịch điện.

### C. Bộ lọc tránh lỗ đồng thời loại lãi

Giả sử kiểm thử 20 cơ hội hư cấu. Không thêm điều kiện, kết quả là +12 PLN sau chi phí. Thêm bộ lọc thì bỏ tám vị thế, trong đó có vài vị thế lỗ. Tổng lỗ tránh được là 9 PLN, nhưng lãi bỏ lỡ là 14 PLN. Phiên bản lọc còn +7 PLN. Trình bày rằng “bộ lọc tránh được vài khoản lỗ” không sai, nhưng vẫn có thể gây hiểu nhầm nếu bỏ nửa còn lại.

**Câu hỏi kiểm thử:** Bộ lọc cải thiện đúng điều chúng ta muốn cải thiện không? Nếu đó là lợi nhuận, ví dụ này cho thấy không. Nếu muốn mức sụt giảm tối đa nhỏ hơn, kết quả cuối kỳ không đủ trả lời. Cần thấy giá trị danh mục thay đổi thế nào trong suốt kỳ và so sánh rủi ro.

**Điều có thể bác bỏ:** Bộ lọc không tốt hơn việc bỏ cùng số vị thế trong điều kiện tương tự, hoặc hiệu ứng biến mất khi thử lại vào giai đoạn khác. Khi đó không có bằng chứng quy tắc lựa chọn riêng mang lại gì hơn việc giao dịch ít đi.

### Một câu hỏi áp dụng cho cả ba tình huống

Ở mỗi trường hợp, hãy viết hai câu: “Tôi biết gì trước khi quyết định?” và “Tôi chỉ biết gì sau đó?”. Nếu câu thứ hai làm thay đổi điều mà bạn nói hệ thống đã biết từ trước, phép thử cần sửa. Rồi hỏi kết quả sẽ thế nào nếu không làm gì hoặc chọn cách đơn giản hơn. Ba câu hỏi đó mô tả công việc tốt hơn một tỷ lệ phần trăm cuối cùng.

<a name="chapter-09"></a>

## 9. Bạn sẽ thấy gì trong báo cáo của chúng tôi

![Hình minh họa 9: Bạn sẽ thấy gì trong báo cáo của chúng tôi](figure-09-report.svg)

*Hình minh họa 9. Bạn sẽ thấy gì trong báo cáo của chúng tôi.*

Một ghi chú công khai phải dễ hiểu mà không cần đọc mã. Nó nên trả lời năm câu hỏi:

1. **Kiểm thử điều gì?** Một vấn đề cụ thể chứ không phải lời hứa chung chung về lợi thế.
2. **Dùng gì?** Dữ liệu mô phỏng, lịch sử hay quan sát công khai; khi cần, ghi thời kỳ và loại chi phí.
3. **So sánh với gì?** Tiền mặt, phiên bản đơn giản hơn hoặc mốc tham chiếu phù hợp khác.
4. **Điều gì xảy ra và điểm nào không đạt?** Bao gồm kết quả âm hoặc chưa thể kết luận.
5. **Kết quả không chứng minh điều gì?** Thực thi đúng kỹ thuật, phát hiện nghiên cứu và lợi nhuận giao dịch thật là ba khẳng định riêng.

Một ghi chú có thể nói: “Chúng tôi kiểm tra xem nguồn dữ liệu bổ sung có cải thiện quyết định khi tái hiện hay không. Sau khi tính độ trễ trước lúc dữ liệu dùng được, hiệu ứng không tồn tại sau chi phí. Kết quả áp dụng cho mẫu này, không giải đáp những giai đoạn khác.” Câu đó ít giật gân hơn “đã tìm thấy lợi thế”, nhưng người đọc biết tình hình thực tế.

Chúng tôi không dựng một con số nổi bật từ một kết quả chưa ai đo. Phép thử một phút có lời trên giá giả định vẫn chỉ là một phép thử. Nhân nó với số phút trong ngày trả lời bài toán số học, không trả lời một ngày giao dịch ra sao. Cơ hội thực hiện được, chi phí và thua lỗ cần đo riêng. Chúng tôi không biến số giả định thành lời hứa tiếp thị.

Giới hạn công bố rất rõ: chia sẻ câu hỏi, cách đánh giá và những phát hiện đã mô tả thận trọng, phù hợp để công bố. Không chia sẻ mã nguồn, tập tin nội bộ, ngưỡng ra quyết định, cài đặt, cấu hình danh mục, nhật ký thực thi, thông tin xác thực hay liên kết hạ tầng riêng của dự án. Người đọc có thể hiểu thứ chúng tôi kiểm tra mà không nhận được chỉ dẫn dựng lại công cụ nội bộ.

Lợi ích chính đối với người dùng tương lai là có thể xem xét một quyết định mà không mở tài khoản giao dịch thật. Lợi ích cho dự án cũng cụ thể: có thể bỏ ý tưởng yếu sớm và đầu tư thời gian vào những phép thử giải thích được điều gì đó. Đây vẫn là tiến bộ trong cả những tuần mà kết luận quan trọng nhất là “chưa biết”.

<a name="chapter-10"></a>

## 10. Thuật ngữ và nguồn

![Hình minh họa 10: Thuật ngữ và nguồn](figure-10-glossary.svg)

*Hình minh họa 10. Thuật ngữ và nguồn.*

| Thuật ngữ | Nghĩa đơn giản |
|---|---|
| Giao dịch mô phỏng | Mô phỏng bằng vốn ảo, không có tiền hay lệnh thật |
| Báo giá | Giá chào mua hoặc chào bán hiện có; không nhất thiết là giá giao dịch gần nhất |
| Spread | Khoảng cách giữa giá chào mua và chào bán |
| Trượt giá | Chênh giữa giá khớp dự kiến và giá thực nhận |
| Mốc tham chiếu | Phương án dùng để đánh giá kết quả, chẳng hạn giữ tiền mặt |
| Mức sụt giảm | Danh mục đã giảm bao xa từ một đỉnh trước đó |
| Đi trước | Quan sát một thị trường có giúp đánh giá biến động đến sau ở thị trường khác không |
| Phép thử độc lập | Đánh giá trên dữ liệu không được dùng để chọn quy tắc |
| Giá tham chiếu | Mức giá phục vụ quan sát hoặc định giá, chưa chắc thực hiện lệnh được |

**Đọc thêm:** [ENTSO-E: thị trường điện ngày tới ở châu Âu](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/), [EIA: số liệu Brent giao ngay hàng ngày](https://www.eia.gov/dnav/pet/hist/rbrteD.htm), [Ngân hàng Quốc gia Ba Lan: lịch công bố tỷ giá](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/) và [Bailey và các đồng tác giả: khớp quá mức trong kiểm thử lịch sử](https://escholarship.org/uc/item/4w1110bb). Đây là nguồn học tập, không phải danh sách nhà cung cấp dữ liệu nội bộ hay các tích hợp đang hoạt động.

Một hệ thống tốt nên trả lời được “vì sao?” và “tôi chưa biết điều gì?”. NUMFECT được xây dựng để hai câu trả lời cùng hiện bên cạnh kết quả.

[NUMFECT trên X](https://x.com/NUMFECT)
