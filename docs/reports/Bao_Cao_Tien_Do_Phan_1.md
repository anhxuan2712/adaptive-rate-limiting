# BÁO CÁO TIẾN ĐỘ ĐỒ ÁN TỐT NGHIỆP
## GIAI ĐOẠN 1: TỔNG QUAN ĐỀ TÀI VÀ CƠ SỞ LÝ THUYẾT

---

**TÊN ĐỀ TÀI:**
* **Tiếng Việt:** NGHIÊN CỨU VÀ TRIỂN KHAI THUẬT TOÁN SLIDING WINDOW KẾT HỢP CƠ CHẾ ADAPTIVE THRESHOLD CHO HỆ THỐNG RATE LIMITING TRÊN KUBERNETES
* **Tiếng Anh:** Research and Implementation of a Sliding Window Algorithm Combined with Adaptive Threshold for Rate Limiting Systems on Kubernetes

**THÔNG TIN CHUNG:**
* **Giảng viên hướng dẫn:** ........................................................
* **Sinh viên thực hiện:** ........................................................
* **Mã số sinh viên (MSSV):** ........................................................
* **Lớp / Khóa:** ........................................................
* **Khoa / Viện:** Viện Công nghệ Thông tin và Truyền thông
* **Bộ môn:** Kỹ thuật Máy tính
* **Địa điểm & Thời gian:** Hà Nội, 2026

---

## LỜI CẢM ƠN

Để hoàn thành bản báo cáo tiến độ đồ án tốt nghiệp này, trước hết em xin gửi lời cảm ơn chân thành và sâu sắc nhất đến các thầy cô giáo tại Viện Công nghệ Thông tin và Truyền thông, Trường Đại học Bách Khoa Hà Nội, những người đã truyền thụ cho em nền tảng tri thức vững chắc về khoa học máy tính, hệ thống mạng và công nghệ phần mềm trong suốt những năm tháng học tập vừa qua.

Đặc biệt, em xin bày tỏ lòng biết ơn sâu sắc tới Giảng viên hướng dẫn, người đã luôn dành thời gian quý báu để định hướng nghiên cứu, chỉ dẫn phương pháp luận khoa học, động viên và tận tình hỗ trợ em tháo gỡ những khúc mắc chuyên môn trong quá trình xây dựng đề tài.

Mặc dù bản thân đã có nhiều nỗ lực tìm tòi, nghiên cứu các tài liệu chuyên khảo quốc tế và hệ thống mã nguồn mở hiện đại, song do giới hạn về kiến thức và kinh nghiệm thực tiễn, bản báo cáo khó tránh khỏi những hạn chế, thiếu sót nhất định. Em kính mong nhận được những nhận xét, góp ý và chỉ dẫn quý báu từ Quý Thầy Cô để bản báo cáo cũng như các giai đoạn thực nghiệm tiếp theo được hoàn thiện một cách trọn vẹn nhất.

*Hà Nội, năm 2026*  
**Sinh viên thực hiện**

---

## TÓM TẮT NỘI DUNG ĐỒ ÁN

Trong kỷ nguyên điện toán đám mây (Cloud Computing) và kiến trúc vi dịch vụ (Microservices Architecture), hệ thống thường xuyên phải đối mặt với áp lực quá tải xuất phát từ các đợt bùng nổ lưu lượng truy cập bất thường (Traffic Spikes) hoặc các hành vi tấn công từ chối dịch vụ phân tán (DDoS/HTTP Flood). Kiểm soát lưu lượng (Rate Limiting) đóng vai trò là tuyến phòng thủ biên tối quan trọng nhằm bảo vệ tài nguyên tính toán của backend, ngăn chặn hiện tượng sụp đổ dây chuyền (Cascading Failure) và duy trì tính sẵn sàng cao (High Availability).

Tuy nhiên, các thuật toán kiểm soát truyền thống như Fixed Window Counter (gặp lỗi nhân đôi lưu lượng tại ranh giới thời gian), Leaky Bucket (triệt tiêu hoàn toàn khả năng chịu tải bùng nổ hợp lệ) hay Token Bucket (phức tạp khi đồng bộ trạng thái phân tán) đều bộc lộ những nhược điểm cố hữu. Quan trọng hơn, phần lớn các hệ thống hiện nay đều áp dụng cơ chế ngưỡng tĩnh (Static Threshold), dẫn đến nghịch lý kép: hoặc "chặn nhầm" người dùng hợp lệ trong giờ cao điểm khi backend còn nhàn rỗi (Over-blocking / False Positive), hoặc "bỏ lọt" lưu lượng khi backend bị suy thoái năng lực xử lý (Under-protection).

Đề tài này tập trung giải quyết bài toán trên bằng cách kết hợp thuật toán Sliding Window Counter phân tán với cơ chế điều chỉnh ngưỡng động thích ứng (Adaptive Threshold) dựa trên mô hình vòng lặp phản hồi MAPE-K (Monitor - Analyze - Plan - Execute - Knowledge) và phân tích thống kê EWMA (Exponentially Weighted Moving Average) kết hợp Rolling Standard Deviation. Toàn bộ giải pháp được đóng gói và triển khai trên nền tảng Kubernetes tại tầng Kong API Gateway với kho dữ liệu tập trung Redis, đảm bảo tính chất phi xâm lấn (Non-intrusive) đối với mã nguồn ứng dụng nghiệp vụ.

Cấu trúc toàn bộ đồ án nghiên cứu được chuẩn hóa thành 3 phần chính:
1. **Phần 1: Tổng quan đề tài và Cơ sở lý thuyết** – Nghiên cứu tính cấp thiết, mục tiêu, phân tích chuyên sâu các thuật toán Rate Limiting truyền thống, cơ sở toán học của thuật toán thích ứng EWMA/StdDev và hệ sinh thái công nghệ (Kong, Redis, Kubernetes, Prometheus, JMeter). *(Nội dung của đợt nộp báo cáo tiến độ này)*.
2. **Phần 2: Thiết kế và Hiện thực hóa hệ thống** – Thiết kế chi tiết kiến trúc phân tầng Data Plane (Sliding Window Counter trên Redis bằng Script Lua nguyên tử) và Control Plane (Adaptive Threshold Controller theo MAPE-K), kèm cơ chế triển khai tự động hóa bằng Helm Chart.
3. **Phần 3: Thực nghiệm, Đánh giá kết quả và Kết luận** – Xây dựng 3 kịch bản kiểm thử tải bằng Apache JMeter (Tải thông thường, Tải bùng nổ Spike, Mô phỏng tấn công Stress/Attack), đối chuẩn hiệu năng giữa giải pháp đề xuất và cơ chế ngưỡng tĩnh, phân tích ảnh hưởng siêu tham số và kết luận.

---

## ABSTRACT

In the era of cloud computing and microservices architecture, distributed systems frequently encounter severe overload challenges resulting from traffic spikes or application-layer distributed denial-of-service (DDoS/HTTP Flood) attacks. Rate limiting serves as a critical perimeter defense mechanism to safeguard backend computational resources, prevent cascading failures, and guarantee high service availability.

Nevertheless, conventional rate limiting algorithms—such as Fixed Window Counter (susceptible to boundary condition traffic bursts), Leaky Bucket (strictly eliminating legitimate burst tolerance), and Token Bucket (incurring substantial distributed synchronization overhead)—suffer from inherent operational limitations. More importantly, existing production systems predominantly rely on static threshold configurations, leading to the dual risks of over-blocking legitimate requests during traffic surges and under-protecting backends during degraded processing states.

This graduation thesis addresses these challenges by formulating and deploying a distributed Sliding Window Counter combined with an Adaptive Threshold mechanism based on the MAPE-K feedback control loop and statistical EWMA (Exponentially Weighted Moving Average) coupled with rolling standard deviation. The entire system is architected to operate at the ingress Kong API Gateway on Kubernetes backed by an in-memory Redis cluster, thereby achieving completely non-intrusive traffic governance without requiring any modifications to downstream service source code.

The thesis report is structured into three principal parts: Part 1 focuses on problem formulation, algorithmic background, mathematical foundations, and related work. Part 2 presents comprehensive architectural and implementation designs for both Data Plane and Control Plane. Part 3 delivers experimental load testing with Apache JMeter, benchmark validations against baseline static policies, hyperparameter evaluations, and concluding perspectives.

---

## MỤC LỤC TỔNG THỂ ĐỒ ÁN (3 PHẦN CHÍNH)

