# Nghiên cứu và Triển khai Thuật toán Sliding Window kết hợp Cơ chế Adaptive Threshold cho Hệ thống Rate Limiting trên Kubernetes

> **English Title:** *Research and Implementation of a Sliding Window Algorithm Combined with Adaptive Threshold for Rate Limiting Systems on Kubernetes*

---

## 1. Tổng quan đề tài

Đề tài giải quyết bài toán kiểm soát lưu lượng truy cập (**Rate Limiting**) tại tầng biên (**Ingress API Gateway**) cho kiến trúc Microservices trên nền tảng **Kubernetes**, kết hợp hai cơ chế cốt lõi:
1. **Data Plane — Phân tán với Sliding Window Counter:** Thực thi tại tầng **Kong API Gateway** kết hợp **Redis** (In-Memory State Store) nhằm khắc phục triệt để lỗi nhân đôi lưu lượng tại ranh giới thời gian (*Boundary Burst*) của Fixed Window và tối ưu hóa chi phí bộ nhớ $O(1)$ so với Sliding Window Log.
2. **Control Plane — Điều chỉnh ngưỡng động (Adaptive Threshold):** Vận hành theo vòng lặp điều khiển phản hồi tự trị **MAPE-K** (*Monitor - Analyze - Plan - Execute - Knowledge*). Bộ điều khiển (**Adaptive Controller**) định kỳ thu thập lưu lượng thực tế từ **Prometheus**, tính toán xu hướng bằng **EWMA** (*Exponentially Weighted Moving Average*) kết hợp độ biến động **Rolling Standard Deviation** và kẹp biên an toàn (**Safety Clamping**):
   $$\text{Threshold}_{\text{raw}}(t) = \text{EWMA}(t) + k \cdot \text{StdDev}_W(t)$$
   $$\text{Threshold}(t) = \min\Big(\text{Threshold}_{\max}, \; \max\big(\text{Threshold}_{\min}, \; \text{Threshold}_{\text{raw}}(t)\big)\Big)$$
3. **Tính chất phi xâm lấn (Non-intrusive Architecture):** Tách biệt hoàn toàn logic bảo vệ tại tầng hạ tầng mạng, không yêu cầu sửa đổi mã nguồn của ứng dụng Backend (Spring Boot).

---

## 2. Cấu trúc thư mục toàn diện (Full Project Skeleton)