* **LỜI CẢM ƠN**
* **TÓM TẮT NỘI DUNG ĐỒ ÁN**
* **ABSTRACT**
* **MỤC LỤC TỔNG THỂ ĐỒ ÁN**
* **DANH MỤC CÁC KÝ HIỆU VÀ CHỮ VIẾT TẮT**
* **DANH MỤC CÁC BẢNG BIỂU VÀ HÌNH ẢNH**
* **LỜI NÓI ĐẦU**
* **PHẦN 1: TỔNG QUAN ĐỀ TÀI VÀ CƠ SỞ LÝ THUYẾT (BÁO CÁO TIẾN ĐỘ ĐỢT 1)**
  * **CHƯƠNG 1: TỔNG QUAN VỀ ĐỀ TÀI VÀ BÀI TOÁN NGHIÊN CỨU**
    * 1.1. Lý do chọn đề tài và tính cấp thiết
    * 1.2. Mục tiêu nghiên cứu (Lý thuyết, Thực nghiệm, Đánh giá)
    * 1.3. Đối tượng và phạm vi nghiên cứu
    * 1.4. Phương pháp nghiên cứu
    * 1.5. Ý nghĩa khoa học và thực tiễn của đề tài
    * 1.6. Cấu trúc tổng thể của bản báo cáo đồ án
  * **CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ NGHIÊN CỨU**
    * 2.1. Tổng quan bài toán Rate Limiting trong kiến trúc Microservices và Kubernetes
    * 2.2. Phân tích và so sánh các thuật toán Rate Limiting truyền thống
    * 2.3. Cơ chế xác định ngưỡng: Static Threshold vs. Adaptive Threshold
    * 2.4. Cơ sở toán học của cơ chế thích ứng và mô hình điều khiển phản hồi
    * 2.5. Tổng quan các công trình nghiên cứu và giải pháp liên quan (Related Work)
    * 2.6. Hệ sinh thái công nghệ nghiên cứu và triển khai
    * 2.7. Tóm tắt nội dung Phần 1 và định hướng Phần 2
* **PHẦN 2: THIẾT KẾ VÀ HIỆN THỰC HÓA HỆ THỐNG (DỰ KIẾN)**
  * **CHƯƠNG 3: PHÂN TÍCH VÀ THIẾT KẾ KIẾN TRÚC HỆ THỐNG**
    * 3.1. Phân tích yêu cầu chức năng và phi chức năng
    * 3.2. Thiết kế kiến trúc tổng thể trên nền tảng Kubernetes
    * 3.3. Thiết kế giải thuật Sliding Window Counter phân tán và Script Lua trên Redis
    * 3.4. Thiết kế Adaptive Threshold Controller theo mô hình MAPE-K
  * **CHƯƠNG 4: HIỆN THỰC VÀ TRIỂN KHAI HỆ THỐNG**
    * 4.1. Đóng gói và tự động hóa triển khai bằng Helm Chart
    * 4.2. Hiện thực hóa mã nguồn Controller và tích hợp Prometheus API
    * 4.3. Cấu hình Ingress Kong Gateway và Plugin Rate Limiting Advanced
    * 4.4. Xây dựng Dashboard giám sát trực quan hóa trên Grafana
* **PHẦN 3: THỰC NGHIỆM, ĐÁNH GIÁ KẾT QUẢ VÀ KẾT LUẬN (DỰ KIẾN)**
  * **CHƯƠNG 5: THỰC NGHIỆM VÀ ĐÁNH GIÁ ĐỐI CHUẨN HIỆU NĂNG**
    * 5.1. Thiết lập môi trường và phương pháp luận đo kiểm
    * 5.2. Thiết kế 3 kịch bản kiểm thử tải chuyên sâu bằng Apache JMeter
    * 5.3. Kết quả thực nghiệm và đối chuẩn so sánh giữa Static và Adaptive Threshold
    * 5.4. Đánh giá ảnh hưởng của siêu tham số thống kê ($\alpha, k$)
    * 5.5. Phân tích độ phức tạp tính toán và chi phí tài nguyên (Overhead)
  * **CHƯƠNG 6: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN**
    * 6.1. Đóng góp nổi bật của đề tài
    * 6.2. Hạn chế hiện tại và bài học kinh nghiệm
    * 6.3. Hướng nghiên cứu và mở rộng tiếp theo
* **TÀI LIỆU THAM KHẢO**

---

## DANH MỤC CÁC KÝ HIỆU VÀ CHỮ VIẾT TẮT

| Ký hiệu / Viết tắt | Thuật ngữ Tiếng Anh | Giải nghĩa Tiếng Việt |
| :--- | :--- | :--- |
| **API** | Application Programming Interface | Giao diện lập trình ứng dụng |
| **CPU** | Central Processing Unit | Bộ xử lý trung tâm |
| **DDoS** | Distributed Denial of Service | Tấn công từ chối dịch vụ phân tán |
| **EWMA** | Exponentially Weighted Moving Average | Trung bình trượt có trọng số mũ |
| **FIFO** | First In First Out | Cấu trúc hàng đợi vào trước ra trước |
| **HPA** | Horizontal Pod Autoscaler | Bộ tự động co giãn Pod theo chiều ngang |
| **HTTP** | Hypertext Transfer Protocol | Giao thức truyền tải siêu văn bản |
| **K8s** | Kubernetes | Nền tảng điều phối container nguồn mở |
| **MAPE-K** | Monitor - Analyze - Plan - Execute - Knowledge | Mô hình vòng lặp điều khiển tự trị hệ thống |
| **RAM** | Random Access Memory | Bộ nhớ truy xuất ngẫu nhiên |
| **RPS** | Requests Per Second | Số lượng yêu cầu xử lý trên mỗi giây |
| **RTT** | Round Trip Time | Thời gian phản hồi khứ hồi của gói tin |
| **StdDev** | Standard Deviation | Độ lệch chuẩn |
| **URI / URL** | Uniform Resource Identifier / Locator | Định danh / Đường dẫn tài nguyên mạng |
| **YAML** | YAML Ain't Markup Language | Định dạng ngôn ngữ tuần tự hóa dữ liệu |

---

## DANH MỤC BẢNG BIỂU TRONG PHẦN 1

* **Bảng 1.1:** Bảng phân loại các đại lượng và tham số cốt lõi trong mô hình đề tài
* **Bảng 2.1:** Bảng so sánh tổng hợp các giải thuật Rate Limiting kinh điển
* **Bảng 2.2:** Bảng so sánh cơ chế ngưỡng tĩnh (Static) và ngưỡng thích ứng (Adaptive)
* **Bảng 2.3:** Bảng đối chuẩn các công trình liên quan trên thế giới và đề tài đề xuất
* **Bảng 2.4:** Bảng thông số kỹ thuật và vai trò của các công nghệ thành phần

---

## LỜI NÓI ĐẦU

Cùng với sự bùng nổ của mô hình điện toán đám mây và kiến trúc vi dịch vụ (Microservices), các hệ thống phần mềm quy mô lớn ngày càng chuyển dịch mạnh mẽ sang triển khai trên nền tảng điều phối container như Kubernetes. Lợi thế cốt lõi của kiến trúc này là tính phân tán cao, khả năng cô lập lỗi và cơ chế co giãn linh hoạt theo nhu cầu tải. Tuy nhiên, bản chất phân tán và động lực học phức tạp của mạng lưới dịch vụ cũng đặt ra thách thức gay gắt về tính ổn định và an ninh vận hành.

Trong thực tế vận hành, các hệ thống thường xuyên phải đối mặt với hai nguy cơ quá tải chính: thứ nhất là các đợt tăng vọt lưu lượng truy cập hợp lệ (Traffic Spikes) xuất phát từ các chiến dịch truyền thông hoặc sự kiện mua sắm quy mô lớn; thứ hai là các cuộc tấn công từ chối dịch vụ phân tán tầng ứng dụng (L7 DDoS, HTTP Flood), quét dữ liệu tự động (Web Scraping) hoặc tấn công dò mật khẩu (Brute-force). Nếu không được kiểm soát chặt chẽ ngay từ cổng ngõ biên, lưu lượng vượt tải sẽ nhanh chóng thâm nhập sâu vào mạng nội bộ, chiếm dụng cạn kiệt tài nguyên xử lý (CPU, RAM, Database Connection Pool, Thread Pool) của các microservice phía sau, dẫn tới hiện tượng suy thoái dây chuyền (Cascading Failure) và làm sụp đổ toàn bộ hệ thống.

Để bảo vệ hệ thống trước nguy cơ trên, kỹ thuật kiểm soát lưu lượng truy cập (Rate Limiting) là giải pháp tiêu chuẩn bắt buộc. Mặc dù vậy, các kỹ thuật kiểm soát lưu lượng hiện tại trong công nghiệp vẫn tồn tại những rào cản lớn: các thuật toán truyền thống bộc lộ lỗi tính toán hoặc không thích hợp với môi trường phân tán; đồng thời, việc áp dụng ngưỡng tĩnh (Static Threshold) khiến hệ thống phản ứng cứng nhắc, hoặc gây tắc nghẽn vô cớ đối với khách hàng hợp lệ trong giờ cao điểm, hoặc không đủ nhạy bén để bảo vệ backend khi năng lực phục vụ bị suy giảm.

Xuất phát từ yêu cầu thực tiễn và tính cấp thiết học thuật đó, đồ án tốt nghiệp này tập trung vào đề tài: **"Nghiên cứu và triển khai thuật toán Sliding Window kết hợp cơ chế Adaptive Threshold cho hệ thống Rate Limiting trên Kubernetes"**. Đề tài hướng tới việc nghiên cứu toàn diện cơ sở lý thuyết, thiết kế kiến trúc điều khiển hai tầng (Data Plane và Control Plane) phi xâm lấn, hiện thực hóa thuật toán và đo kiểm thực nghiệm đối chuẩn nhằm khẳng định tính ưu việt của giải pháp thích ứng.

Bản báo cáo này đại diện cho **Báo cáo tiến độ giai đoạn 1**, tập trung trình bày toàn bộ **Phần 1: Tổng quan đề tài và Cơ sở lý thuyết** của đồ án.

---

# PHẦN 1: TỔNG QUAN ĐỀ TÀI VÀ CƠ SỞ LÝ THUYẾT

---

## CHƯƠNG 1: TỔNG QUAN VỀ ĐỀ TÀI VÀ BÀI TOÁN NGHIÊN CỨU

### 1.1. Lý do chọn đề tài và tính cấp thiết

Kiến trúc vi dịch vụ (Microservices Architecture) trên nền tảng Kubernetes đã trở thành chuẩn mực công nghiệp trong phát triển và vận hành hệ thống phần mềm hiện đại. Mặc dù mang lại tính sẵn sàng cao, khả năng mở rộng linh hoạt và khả năng đóng gói chuẩn hóa, kiến trúc này cũng làm gia tăng đáng kể độ phức tạp trong việc kiểm soát lưu lượng mạng giữa người dùng cuối với các dịch vụ backend.

Trong quá trình vận hành, hệ thống thường xuyên chịu tác động bởi hai dạng lưu lượng nguy cơ cao:
1. **Các đợt bùng nổ lưu lượng truy cập hợp lệ (Traffic Spikes):** Xuất hiện đột ngột vào các khung giờ vàng, các chiến dịch Flash Sale hoặc các sự kiện truyền thông. Khi lưu lượng vượt quá khả năng tiếp nhận, việc thiếu vắng cơ chế điều tiết sẽ làm cạn kiệt Connection Pool và Thread Pool của ứng dụng.
2. **Các hành vi lạm dụng và tấn công tầng ứng dụng (Abuse & L7 DDoS Attacks):** Bao gồm các cuộc tấn công HTTP Flood, tấn công dò mật khẩu (Brute-force/Credential Stuffing) và các bot quét dữ liệu tự động (Web Scraping). Các tác nhân này liên tục gửi các yêu cầu giả mạo với cường độ cao nhằm làm suy kiệt tài nguyên xử lý.

Nếu không có giải pháp phòng thủ hiệu quả, hệ thống rất dễ rơi vào tình trạng **sụp đổ dây chuyền (Cascading Failure)**: một dịch vụ ở mắt xích trung tâm bị tắc nghẽn sẽ giữ chặt các luồng xử lý của các dịch vụ gọi nó, kéo theo sự tê liệt của toàn bộ hạ tầng dịch vụ phụ thuộc.

Để giải quyết bài toán trên, cơ chế Rate Limiting (giới hạn tốc độ truy cập) được triển khai như một chốt chặn biên. Tuy nhiên, các giải pháp Rate Limiting đang vận hành rộng rãi hiện nay bộc lộ hai điểm nghẽn nghiêm trọng:
* **Hạn chế về thuật toán đo đếm:** Các thuật toán kinh điển như Fixed Window Counter gặp phải lỗi nghiêm trọng tại ranh giới thời gian (Boundary Burst), có thể khiến lưu lượng lọt qua gấp 2 lần ngưỡng cấu hình. Trong khi đó, thuật toán Leaky Bucket lại quá cứng nhắc khi triệt tiêu hoàn toàn khả năng chịu tải bùng nổ hợp lệ; còn Sliding Window Log lại đòi hỏi dung lượng bộ nhớ $O(N)$, không thể mở rộng khi số lượng request đạt hàng chục nghìn RPS.
* **Hạn chế về cơ chế ngưỡng tĩnh (Static Threshold):** Hầu hết các kỹ sư hệ thống hiện nay phải thiết lập một ngưỡng cố định (ví dụ: 100 req/s/IP). Cách tiếp cận này dẫn tới hai hệ quả bất cập đối nghịch: (1) Trong giờ cao điểm hợp lệ, hệ thống backend còn dư thừa năng lực CPU nhưng Gateway vẫn thẳng thừng chặn nhầm khách hàng (**Over-blocking / False Positive**); (2) Khi backend gặp trục trặc (chậm cơ sở dữ liệu, nghẽn mạng nội bộ) khiến năng lực giảm còn 30 req/s, Gateway vẫn tiếp tục cho qua 100 req/s, dẫn đến sụp đổ hệ thống (**Under-protection**).

Từ những phân tích trên, đề tài đề xuất việc nghiên cứu và làm chủ thuật toán **Sliding Window Counter** (tối ưu hóa độ chính xác và tài nguyên $O(1)$) kết hợp với cơ chế **ngưỡng động thích ứng (Adaptive Threshold)** dựa trên mô hình điều khiển phản hồi MAPE-K và giải thuật thống kê **EWMA** kết hợp **Rolling Standard Deviation**. Cơ chế này giúp hệ thống tự động học và thích nghi với trạng thái tải thực tế, mang lại tính sẵn sàng tối đa và bảo vệ vững chắc hạ tầng Cloud-Native.

---

### 1.2. Mục tiêu nghiên cứu

Đề tài xác định rõ 3 nhóm mục tiêu cốt lõi:

#### 1.2.1. Mục tiêu về lý thuyết và học thuật
* Nghiên cứu, phân tích toán học và so sánh định lượng các thuật toán Rate Limiting kinh điển: Fixed Window Counter, Leaky Bucket, Token Bucket, Sliding Window Log và Sliding Window Counter; chỉ ra ưu thế vượt trội của phương pháp nội suy tỷ trọng thời gian trong Sliding Window Counter.
* Xây dựng mô hình toán học cho cơ chế thích ứng Adaptive Threshold: kết hợp bộ lọc trung bình trượt có trọng số mũ EWMA (để nắm bắt xu thế tải dài hạn) với độ lệch chuẩn trượt Rolling Sample Standard Deviation (để xác lập dải dung sai biến động ngẫu nhiên) và cơ chế kẹp biên an toàn (Safety Clamping).
* Thiết lập mô hình điều khiển phản hồi tự trị MAPE-K (Monitor - Analyze - Plan - Execute - Knowledge) nhằm chuẩn hóa luồng trao đổi thông tin giữa tầng giám sát, tầng phân tích thuật toán và tầng thực thi Gateway.

#### 1.2.2. Mục tiêu về kỹ thuật và thực nghiệm
* Thiết kế và triển khai hoàn chỉnh hệ thống Rate Limiting trên nền tảng điều phối container Kubernetes theo kiến trúc phi xâm lấn (Non-intrusive Architecture), tuyệt đối không đòi hỏi sửa đổi mã nguồn của ứng dụng nghiệp vụ backend.
* Hiện thực hóa thuật toán Sliding Window Counter phân tán tại tầng Kong API Gateway, sử dụng Redis In-Memory làm kho trạng thái tập trung và thực thi bằng Script Lua nguyên tử (Atomic Execution) nhằm loại trừ hoàn toàn nguy cơ tranh chấp dữ liệu (Race Condition).
* Xây dựng thành phần điều khiển Adaptive Threshold Controller độc lập bằng Python, vận hành định kỳ để thu thập số liệu tải từ Prometheus, tính toán ngưỡng tối ưu và cập nhật động vào Kong Gateway thông qua Kong Admin API.
* Tự động hóa toàn bộ quy trình đóng gói và triển khai hạ tầng bằng Helm Chart chuẩn Kubernetes.

#### 1.2.3. Mục tiêu về kiểm thử và đánh giá đối chuẩn
* Xây dựng 3 kịch bản kiểm thử tải thực tế bằng Apache JMeter: (1) Tải ổn định thông thường (Normal Steady Load), (2) Tải tăng vọt đột ngột (Spike Load / Flash Sale), và (3) Tải tấn công lạm dụng (Stress / Application-layer Attack Simulation).
* Thu thập dữ liệu thực nghiệm và thực hiện đối chuẩn định lượng giữa giải pháp Adaptive Threshold đề xuất với phương pháp Static Threshold truyền thống dựa trên các tiêu chí chuẩn quốc tế: Độ trễ phân vị ($p_{50}, p_{95}, p_{99}$ Latency), Thông lượng tối đa (Throughput), Tỷ lệ từ chối nhầm yêu cầu hợp lệ (False Positive Rate), và Mức độ suy hao tài nguyên hệ thống (CPU/RAM Overhead).