```text
Đề tài nghiên cứu/
├── README.md                                            # [ĐÃ CÓ] Tổng quan dự án, cấu trúc & lộ trình triển khai
│
├── docs/                                                # 1. TÀI LIỆU NGHIÊN CỨU & BÁO CÁO ĐỒ ÁN
│   ├── Rate_Limiting.md                                 # [ĐÃ CÓ] Đề cương đề tài (Bản Markdown)
│   ├── Rate_Limiting.docx                               # [ĐÃ CÓ] Đề cương đề tài (Bản Word)
│   ├── De_Tai_Nghien_Cuu_Rate_Limiting.md               # [ĐÃ CÓ] Tài liệu thiết kế kỹ thuật tổng thể 3 chương
│   ├── Bao_Cao_Tien_Do_Phan_1.md                        # [ĐÃ CÓ] Báo cáo Phần 1: Tổng quan & Cơ sở lý thuyết (Chương 1, 2)
│   ├── Bao_Cao_Tien_Do_Phan_2.md                        # [KHUNG] Báo cáo Phần 2: Thiết kế & Hiện thực hóa hệ thống (Chương 3, 4)
│   ├── Bao_Cao_Tien_Do_Phan_3.md                        # [KHUNG] Báo cáo Phần 3: Thực nghiệm, Đánh giá & Kết luận (Chương 5, 6)
│   └── references/
│       └── Đồ án_Báo cáo_A10.docx                       # [ĐÃ CÓ] Báo cáo mẫu tham khảo định dạng trình bày
│
├── rate-limit-demo-api/                                 # 2. BACKEND MICROSERVICE ĐƯỢC BẢO VỆ (Spring Boot 4 / Java 21)
│   ├── Dockerfile                                       # [ĐÃ CÓ] Đóng gói container image cho Backend API
│   ├── pom.xml                                          # [ĐÃ CÓ] Cấu hình Maven (WebMVC, Actuator)
│   └── src/
│       ├── main/java/com/example/ratelimit/
│       │   ├── RateLimitDemoApiApplication.java         # [ĐÃ CÓ] Main class Spring Boot
│       │   └── controller/TestController.java           # [ĐÃ CÓ] Endpoint /api/hello & /api/load-test
│       └── main/resources/application.properties        # [ĐÃ CÓ] Cấu hình port 8080 & Actuator probes
│
├── adaptive-controller/                                 # 3. CONTROL PLANE: ADAPTIVE THRESHOLD CONTROLLER (Python MAPE-K)
│   ├── Dockerfile                                       # [KHUNG] Đóng gói image cho Python Controller
│   ├── requirements.txt                                 # [KHUNG] Thư viện phụ thuộc (requests, prometheus-client...)
│   ├── scripts/
│   │   └── sliding_window_counter.lua                   # [KHUNG] Script Lua nguyên tử thực thi Sliding Window trên Redis
│   ├── src/
│   │   ├── __init__.py                                  # [KHUNG] Package init
│   │   ├── config.py                                    # [KHUNG] Quản lý siêu tham số (ALPHA, K_FACTOR, WINDOW_SIZE, MIN/MAX)
│   │   ├── prometheus_client.py                         # [KHUNG] Pha Monitor: Truy vấn PromQL lấy RPS thời gian thực
│   │   ├── ewma_calculator.py                           # [KHUNG] Pha Analyze & Plan: Tính EWMA, Rolling StdDev & Clamping
│   │   ├── kong_updater.py                              # [KHUNG] Pha Execute: Gọi Kong Admin API cập nhật ngưỡng động
│   │   ├── metrics_exporter.py                          # [KHUNG] Xuất metric ngưỡng hiện tại (Current_Threshold) cho Grafana
│   │   └── main.py                                      # [KHUNG] Vòng lặp điều khiển chính (MAPE-K Control Loop)
│   └── tests/
│       └── test_ewma_calculator.py                      # [KHUNG] Unit test kiểm chứng công thức toán học EWMA & StdDev
│
├── k8s/                                                 # 4. KUBERNETES MANIFESTS (Namespace: rate-limit)
│   ├── namespace.yaml                                   # [KHUNG] Khởi tạo namespace rate-limit
│   ├── backend/
│   │   ├── deployment.yaml                              # [ĐÃ CÓ] Deployment cho rate-limit-demo-api
│   │   └── service.yaml                                 # [ĐÃ CÓ] ClusterIP Service (port 8080)
│   ├── redis/
│   │   ├── deployment.yaml                              # [ĐÃ CÓ] Deployment Redis v7.4-alpine
│   │   └── service.yaml                                 # [ĐÃ CÓ] ClusterIP Service (port 6379)
│   ├── kong/
│   │   ├── configmap.yaml                               # [KHUNG] ConfigMap đóng gói kong.yml
│   │   ├── kong.yml                                     # [ĐÃ CÓ] Declarative config cho Route & Rate Limiting Plugin
│   │   ├── deployment.yaml                              # [ĐÃ CÓ] Deployment Kong Gateway v3.9.4
│   │   └── service.yaml                                 # [ĐÃ CÓ] NodePort Proxy (30080) & ClusterIP Admin (8001)
│   └── controller/
│       ├── configmap.yaml                               # [KHUNG] ConfigMap chứa siêu tham số thuật toán
│       ├── deployment.yaml                              # [KHUNG] Deployment cho Adaptive Threshold Controller
│       └── service.yaml                                 # [KHUNG] Service expose metrics của Controller cho Prometheus
│
├── helm/                                                # 5. ĐÓNG GÓI TỰ ĐỘNG HÓA TRIỂN KHAI (Helm Chart)
│   └── adaptive-rate-limiting/
│       ├── Chart.yaml                                   # [KHUNG] Thông tin metadata của Helm Chart
│       ├── values.yaml                                  # [KHUNG] Cấu hình tập trung toàn bộ hệ thống & siêu tham số (α, k, W)
│       └── templates/
│           ├── _helpers.tpl                             # [KHUNG] Template helpers
│           ├── namespace.yaml                           # [KHUNG] Template Namespace
│           ├── backend-deployment.yaml                  # [KHUNG] Template Backend Deployment
│           ├── backend-service.yaml                     # [KHUNG] Template Backend Service
│           ├── redis-deployment.yaml                    # [KHUNG] Template Redis Deployment
│           ├── redis-service.yaml                       # [KHUNG] Template Redis Service
│           ├── kong-configmap.yaml                      # [KHUNG] Template Kong ConfigMap
│           ├── kong-deployment.yaml                     # [KHUNG] Template Kong Deployment
│           ├── kong-service.yaml                        # [KHUNG] Template Kong Service
│           ├── kong-plugin.yaml                         # [KHUNG] Template KongPlugin Custom Resource
│           ├── controller-configmap.yaml                # [KHUNG] Template Controller ConfigMap
│           └── controller-deployment.yaml               # [KHUNG] Template Controller Deployment
│
├── monitoring/                                          # 6. HỆ THỐNG GIÁM SÁT & TRỰC QUAN HÓA (Prometheus & Grafana)
│   ├── prometheus/
│   │   ├── prometheus.yml                               # [KHUNG] Cấu hình scrape metrics từ Kong, Backend & Controller
│   │   ├── deployment.yaml                              # [KHUNG] Deployment Prometheus Server
│   │   └── service.yaml                                 # [KHUNG] Service Prometheus (port 9090)
│   └── grafana/
│       ├── datasources.yaml                             # [KHUNG] Cấu hình tự động kết nối Prometheus datasource
│       ├── deployment.yaml                              # [KHUNG] Deployment Grafana
│       ├── service.yaml                                 # [KHUNG] Service Grafana (port 3000)
│       └── dashboards/
│           ├── kubernetes-cluster-dashboard.json        # [ĐÃ CÓ] Dashboard giám sát tài nguyên cụm K8s
│           └── adaptive-rate-limiting-dashboard.json    # [KHUNG] Dashboard chuyên biệt: Lưu lượng RPS vs. Ngưỡng động Threshold(t)
│
└── load-tests/                                          # 7. THỰC NGHIỆM & ĐÁNH GIÁ ĐỐI CHUẨN (Apache JMeter)
    ├── scenarios/
    │   ├── 01_normal_steady_load.jmx                    # [KHUNG] Kịch bản 1: Tải ổn định (50-80 RPS)
    │   ├── 02_traffic_spike_load.jmx                    # [KHUNG] Kịch bản 2: Đột biến lưu lượng hợp lệ / Flash Sale (250 RPS)
    │   └── 03_ddos_stress_attack.jmx                    # [KHUNG] Kịch bản 3: Tấn công áp đảo HTTP Flood / DDoS (1200+ RPS)
    ├── results/
    │   ├── baseline_no_limit/                           # [KHUNG] Lưu log .jtl khi không bật Rate Limiting
    │   ├── static_threshold/                            # [KHUNG] Lưu log .jtl khi chạy Static Threshold (100 RPS)
    │   └── adaptive_threshold/                          # [KHUNG] Lưu log .jtl khi chạy Adaptive Threshold (Đề xuất)
    └── scripts/
        ├── run_benchmarks.sh                            # [KHUNG] Script tự động hóa chạy JMeter CLI qua 3 kịch bản
        └── analyze_metrics.py                           # [KHUNG] Script tính Latency (p50, p95, p99), Throughput, Reject/FP Rate
```

---

## 3. Trạng thái tiến độ theo khung dự án

1. **Phần 1 — Tổng quan & Cơ sở lý thuyết (`docs/`):** Đã hoàn thành 100% (`Bao_Cao_Tien_Do_Phan_1.md`).
2. **Phần 2 — Thiết kế & Hiện thực hóa hệ thống (`rate-limit-demo-api/`, `k8s/`, `adaptive-controller/`, `helm/`, `monitoring/`):**
   - Đã hoàn thành: `rate-limit-demo-api/` và các manifest K8s cơ bản trong `k8s/backend/`, `k8s/redis/`, `k8s/kong/`.
   - Đã dựng khung chờ triển khai: `adaptive-controller/`, `k8s/controller/`, `helm/adaptive-rate-limiting/`, `monitoring/prometheus/`.
3. **Phần 3 — Thực nghiệm & Đánh giá kết quả (`load-tests/`, `docs/Bao_Cao_Tien_Do_Phan_3.md`):**
   - Đã dựng khung chờ triển khai: 3 kịch bản JMeter `.jmx`, thư mục lưu kết quả `.jtl` và script phân tích đối chuẩn.