---

### 1.3. Đối tượng và phạm vi nghiên cứu

#### 1.3.1. Đối tượng nghiên cứu
* **Đối tượng lý thuyết:** Các giải thuật kiểm soát dòng lưu lượng mạng (Traffic Shaping & Policing), các mô hình chuỗi thời gian thống kê (EWMA, Rolling Standard Deviation) và lý thuyết vòng lặp điều khiển phản hồi tự trị.
* **Đối tượng công nghệ:** Các thành phần hạ tầng phần mềm Cloud-Native bao gồm: Kubernetes Container Orchestrator, Kong API Gateway (mã nguồn mở), Redis In-Memory Key-Value Store, Prometheus Time-Series Database, Grafana Dashboard và Apache JMeter Performance Testing Engine.

#### 1.3.2. Phạm vi nghiên cứu
* **Phạm vi tầng mạng:** Kiểm soát lưu lượng tại tầng ứng dụng L7 (HTTP/HTTPS RESTful API) thông qua định danh địa chỉ IP nguồn (Client IP-based Rate Limiting).
* **Phạm vi kiến trúc:** Triển khai tại Ingress API Gateway, đóng vai trò là chốt chặn vòng ngoài bảo vệ cụm microservices nội bộ.
* **Phạm vi thuật toán:** Tập trung khai thác giải thuật Sliding Window Counter; cơ chế thích ứng dựa trên phân tích thống kê chuỗi thời gian của lưu lượng RPS, kết hợp trần/sàn bảo vệ.

**Bảng 1.1: Bảng phân loại các đại lượng và tham số cốt lõi trong mô hình đề tài**

| Ký hiệu | Tên chuyên môn | Đơn vị | Ý nghĩa và vai trò trong hệ thống |
| :--- | :--- | :--- | :--- |
| $T$ | Window Duration | Giây (s) | Kích thước độ dài của một cửa sổ thời gian (ví dụ: $1\text{s}$ hoặc $60\text{s}$) |
| $t$ | Current Timestamp | Giây (s) | Thời điểm hiện tại khi request gửi đến hoặc chu kỳ kích hoạt |
| $\text{Count}_{\text{curr}}$ | Current Block Count | Số nguyên | Số lượng request đã được chấp thuận trong khối hiện tại |
| $\text{Count}_{\text{prev}}$ | Previous Block Count | Số nguyên | Số lượng request đã được chấp thuận trong khối liền trước |
| $X(t)$ | Observed Traffic | RPS | Lưu lượng truy cập thực tế quan sát được tại chu kỳ điều khiển $t$ |
| $\text{EWMA}(t)$ | Exponential Moving Avg | RPS | Giá trị trung bình trượt làm mịn biểu thị xu thế tải |
| $\alpha$ | Smoothing Factor | Khoảng $(0, 1]$ | Trọng số suy giảm mũ quyết định độ nhạy của thuật toán EWMA |
| $\text{StdDev}(t)$ | Standard Deviation | RPS | Độ lệch chuẩn trượt phản ánh mức độ biến động ngẫu nhiên |
| $k$ | Tolerance Multiplier | Số thực $> 0$ | Hệ số dung sai độ lệch chuẩn xác lập dải ngưỡng an toàn |
| $\text{Threshold}(t)$ | Calculated Limit | RPS | Ngưỡng giới hạn thích ứng được áp dụng tự động vào Gateway |

---

### 1.4. Phương pháp nghiên cứu

Đề tài áp dụng phương pháp nghiên cứu kết hợp chặt chẽ giữa lý thuyết hàn lâm, kỹ thuật công nghệ và thực nghiệm đo kiểm định lượng:
1. **Phương pháp nghiên cứu tài liệu và mô hình hóa lý thuyết:** Nghiên cứu các công trình khoa học quốc tế, các chuẩn RFC về Rate Limiting và các tài liệu kỹ thuật chuyên sâu từ các tập đoàn công nghệ lớn (Netflix, Google, Lyft, Cloudflare). Từ đó mô hình hóa toán học các giải thuật và xây dựng công thức thích ứng tối ưu.
2. **Phương pháp thiết kế kiến trúc và kỹ nghệ phần mềm:** Áp dụng các mẫu thiết kế Cloud-Native hiện đại: tách biệt hoàn toàn giữa Data Plane (xử lý gói tin tốc độ cao) và Control Plane (tính toán chiến lược thông minh); sử dụng hạ tầng dưới dạng mã (Infrastructure as Code) với Helm Chart.
3. **Phương pháp thực nghiệm mô phỏng và phân tích thống kê:** Xây dựng môi trường thử nghiệm tải khép kín sử dụng Apache JMeter để kích hoạt các đợt traffic đa dạng; thu thập dữ liệu bằng Prometheus với tần suất cao; sử dụng các công cụ phân tích dữ liệu để vẽ biểu đồ và so sánh đối chuẩn hiệu năng.

---

### 1.5. Ý nghĩa khoa học và thực tiễn của đề tài

#### 1.5.1. Ý nghĩa khoa học
* Hệ thống hóa và làm sáng tỏ bản chất toán học của các giải thuật Rate Limiting, đặc biệt là cơ chế nội suy tỷ trọng thời gian của Sliding Window Counter và sai số xấp xỉ của nó.
* Đóng góp một cách tiếp cận mới trong việc xác định ngưỡng Rate Limiting động: thay vì dựa vào các tham số tải tĩnh hoặc các mô hình học máy phức tạp đòi hỏi nhiều tài nguyên, đề tài kết hợp mô hình điều khiển phản hồi MAPE-K với thống kê nhẹ (EWMA + Rolling StdDev), vừa đảm bảo khả năng tự thích ứng vừa triệt tiêu chi phí tính toán trễ.

#### 1.5.2. Ý nghĩa thực tiễn
* Giải pháp được thiết kế hoàn toàn mở và sẵn sàng triển khai thực tế trên các hạ tầng Kubernetes doanh nghiệp, giúp các tổ chức bảo vệ hệ thống trước sự cố nghẽn tải mà không cần đầu tư các phần cứng chuyên dụng đắt đỏ.
* Đặc tính phi xâm lấn (Non-intrusive) giúp các đội ngũ phát triển phần mềm tiết kiệm hàng trăm giờ kỹ sư trong việc tích hợp SDK hoặc sửa đổi mã nguồn của các ứng dụng backend hiện hữu.

---

### 1.6. Cấu trúc tổng thể của bản báo cáo đồ án

Báo cáo đồ án tốt nghiệp được tổ chức chặt chẽ thành 3 phần chính bao gồm 6 chương nội dung:

* **PHẦN 1: TỔNG QUAN ĐỀ TÀI VÀ CƠ SỞ LÝ THUYẾT (Nội dung của đợt nộp báo cáo tiến độ này)**
  * **Chương 1: Tổng quan về đề tài và bài toán nghiên cứu:** Trình bày bối cảnh, lý do chọn đề tài, mục tiêu, đối tượng, phạm vi và phương pháp nghiên cứu.
  * **Chương 2: Cơ sở lý thuyết và công nghệ nghiên cứu:** Đi sâu phân tích các thuật toán Rate Limiting truyền thống, cơ sở toán học của cơ chế Adaptive Threshold, tổng quan các công trình liên quan và hệ sinh thái công nghệ hỗ trợ.
* **PHẦN 2: THIẾT KẾ VÀ HIỆN THỰC HÓA HỆ THỐNG**
  * **Chương 3: Phân tích và thiết kế kiến trúc hệ thống:** Trình bày đặc tả yêu cầu, thiết kế kiến trúc phân tầng trên Kubernetes, thiết kế Data Plane với Script Lua trên Redis và Control Plane với Python Controller.
  * **Chương 4: Hiện thực và triển khai hệ thống:** Trình bày quy trình hiện thực mã nguồn, đóng gói Helm Chart, cấu hình Kong Gateway và thiết lập Dashboard giám sát thời gian thực.
* **PHẦN 3: THỰC NGHIỆM, ĐÁNH GIÁ KẾT QUẢ VÀ KẾT LUẬN**
  * **Chương 5: Thực nghiệm và đánh giá đối chuẩn hiệu năng:** Trình bày thiết lập môi trường, 3 kịch bản kiểm thử Apache JMeter, kết quả đối chuẩn giữa Static và Adaptive Threshold, phân tích siêu tham số và chi phí tài nguyên.
  * **Chương 6: Kết luận và hướng phát triển:** Tổng kết các đóng góp nổi bật, những bài học kinh nghiệm, hạn chế và đề xuất các hướng mở rộng trong tương lai.

---

## CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ NGHIÊN CỨU

### 2.1. Tổng quan bài toán Rate Limiting trong kiến trúc Microservices và Kubernetes

#### 2.1.1. Khái niệm và vai trò của Rate Limiting
Kiểm soát lưu lượng (Rate Limiting) là kỹ thuật định lượng và kiểm soát tốc độ tiếp nhận hoặc xử lý các yêu cầu (requests) của một hệ thống máy tính trong một đơn vị thời gian xác định (thường tính bằng giây hoặc phút). Mục tiêu cốt lõi của Rate Limiting là bảo vệ hệ thống khỏi tình trạng kiệt quệ tài nguyên, duy trì tính ổn định của các thỏa thuận mức dịch vụ (Service Level Agreements - SLA) và ngăn ngừa các nguy cơ an ninh mạng.

Trong mô hình điện toán phân tán, một request gửi tới không chỉ chiếm dụng băng thông mạng mà còn tiêu tốn một phần năng lực tính toán của CPU, dung lượng bộ nhớ RAM, các luồng thực thi trong Thread Pool, và đặc biệt là các kết nối đắt đỏ trong Database Connection Pool. Khi tốc độ request gửi đến vượt quá năng lực phục vụ tối đa (Maximum Service Capacity), hệ thống sẽ rơi vào trạng thái hàng đợi quá tải, dẫn đến hiện tượng trễ bùng nổ (Latency Explosion) và cuối cùng là sự cố sập ứng dụng (Crash).

#### 2.1.2. Thách thức quá tải trong môi trường Cloud-Native
Trong môi trường Kubernetes, các microservice được đóng gói trong các container và vận hành dưới dạng các Pod độc lập. Mặc dù Kubernetes hỗ trợ cơ chế tự động mở rộng theo chiều ngang (Horizontal Pod Autoscaler - HPA), cơ chế này tồn tại độ trễ phản hồi đáng kể (Cool-down delay, thường mất từ 1 đến 3 phút để phát hiện tải, cấp phát node mới, kéo container image và khởi động ứng dụng). Trong khoảng thời gian trễ này, một đợt bùng nổ lưu lượng đột ngột hoàn toàn có thể đánh gục toàn bộ các Pod đang chạy trước khi HPA kịp can thiệp.

Đặc biệt nguy hiểm là hiện tượng sụp đổ dây chuyền (Cascading Failure). Hãy xét một chuỗi phụ thuộc: `API Gateway -> Order Service -> Payment Service -> Database`. Nếu Order Service bị quá tải và phản hồi chậm, API Gateway sẽ phải duy trì hàng ngàn kết nối mở chờ đợi. Khi Thread Pool của Gateway bị cạn kiệt, toàn bộ các dịch vụ độc lập khác (như Product Catalog, User Profile) cũng sẽ bị phong tỏa theo, biến một sự cố nghẽn tải cục bộ thành thảm họa sập toàn bộ hệ thống doanh nghiệp.

#### 2.1.3. Mô hình triển khai tại API Gateway (Non-intrusive Architecture)
Để ngăn chặn triệt để nguy cơ quá tải ngay từ vòng ngoài, giải pháp tối ưu là triển khai Rate Limiting tại tầng biên: Ingress API Gateway. Lợi ích vượt trội của cách tiếp cận này bao gồm:
* **Tuyến phòng thủ vòng ngoài (Edge Defense):** Mọi request vi phạm ngưỡng cho phép sẽ bị chặn đứng ngay tại Gateway và trả về mã lỗi HTTP 429 (Too Many Requests), hoàn toàn không được chuyển tiếp vào mạng nội bộ, bảo tồn 100% tài nguyên CPU và bộ nhớ cho backend.
* **Tính chất phi xâm lấn (Non-intrusive / Separation of Concerns):** Toàn bộ logic bảo vệ được quản lý tập trung tại hạ tầng mạng. Đội ngũ kỹ sư phát triển backend không cần tích hợp các thư viện phức tạp, không phải viết lại code nghiệp vụ, và hoàn toàn độc lập với ngôn ngữ lập trình của các microservices (Java, Python, Go, Node.js...).

---

### 2.2. Phân tích và so sánh các thuật toán Rate Limiting truyền thống

Để thiết kế một cơ chế kiểm soát tối ưu, việc phân tích thấu đáo bản chất thuật toán của các giải pháp truyền thống là bước đi mang tính quyết định.

#### 2.2.1. Thuật toán Fixed Window Counter (Bộ đếm cửa sổ cố định)
**Nguyên lý hoạt động:** Dòng thời gian được chia thành các khối cửa sổ tĩnh liên tiếp có kích thước $T$ (ví dụ: $[00:00, 00:01), [00:01, 00:02)\dots$). Mỗi cửa sổ duy trì một biến đếm nguyên ($\text{Counter}$). Khi một request đến tại thời điểm $t$, hệ thống xác định khóa cửa sổ $\text{Window\_ID} = \lfloor \frac{t}{T} \rfloor$. Nếu $\text{Counter} < L$ (ngưỡng giới hạn), request được chấp nhận và $\text{Counter}$ tăng thêm 1; ngược lại, hệ thống trả về mã lỗi HTTP 429.

> **ĐÁNH GIÁ NGUY CƠ FIXED WINDOW (LỖ HỔNG BOUNDARY BURST):**  
> Nếu kẻ tấn công gửi $L$ request vào 1 giây cuối cùng của cửa sổ 1 (thời điểm 00:00:59) và tiếp tục gửi thêm $L$ request vào 1 giây đầu tiên của cửa sổ 2 (thời điểm 00:01:00), cả $2L$ request này đều được coi là hợp lệ theo nguyên lý Fixed Window. Kết quả là trong khoảng thời gian vỏn vẹn 2 giây, hệ thống phải gánh chịu lưu lượng gấp đôi ngưỡng thiết kế ($2L$ requests), đủ để làm tê liệt các dịch vụ backend mỏng manh.

#### 2.2.2. Thuật toán Leaky Bucket (Thùng rò rỉ)
**Nguyên lý hoạt động:** Mô phỏng hình ảnh một chiếc thùng đáy thủng có dung tích chứa tối đa là $C$. Mọi request gửi đến được đổ vào thùng (tương ứng hàng đợi FIFO). Tại đáy thùng, các request "rò rỉ" ra ngoài để chuyển cho backend xử lý với một tốc độ không đổi $r$ (requests/giây). Nếu thùng đầy (hàng đợi vượt quá dung tích $C$), các request mới đến sẽ tràn ra ngoài và bị hủy bỏ lập tức.
* **Ưu điểm:** Làm phẳng lưu lượng tuyệt đối (Traffic Smoothing), bảo đảm backend chỉ tiếp nhận tải với một tốc độ hoàn toàn cố định, loại bỏ triệt để mọi biến động.
* **Nhược điểm nghiêm trọng:** Triệt tiêu hoàn toàn khả năng chịu tải bùng nổ hợp lệ (Burst Tolerance). Ngay cả khi backend đang hoàn toàn rỗi tài nguyên, một nhóm request hợp lệ gửi cùng lúc vẫn bị ép phải xếp hàng đợi rò rỉ dần, gây ra sự gia tăng nhân tạo vô lý cho thời gian trễ phản hồi (High Queuing Latency).

#### 2.2.3. Thuật toán Token Bucket (Thùng thẻ bài)
**Nguyên lý hoạt động:** Một thùng chứa có dung tích tối đa là $B$ token. Một quy trình định kỳ bơm token vào thùng với tốc độ không đổi là $R$ token/giây; nếu thùng đầy, token mới sẽ bị bỏ đi. Khi một request gửi đến, nó phải rút 1 token ra khỏi thùng để được quyền đi tiếp vào backend; nếu thùng hết token, request bị từ chối ngay lập tức.
* **Ưu điểm:** Cho phép xử lý các đợt bùng nổ lưu lượng hợp lệ trong giới hạn dung lượng thùng $B$, đồng thời vẫn bảo đảm tốc độ trung bình dài hạn không vượt quá $R$ token/giây.
* **Hạn chế trong môi trường phân tán:** Để vận hành Token Bucket trên nhiều replica của Gateway, hệ thống phải lưu timestamp lần nạp token cuối cùng và số lượng token hiện có lên Redis. Mỗi request đòi hỏi thực hiện chuỗi thao tác Đọc - Tính toán số token mới sinh - Trừ token - Ghi lại (Read-Modify-Write). Thao tác này đòi hỏi khóa phân tán hoặc Script Lua phức tạp, tạo áp lực tính toán rất lớn lên CPU của Redis khi thông lượng đạt hàng chục ngàn RPS.

#### 2.2.4. Thuật toán Sliding Window Log (Nhật ký cửa sổ trượt)
**Nguyên lý hoạt động:** Hệ thống ghi lại chính xác mốc thời gian (timestamp) của từng request được chấp thuận vào một cấu trúc danh sách có thứ tự (như Redis Sorted Set - ZSET). Khi một request mới đến tại thời điểm $t$, thuật toán thực hiện: (1) Xóa toàn bộ các bản ghi timestamp cũ hơn thời điểm $(t - T)$; (2) Đếm tổng số timestamp còn lại trong khoảng $[t - T, t]$; (3) Nếu số lượng nhỏ hơn ngưỡng $L$, ghi nhận timestamp mới và cho qua, ngược lại từ chối.
* **Ưu điểm:** Đạt độ chính xác tuyệt đối 100%, loại bỏ hoàn toàn lỗi ranh giới thời gian.
* **Hạn chế bộ nhớ:** Độ phức tạp không gian là $O(N)$, với $N$ là tổng số lượng request trong cửa sổ. Nếu một API tiếp nhận 100.000 requests/phút, hệ thống phải lưu trữ 100.000 phần tử trong RAM cho mỗi địa chỉ IP. Điều này sẽ nhanh chóng làm cạn kiệt bộ nhớ Redis khi phục vụ hàng triệu người dùng đồng thời.

#### 2.2.5. Thuật toán Sliding Window Counter (Giải pháp đề xuất của đề tài)
Nhận thấy các hạn chế cố hữu của các giải thuật trên, đề tài lựa chọn thuật toán **Sliding Window Counter** (Bộ đếm cửa sổ trượt). Đây là giải pháp lai kết hợp giữa tính gọn nhẹ tài nguyên của Fixed Window và độ chính xác của Sliding Window Log thông qua nguyên lý nội suy tỷ trọng thời gian (Time-Window Interpolation).

**Nguyên lý toán học:** Giả định rằng lưu lượng trong cửa sổ liền trước phân bố đều theo thời gian. Khi một request đến tại thời điểm $t$ thuộc cửa sổ hiện tại có độ dài $T$, vị trí tương đối của thời điểm $t$ so với mốc bắt đầu cửa sổ $t_{\text{start}}$ được xác định. Số lượng request ước tính nằm trọn vẹn trong khoảng cửa sổ trượt $[t - T, t]$ được tính theo công thức nội suy:

$$\text{Count}_{\text{sliding}} = \text{Count}_{\text{current}} + \text{Count}_{\text{previous}} \times \left(1 - \frac{t - t_{\text{start}}}{T}\right)$$

Trong đó:
* $\text{Count}_{\text{current}}$: Số lượng request đã được chấp thuận trong cửa sổ hiện tại.
* $\text{Count}_{\text{previous}}$: Tổng số lượng request đã được chấp thuận trong cửa sổ liền trước.
* $\left(1 - \frac{t - t_{\text{start}}}{T}\right)$: Hệ số suy giảm trọng số (Time Decay Weight) đại diện cho phần diện tích thời gian của cửa sổ trước chồng lấn vào cửa sổ trượt.

* **Đặc tính hiệu năng:** Độ phức tạp thời gian là $O(1)$ và độ phức tạp không gian là $O(1)$ cho mỗi IP (chỉ cần lưu đúng 2 số nguyên đại diện cho 2 block).
* **Độ chính xác:** Các nghiên cứu và thực nghiệm công nghiệp của Cloudflare chỉ ra rằng sai số tối đa của phương pháp nội suy này chỉ dao động quanh mức ~5% đối với các đợt biến động bất thường, hoàn toàn chấp nhận được trong kiểm soát lưu lượng thực tế đổi lại sự tối ưu tuyệt đối về hiệu năng bộ nhớ.

#### 2.2.6. Bảng so sánh tổng hợp các giải thuật Rate Limiting

**Bảng 2.1: Bảng so sánh tổng hợp các giải thuật Rate Limiting kinh điển**

| Tiêu chí đánh giá | Fixed Window | Leaky Bucket | Token Bucket | Sliding Window Log | Sliding Window Counter |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Độ phức tạp thời gian** | $O(1)$ | $O(1)$ | $O(1)$ | $O(\log N)$ | $O(1)$ |
| **Độ phức tạp không gian** | $O(1)$ | $O(C)$ | $O(1)$ | $O(N)$ - Tốn RAM | $O(1)$ - Tối ưu |
| **Chính xác tại ranh giới** | Rất kém (Lỗi x2) | Tốt | Tốt | Tuyệt đối (100%) | Rất tốt (~95%) |
| **Dung sai lưu lượng Burst** | Có (nhưng lỗi) | Không (Làm phẳng) | Có (trong biên $B$) | Có | Có (chính xác) |
| **Đồng bộ phân tán** | Rất đơn giản | Phức tạp | Trung bình / Cao | Rất nặng Redis | Đơn giản & Nhẹ |
| **Áp dụng thực tiễn** | Hạn chế | Traffic shaping | API Gateway | Ít dùng (tốn RAM) | Chuẩn Cloud-Native |

---

### 2.3. Cơ chế xác định ngưỡng: Static Threshold vs. Adaptive Threshold

#### 2.3.1. Hạn chế của cơ chế ngưỡng tĩnh (Static Threshold)
Trong đại đa số các hệ thống hiện tại, ngưỡng giới hạn tốc độ $L$ được cấu hình thủ công dưới dạng một hằng số cố định (ví dụ: $\text{limit} = 100 \text{ RPS/IP}$). Cách tiếp cận này bộc lộ sự bất lực hoàn toàn trước tính chất động của môi trường Cloud-Native:
* **Rủi ro chặn nhầm (Over-blocking / False Positive):** Vào các đợt sự kiện khuyến mãi lớn, lượng truy cập từ các khách hàng thân thiết tăng đột biến. Khi đó, tài nguyên của cụm Kubernetes vẫn đang rất dồi dào (CPU chỉ 30%), nhưng hệ thống Gateway lại chặn đứng các request này bằng lỗi HTTP 429 chỉ vì vượt qua ngưỡng tĩnh cứng nhắc, gây tổn thất doanh thu trực tiếp cho doanh nghiệp.
* **Rủi ro bảo vệ thiếu (Under-protection):** Khi một dịch vụ cơ sở dữ liệu phía sau gặp sự cố nghẽn khóa (Deadlock) hoặc suy giảm hiệu năng, khả năng chịu tải của backend có thể tụt từ 100 RPS xuống còn 30 RPS. Lúc này, Gateway vẫn duy trì ngưỡng tĩnh 100 RPS, tiếp tục cho phép 100 RPS đổ dồn vào một dịch vụ chỉ xử lý được 30 RPS, dẫn tới sập hoàn toàn hệ thống.

#### 2.3.2. Nguyên lý ngưỡng động thích ứng (Adaptive Threshold)
Để khắc phục triệt để nghịch lý trên, giải pháp Adaptive Threshold biến ngưỡng giới hạn thành một hàm biến thiên theo thời gian: $\text{Threshold} = f(t)$. Hệ thống liên tục quan sát lưu lượng thực tế, đo lường độ phân tán và tự động nâng hoặc hạ ngưỡng bảo vệ tương ứng với năng lực thực tế của hệ thống tại từng thời điểm.

**Bảng 2.2: Bảng so sánh cơ chế ngưỡng tĩnh (Static) và ngưỡng thích ứng (Adaptive)**

| Đặc tính so sánh | Cơ chế ngưỡng tĩnh (Static) | Cơ chế ngưỡng thích ứng (Adaptive) |
| :--- | :--- | :--- |
| **Cơ chế xác định ngưỡng** | Cấu hình thủ công cứng trong file YAML | Tự động tính toán liên tục theo thời gian thực |
| **Khả năng thích ứng biến động tải** | Hoàn toàn không có, cứng nhắc | Rất linh hoạt, tự động mở rộng dải ngưỡng |
| **Rủi ro từ chối nhầm (False Positive)** | Rất cao vào giờ cao điểm / flash sales | Rất thấp, tự động dung sai cho burst hợp lệ |
| **Khả năng bảo vệ khi suy thoái** | Kém, dễ để lọt tải gây sập hệ thống | Tốt, tự động hạ ngưỡng bảo vệ theo trần an toàn |
| **Chi phí quản trị vận hành** | Tốn nhiều công sức tinh chỉnh thủ công | Tự vận hành (Zero-touch Configuration) |

---

### 2.4. Cơ sở toán học của cơ chế thích ứng và mô hình điều khiển phản hồi

#### 2.4.1. Mô hình điều khiển tự trị MAPE-K
Hệ thống thích ứng trong đề tài được chuẩn hóa kiến trúc dựa trên mô hình vòng lặp điều khiển tự trị nổi tiếng **MAPE-K** (Monitor - Analyze - Plan - Execute - Knowledge) do tập đoàn IBM đề xuất:
* **M (Monitor - Thu thập):** Adaptive Threshold Controller định kỳ truy vấn Prometheus để lấy giá trị lưu lượng thực tế $X(t)$ được đẩy lên từ Kong Gateway.
* **A (Analyze - Phân tích):** Bộ điều khiển áp dụng công thức EWMA để lọc nhiễu và tính toán độ lệch chuẩn Rolling StdDev trên cửa sổ mẫu lịch sử gần nhất.
* **P (Plan - Lập kế hoạch):** Tính toán ngưỡng lý thuyết và chạy qua bộ lọc kẹp biên an toàn (Safety Clamping) để xác định giá trị $\text{Threshold}(t)$ tối ưu.
* **E (Execute - Thực thi):** Gọi trực tiếp Kong Admin API để cập nhật tức thì cấu hình Rate Limiting mới xuống các Gateway Pod.
* **K (Knowledge - Tri thức):** Lưu trữ lịch sử chuỗi thời gian, các siêu tham số cấu hình và các trạng thái học được của hệ thống.

#### 2.4.2. Thuật toán trung bình trượt có trọng số mũ EWMA
Để theo dõi xu hướng biến động của lưu lượng truy cập mà không bị tác động quá mức bởi các đột biến ngẫu nhiên nhất thời (noise), đề tài sử dụng bộ lọc trung bình trượt có trọng số mũ **EWMA** (Exponentially Weighted Moving Average). Công thức toán học đệ quy được định nghĩa như sau:

$$\text{EWMA}(t) = \alpha \times X(t) + (1 - \alpha) \times \text{EWMA}(t - 1)$$

Trong đó:
* $X(t)$: Giá trị lưu lượng thực tế đo được tại chu kỳ điều khiển $t$ (tính bằng RPS).
* $\text{EWMA}(t - 1)$: Giá trị trung bình trượt đã tính ở chu kỳ liền trước.
* $\alpha$: Hệ số làm mịn (Smoothing Factor) nằm trong khoảng $(0, 1]$.

**Ý nghĩa của hệ số $\alpha$:** $\alpha$ quyết định tốc độ suy giảm trọng số của các quan sát trong quá khứ. Nếu $\alpha$ lớn (tiến gần 1), mô hình phản ứng cực kỳ nhanh nhạy với biến động tức thời nhưng dễ bị ảnh hưởng bởi nhiễu. Ngược lại, nếu $\alpha$ nhỏ (tiến gần 0), mô hình có quán tính cao, phản ánh xu hướng dài hạn mượt mà nhưng phản ứng chậm trước các thay đổi thực sự.

#### 2.4.3. Phân tích độ biến động với độ lệch chuẩn trượt (Rolling Standard Deviation)
Chỉ sử dụng giá trị trung bình EWMA là chưa đủ, bởi vì lưu lượng mạng luôn có dao động tự nhiên quanh mức trung bình. Để xác lập một khoảng dung sai an toàn, hệ thống tính toán độ lệch chuẩn mẫu hiệu chỉnh (Sample Standard Deviation) trên một cửa sổ $W$ mẫu quan sát gần nhất:

$$\text{StdDev}_W(t) = \sqrt{\frac{1}{W - 1} \sum_{i=0}^{W-1} \left(X(t - i) - \overline{X}_W(t)\right)^2}$$

Trong đó:
* $W$: Kích thước cửa sổ trượt lịch sử (ví dụ: $W = 10$ mẫu chu kỳ).
* $\overline{X}_W(t)$: Giá trị trung bình số học của $W$ mẫu lưu lượng gần nhất.
* $\text{StdDev}_W(t)$: Độ lệch chuẩn phản ánh mức độ phân tán và biến động ngẫu nhiên của tải.

#### 2.4.4. Công thức tính toán ngưỡng thích ứng và bộ kẹp biên an toàn (Safety Clamping)
Kết hợp xu hướng trung bình dài hạn (EWMA) và độ biến động ngẫu nhiên (StdDev), ngưỡng giới hạn tính toán lý thuyết được xác định:

$$\text{Threshold}_{\text{raw}}(t) = \text{EWMA}(t) + k \times \text{StdDev}_W(t)$$

Hệ số $k$ (Tolerance Multiplier) đóng vai trò xác lập khoảng tin cậy thống kê (theo nguyên lý phân phối chuẩn, $k = 2$ tương ứng vùng tin cậy xấp xỉ 95%, $k = 3$ tương ứng 99.7%).

Tuy nhiên, trong các tình huống cực đoan (như hệ thống vừa khởi động khi chưa có traffic, hoặc khi xảy ra tấn công ồ ạt kéo dài làm thổi phồng cả EWMA lẫn StdDev), giá trị $\text{Threshold}_{\text{raw}}$ có thể bị trượt ra ngoài ranh giới cho phép. Do đó, đề tài thiết kế một bộ kẹp biên an toàn 2 đầu (Safety Clamping):

$$\text{Threshold}(t) = \max\left(\text{Threshold}_{\min}, \min\left(\text{Threshold}_{\max}, \text{Threshold}_{\text{raw}}(t)\right)\right)$$

Trong đó:
* $\text{Threshold}_{\min}$: Ngưỡng sàn bảo vệ tối thiểu, bảo đảm rằng hệ thống không bao giờ tự động hạ ngưỡng xuống quá thấp làm nghẽn dịch vụ người dùng cơ bản.
* $\text{Threshold}_{\max}$: Ngưỡng trần bảo vệ tuyệt đối, được tính toán dựa trên giới hạn chịu tải tới hạn của hạ tầng phần cứng backend (CPU/Database), bảo đảm không một đợt tấn công nào có thể đẩy ngưỡng vượt quá năng lực phục vụ tối đa.

---

### 2.5. Tổng quan các công trình nghiên cứu và giải pháp liên quan (Related Work)

Để khẳng định vị trí học thuật và đóng góp mới của đề tài, các giải pháp công nghiệp và học thuật tiêu biểu trên thế giới được khảo cứu và đối chiếu:

#### 2.5.1. Lyft / Envoy Rate Limit Service
Envoy Proxy cung cấp một dịch vụ Rate Limit ngoài băng giao tiếp qua giao thức gRPC. Mặc dù hỗ trợ kiến trúc phân tán rất tốt và tích hợp sâu với Service Mesh (Istio), giải pháp của Lyft hoàn toàn dựa trên các tập luật cấu hình tĩnh (Static Descriptor Rules). Quản trị viên phải định nghĩa thủ công giới hạn cho từng loại request, do đó hoàn toàn không có khả năng tự động thích ứng với trạng thái tải thực tế.

#### 2.5.2. Netflix Concurrency Limits
Năm 2018, Netflix giới thiệu thư viện Concurrency Limits áp dụng các thuật toán điều khiển tắc nghẽn của giao thức TCP (như TCP Vegas và Gradient Algorithm) để tự động điều chỉnh số lượng luồng đồng thời dựa trên thời gian trễ khứ hồi RTT (Round Trip Time). Khi RTT tăng cao (dấu hiệu backend bắt đầu nghẽn), thuật toán sẽ chủ động hạ giới hạn kết nối.
* **Hạn chế so với đề tài:** Giải pháp của Netflix mang tính chất **xâm lấn (Intrusive)**, đòi hỏi phải tích hợp trực tiếp thư viện Java/gRPC vào từng microservice, không thể áp dụng cho các hệ sinh thái đa ngôn ngữ hoặc các ứng dụng đóng kín mã nguồn.

#### 2.5.3. Google SRE Client-Side Adaptive Throttling
Trong cuốn cẩm nang kỹ nghệ độ tin cậy Site Reliability Engineering (SRE), các kỹ sư Google đề xuất kỹ thuật Adaptive Throttling tại phía Client. Client tự động tính toán xác suất loại bỏ request dựa trên tỷ lệ giữa số request gửi đi và số request được backend chấp nhận thành công:

$$P_{\text{drop}} = \max\left(0, \frac{\text{requests} - K \times \text{accepts}}{\text{requests} + 1}\right)$$

* **Hạn chế so với đề tài:** Giải pháp này hoàn toàn phụ thuộc vào sự tuân thủ tự nguyện của Client. Nó hoàn toàn vô hiệu trước các cuộc tấn công DDoS, botnet độc hại hoặc các client bên ngoài không nằm dưới quyền kiểm soát của tổ chức.

#### 2.5.4. Bảng đối chiếu các công trình liên quan và tính mới của đề tài

**Bảng 2.3: Bảng đối chuẩn các công trình liên quan trên thế giới và đề tài đề xuất**

| Giải pháp / Công trình | Vị trí triển khai | Cơ chế xác định ngưỡng | Ưu điểm nổi bật | Hạn chế so với đề tài |
| :--- | :--- | :--- | :--- | :--- |
| **Envoy Rate Limit (Lyft)** | Ingress / Service Mesh | Static Rules (Cấu hình cứng) | Phân tán tốt, chuẩn gRPC | Ngưỡng tĩnh, không thích ứng |
| **Cloudflare / AWS Gateway** | Cloud Edge / CDN | Static Tiered Limits | Chịu tải toàn cầu rất lớn | Đóng kín, chi phí rất cao |
| **Netflix Concurrency Limits** | Client SDK / Inside Service | Adaptive TCP Vegas (Latency) | Tự động hạ ngưỡng theo RTT | Xâm lấn, phải sửa code dịch vụ |
| **Google SRE Throttling** | Client Library | Client Drop Probability | Giảm tải hiệu quả cho backend | Vô hiệu trước client độc hại/DDoS |
| **Đề tài đề xuất** | Kong API Gateway + K8s | Feedback Loop (EWMA + StdDev) | Phi xâm lấn, bảo vệ tại biên | Độ trễ chu kỳ phản hồi 10-15s |

> **TÍNH MỚI VÀ ĐÓNG GÓP HỌC THUẬT CỦA ĐỀ TÀI:**
> 1. **Kiến trúc bảo vệ biên phi xâm lấn (Non-intrusive Edge Defense):** Kết hợp kiểm soát lưu lượng tại Ingress Gateway với vòng lặp điều khiển ngoài băng, bảo vệ toàn diện hệ thống mà không cần sửa đổi bất kỳ dòng mã nào của ứng dụng nghiệp vụ.
> 2. **Thuật toán thích ứng hai tham số tối ưu tài nguyên:** Kết hợp cả xu thế dài hạn ($\text{EWMA}$) và độ biến động ngẫu nhiên ($\text{Rolling StdDev}$) kèm kẹp biên an toàn, phân biệt chính xác giữa đột biến tải hợp lệ (Flash Crowd) và tấn công bất thường với chi phí tính toán $O(1)$.

---

### 2.6. Hệ sinh thái công nghệ nghiên cứu và triển khai

Để hiện thực hóa giải pháp thành một hệ thống hoàn chỉnh có tính ứng dụng cao, đề tài đã lựa chọn và làm chủ một hệ sinh thái công nghệ Cloud-Native chuẩn mực:
1. **Nền tảng điều phối cụm Kubernetes (K8s):** Đóng vai trò là nền tảng hạ tầng cốt lõi, quản lý vòng đời, phân bổ tài nguyên, điều phối mạng nội bộ và hỗ trợ tự động mở rộng Pod.
2. **Kong API Gateway:** Cổng ngõ API Gateway mã nguồn mở hàng đầu thế giới được xây dựng trên nền tảng Nginx và OpenResty/Lua, đạt thông lượng xử lý cực cao với độ trễ micro-giây. Kong cung cấp sẵn kiến trúc Plugin cho phép can thiệp vào vòng đời xử lý request HTTP.
3. **Cơ sở dữ liệu bộ nhớ In-Memory Redis:** Lưu trữ trạng thái các bộ đếm Sliding Window Counter tập trung. Nhờ cấu trúc dữ liệu tối ưu trong RAM và khả năng thực thi Script Lua đơn luồng nguyên tử, Redis giải quyết triệt để bài toán đồng bộ trạng thái khi Kong Gateway chạy nhiều bản sao (Multi-replica).
4. **Hệ thống giám sát Prometheus & Grafana:** Prometheus liên tục cào (scrape) các số liệu thống kê lưu lượng từ Kong Gateway theo định dạng Time-Series. Grafana cung cấp giao diện trực quan hóa thời gian thực về lưu lượng truy cập và ngưỡng thích ứng.
5. **Công cụ kiểm thử tải Apache JMeter:** Bộ công cụ mã nguồn mở tiêu chuẩn công nghiệp dùng để thiết kế và thực thi các kịch bản kiểm thử tải đa luồng, mô phỏng chính xác hành vi của hàng ngàn người dùng đồng thời.

**Bảng 2.4: Bảng thông số kỹ thuật và vai trò của các công nghệ thành phần**

| Thành phần | Công nghệ sử dụng | Vai trò trong hệ thống | Phiên bản / Đặc tả |
| :--- | :--- | :--- | :--- |
| **Container Orchestrator** | Kubernetes | Điều phối hạ tầng, quản lý Pods, mạng và dịch vụ | v1.28+ |
| **Ingress API Gateway** | Kong Gateway | Thực thi Rate Limiting tại tầng biên, tiếp nhận traffic | v3.6+ (OpenResty) |
| **Central State Store** | Redis In-Memory | Lưu trữ bộ đếm cửa sổ trượt tập trung, chạy Script Lua | v7.2+ |
| **Adaptive Controller** | Python 3.11+ | Hiện thực vòng lặp MAPE-K, tính toán EWMA & StdDev | Tự phát triển (Custom) |
| **Metrics Collector** | Prometheus | Thu thập và lưu trữ số liệu chuỗi thời gian của Gateway | v2.45+ |
| **Visualization** | Grafana | Trực quan hóa dashboard lưu lượng và ngưỡng thích ứng | v10.0+ |
| **Load Generator** | Apache JMeter | Tạo tải kiểm thử theo kịch bản Normal, Spike, Attack | v5.6+ |

---

### 2.7. Tóm tắt nội dung Phần 1 và định hướng Phần 2

Chương 1 và Chương 2 thuộc Phần 1 của đồ án đã hoàn thành trọn vẹn các mục tiêu nghiên cứu lý thuyết:
* Làm rõ tính cấp thiết của bài toán kiểm soát lưu lượng thích ứng trong môi trường Cloud-Native Kubernetes.
* Phân tích, chứng minh toán học và đối sánh toàn diện 5 giải thuật Rate Limiting kinh điển, khẳng định ưu thế vượt trội về hiệu năng và độ chính xác của Sliding Window Counter.
* Xây dựng nền tảng toán học vững chắc cho cơ chế Adaptive Threshold dựa trên mô hình điều khiển MAPE-K kết hợp bộ lọc EWMA, Rolling StdDev và cơ chế kẹp biên an toàn.
* Khảo cứu sâu sắc các công trình nghiên cứu trên thế giới, chỉ rõ tính mới và các đóng góp học thuật của đề tài.
* Xác lập và làm chủ hệ sinh thái công nghệ Cloud-Native phục vụ triển khai.

Những kết quả nghiên cứu lý thuyết trong Phần 1 là cơ sở khoa học trực tiếp để bước vào thực hiện **PHẦN 2: THIẾT KẾ VÀ HIỆN THỰC HÓA HỆ THỐNG**, với trọng tâm là thiết kế chi tiết kiến trúc phân tầng, lập trình Script Lua nguyên tử trên Redis, xây dựng mã nguồn Adaptive Threshold Controller bằng Python và tự động hóa triển khai bằng Helm Chart.

---

## TÀI LIỆU THAM KHẢO PHẦN 1

1. **Beyer, B., Jones, C., Petoff, J., & Murphy, N. R. (2016).** *Site Reliability Engineering: How Google Runs Production Systems*. O'Reilly Media, Inc. (Chương 21: Addressing Cascading Failures).
2. **Netflix Technology Blog (2018).** *Performance Under Load: Adaptive Concurrency Limits*. Netflix Open Source Software.
3. **Lyft Engineering (2017).** *Announcing Envoy Rate Limit Service*. Lyft Technology Blog.
4. **Cloudflare Engineering (2020).** *How We Built Rate Limiting Capable of Handling Billions of Requests per Day*. Cloudflare Blog.
5. **Kephart, J. O., & Chess, D. M. (2003).** *The Vision of Autonomic Computing*. IEEE Computer, 36(1), 41-50. (Nền tảng mô hình MAPE-K).
6. **Hunter, J. S. (1986).** *The Exponentially Weighted Moving Average*. Journal of Quality Technology, 18(4), 203-210.
7. **Burns, B., Grant, B., Oppenheimer, D., Brewer, E., & Wilkes, J. (2016).** *Borg, Omega, and Kubernetes*. Communications of the ACM, 59(5), 50-57.
8. **Kong Inc. (2024).** *Kong Gateway Documentation: Rate Limiting Advanced Plugin Architecture*. Kong Docs Official.
9. **Redis Ltd. (2024).** *Redis Programmability and Lua Scripting: Atomicity and Performance*. Redis Official Documentation.
10. **Apache Software Foundation (2024).** *Apache JMeter User's Manual: Distributed Load Testing and Component Reference*.
