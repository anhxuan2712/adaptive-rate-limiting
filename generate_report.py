import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def set_cell_background(cell, fill_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)

def set_cell_borders(cell, top="CBD5E1", bottom="CBD5E1", left="CBD5E1", right="CBD5E1"):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'''
        <w:tcBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="4" w:space="0" w:color="{top}"/>
            <w:left w:val="single" w:sz="4" w:space="0" w:color="{left}"/>
            <w:bottom w:val="single" w:sz="4" w:space="0" w:color="{bottom}"/>
            <w:right w:val="single" w:sz="4" w:space="0" w:color="{right}"/>
        </w:tcBorders>
    ''')
    tcPr.append(tcBorders)

def build_docx_report(filepath):
    doc = docx.Document()
    
    # Page setup - Margins matching standard Vietnamese academic thesis
    for section in doc.sections:
        section.top_margin = Inches(0.79)     # 2.0 cm
        section.bottom_margin = Inches(0.79)  # 2.0 cm
        section.left_margin = Inches(1.18)    # 3.0 cm
        section.right_margin = Inches(0.59)   # 1.5 cm
        section.page_width = Inches(8.27)     # A4
        section.page_height = Inches(11.69)
        
    style_normal = doc.styles['Normal']
    font = style_normal.font
    font.name = 'Times New Roman'
    font.size = Pt(13)
    font.color.rgb = RGBColor(0, 0, 0)
    
    def add_p(text="", align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=6, line_spacing=1.3, bold=False, italic=False, font_size=13, color=RGBColor(0,0,0)):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = line_spacing
        if text:
            r = p.add_run(text)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(font_size)
            r.bold = bold
            r.italic = italic
            r.font.color.rgb = color
        return p

    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(15)
        r.bold = True
        r.font.color.rgb = RGBColor(16, 44, 87)
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13.5)
        r.bold = True
        r.font.color.rgb = RGBColor(30, 60, 114)
        return p

    def add_h3(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        r.bold = True
        r.font.color.rgb = RGBColor(40, 40, 40)
        return p

    def add_bullet(bold_prefix, text):
        p = doc.add_paragraph(style='List Bullet')
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.25
        if bold_prefix:
            rb = p.add_run(bold_prefix + ' ')
            rb.font.name = 'Times New Roman'
            rb.font.size = Pt(13)
            rb.bold = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        return p

    def add_callout(text, title=""):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        set_cell_background(cell, "F1F5F9")
        set_cell_borders(cell, top="CBD5E1", bottom="CBD5E1", left="1E40AF", right="CBD5E1")
        cell.width = Inches(6.5)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.25
        if title:
            rt = p.add_run(title + "\n")
            rt.font.name = 'Times New Roman'
            rt.font.size = Pt(12)
            rt.bold = True
            rt.font.color.rgb = RGBColor(30, 64, 175)
        rc = p.add_run(text)
        rc.font.name = 'Times New Roman'
        rc.font.size = Pt(12)
        rc.italic = True
        p_after = doc.add_paragraph()
        p_after.paragraph_format.space_before = Pt(2)
        p_after.paragraph_format.space_after = Pt(4)

    def add_table_data(headers, rows, col_widths=None):
        table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        # Header Row
        hdr_cells = table.rows[0].cells
        for i, header_text in enumerate(headers):
            hdr_cells[i].text = header_text
            set_cell_background(hdr_cells[i], "1E3A8A")
            p = hdr_cells[i].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(5)
            p.paragraph_format.space_after = Pt(5)
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(11)
                run.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)
        
        # Data Rows
        for r_idx, row_data in enumerate(rows):
            row_cells = table.rows[r_idx + 1].cells
            bg_color = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
            for c_idx, cell_value in enumerate(row_data):
                row_cells[c_idx].text = str(cell_value)
                set_cell_background(row_cells[c_idx], bg_color)
                set_cell_borders(row_cells[c_idx], top="E2E8F0", bottom="E2E8F0", left="E2E8F0", right="E2E8F0")
                p = row_cells[c_idx].paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 0 or len(str(cell_value)) < 12 else WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.space_before = Pt(4)
                p.paragraph_format.space_after = Pt(4)
                p.paragraph_format.line_spacing = 1.15
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(10.5)
        
        if col_widths:
            for row in table.rows:
                for idx, w in enumerate(col_widths):
                    row.cells[idx].width = Inches(w)
                    
        p_space = doc.add_paragraph()
        p_space.paragraph_format.space_before = Pt(2)
        p_space.paragraph_format.space_after = Pt(6)

    # ==================== TRANG BÌA ====================
    add_p("BỘ GIÁO DỤC VÀ ĐÀO TẠO", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=2, bold=True, font_size=13)
    add_p("TRƯỜNG ĐẠI HỌC BÁCH KHOA HÀ NỘI", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2, bold=True, font_size=14)
    add_p("VIỆN CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=20, bold=True, font_size=13)
    add_p("---------------------------------", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=30, bold=False, font_size=12)

    add_p("BÁO CÁO TIẾN ĐỘ ĐỒ ÁN TỐT NGHIỆP", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=30, space_after=10, bold=True, font_size=18, color=RGBColor(16, 44, 87))
    add_p("GIAI ĐOẠN 1: TỔNG QUAN ĐỀ TÀI VÀ CƠ SỞ LÝ THUYẾT", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=30, bold=True, font_size=14, color=RGBColor(30, 60, 114))

    add_p("ĐỀ TÀI:", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=20, space_after=4, bold=True, font_size=13)
    add_p("NGHIÊN CỨU VÀ TRIỂN KHAI THUẬT TOÁN SLIDING WINDOW KẾT HỢP CƠ CHẾ ADAPTIVE THRESHOLD CHO HỆ THỐNG RATE LIMITING TRÊN KUBERNETES", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=10, bold=True, font_size=14, color=RGBColor(16, 44, 87))
    add_p("(Research and Implementation of a Sliding Window Algorithm Combined with Adaptive Threshold for Rate Limiting Systems on Kubernetes)", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=60, italic=True, font_size=12)

    add_p("Giảng viên hướng dẫn:  ........................................................", align=WD_ALIGN_PARAGRAPH.LEFT, space_before=20, space_after=6, font_size=13)
    add_p("Chữ ký của GVHD:      ........................................................", align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=6, font_size=13)
    add_p("Sinh viên thực hiện:   ........................................................", align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=6, font_size=13)
    add_p("Mã số sinh viên:       ........................................................", align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=6, font_size=13)
    add_p("Lớp / Khóa:           ........................................................", align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=6, font_size=13)
    add_p("Bộ môn:               Kỹ thuật Máy tính - Viện CNTT&TT", align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=40, font_size=13)

    add_p("HÀ NỘI, 2026", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=30, space_after=0, bold=True, font_size=13)
    doc.add_page_break()

    # ==================== LỜI CẢM ƠN ====================
    add_h1("LỜI CẢM ƠN")
    add_p("Để hoàn thành bản báo cáo tiến độ đồ án tốt nghiệp này, trước hết em xin gửi lời cảm ơn chân thành và sâu sắc nhất đến các thầy cô giáo tại Viện Công nghệ Thông tin và Truyền thông, Trường Đại học Bách Khoa Hà Nội, những người đã truyền thụ cho em nền tảng tri thức vững chắc về khoa học máy tính, hệ thống mạng và công nghệ phần mềm trong suốt những năm tháng học tập vừa qua.")
    add_p("Đặc biệt, em xin bày tỏ lòng biết ơn sâu sắc tới Giảng viên hướng dẫn, người đã luôn dành thời gian quý báu để định hướng nghiên cứu, chỉ dẫn phương pháp luận khoa học, động viên và tận tình hỗ trợ em tháo gỡ những khúc mắc chuyên môn trong quá trình xây dựng đề tài.")
    add_p("Mặc dù bản thân đã có nhiều nỗ lực tìm tòi, nghiên cứu các tài liệu chuyên khảo quốc tế và hệ thống mã nguồn mở hiện đại, song do giới hạn về kiến thức và kinh nghiệm thực tiễn, bản báo cáo khó tránh khỏi những hạn chế, thiếu sót nhất định. Em kính mong nhận được những nhận xét, góp ý và chỉ dẫn quý báu từ Quý Thầy Cô để bản báo cáo cũng như các giai đoạn thực nghiệm tiếp theo được hoàn thiện một cách trọn vẹn nhất.")
    add_p("Em xin chân thành cảm ơn!")
    add_p("Hà Nội, năm 2026", align=WD_ALIGN_PARAGRAPH.RIGHT, italic=True)
    add_p("Sinh viên thực hiện", align=WD_ALIGN_PARAGRAPH.RIGHT, bold=True)
    doc.add_page_break()

    # ==================== TÓM TẮT ĐỒ ÁN ====================
    add_h1("TÓM TẮT NỘI DUNG ĐỒ ÁN")
    add_p("Trong kỷ nguyên điện toán đám mây (Cloud Computing) và kiến trúc vi dịch vụ (Microservices Architecture), hệ thống thường xuyên phải đối mặt với áp lực quá tải xuất phát từ các đợt bùng nổ lưu lượng truy cập bất thường (Traffic Spikes) hoặc các hành vi tấn công từ chối dịch vụ phân tán (DDoS/HTTP Flood). Kiểm soát lưu lượng (Rate Limiting) đóng vai trò là tuyến phòng thủ biên tối quan trọng nhằm bảo vệ tài nguyên tính toán của backend, ngăn chặn hiện tượng sụp đổ dây chuyền (Cascading Failure) và duy trì tính sẵn sàng cao (High Availability).")
    add_p("Tuy nhiên, các thuật toán kiểm soát truyền thống như Fixed Window Counter (gặp lỗi nhân đôi lưu lượng tại ranh giới thời gian), Leaky Bucket (triệt tiêu hoàn toàn khả năng chịu tải bùng nổ hợp lệ) hay Token Bucket (phức tạp khi đồng bộ trạng thái phân tán) đều bộc lộ những nhược điểm cố hữu. Quan trọng hơn, phần lớn các hệ thống hiện nay đều áp dụng cơ chế ngưỡng tĩnh (Static Threshold), dẫn đến nghịch lý kép: hoặc 'chặn nhầm' người dùng hợp lệ trong giờ cao điểm khi backend còn nhàn rỗi (Over-blocking), hoặc 'bỏ lọt' lưu lượng khi backend bị suy thoái năng lực xử lý (Under-protection).")
    add_p("Đề tài này tập trung giải quyết bài toán trên bằng cách kết hợp thuật toán Sliding Window Counter phân tán với cơ chế điều chỉnh ngưỡng động thích ứng (Adaptive Threshold) dựa trên mô hình vòng lặp phản hồi MAPE-K (Monitor - Analyze - Plan - Execute - Knowledge) và phân tích thống kê EWMA (Exponentially Weighted Moving Average) kết hợp Rolling Standard Deviation. Toàn bộ giải pháp được đóng gói và triển khai trên nền tảng Kubernetes tại tầng Kong API Gateway với kho dữ liệu tập trung Redis, đảm bảo tính chất phi xâm lấn (Non-intrusive) đối với mã nguồn ứng dụng nghiệp vụ.")
    add_p("Cấu trúc toàn bộ đồ án nghiên cứu được chuẩn hóa thành 3 phần chính:", bold=True)
    add_bullet("Phần 1: Tổng quan đề tài và Cơ sở lý thuyết", "- Nghiên cứu tính cấp thiết, mục tiêu, phân tích chuyên sâu các thuật toán Rate Limiting truyền thống, cơ sở toán học của thuật toán thích ứng EWMA/StdDev và hệ sinh thái công nghệ (Kong, Redis, Kubernetes, Prometheus, JMeter). (Nội dung của đợt nộp báo cáo tiến độ này).")
    add_bullet("Phần 2: Thiết kế và Hiện thực hóa hệ thống", "- Thiết kế chi tiết kiến trúc phân tầng Data Plane (Sliding Window Counter trên Redis bằng Script Lua nguyên tử) và Control Plane (Adaptive Threshold Controller theo MAPE-K), kèm cơ chế triển khai tự động hóa bằng Helm Chart.")
    add_bullet("Phần 3: Thực nghiệm, Đánh giá kết quả và Kết luận", "- Xây dựng 3 kịch bản kiểm thử tải bằng Apache JMeter (Tải thông thường, Tải bùng nổ Spike, Mô phỏng tấn công Stress/Attack), đối chuẩn hiệu năng giữa giải pháp đề xuất và cơ chế ngưỡng tĩnh, phân tích ảnh hưởng siêu tham số và kết luận.")
    doc.add_page_break()

    # ==================== ABSTRACT ====================
    add_h1("ABSTRACT")
    add_p("In the era of cloud computing and microservices architecture, distributed systems frequently encounter severe overload challenges resulting from traffic spikes or application-layer distributed denial-of-service (DDoS/HTTP Flood) attacks. Rate limiting serves as a critical perimeter defense mechanism to safeguard backend computational resources, prevent cascading failures, and guarantee high service availability.")
    add_p("Nevertheless, conventional rate limiting algorithms—such as Fixed Window Counter (susceptible to boundary condition traffic bursts), Leaky Bucket (strictly eliminating legitimate burst tolerance), and Token Bucket (incurring substantial distributed synchronization overhead)—suffer from inherent operational limitations. More importantly, existing production systems predominantly rely on static threshold configurations, leading to the dual risks of over-blocking legitimate requests during traffic surges and under-protecting backends during degraded processing states.")
    add_p("This graduation thesis addresses these challenges by formulating and deploying a distributed Sliding Window Counter combined with an Adaptive Threshold mechanism based on the MAPE-K feedback control loop and statistical EWMA (Exponentially Weighted Moving Average) coupled with rolling standard deviation. The entire system is architected to operate at the ingress Kong API Gateway on Kubernetes backed by an in-memory Redis cluster, thereby achieving completely non-intrusive traffic governance without requiring any modifications to downstream service source code.")
    add_p("The thesis report is structured into three principal parts: Part 1 focuses on problem formulation, algorithmic background, mathematical foundations, and related work. Part 2 presents comprehensive architectural and implementation designs for both Data Plane and Control Plane. Part 3 delivers experimental load testing with Apache JMeter, benchmark validations against baseline static policies, hyperparameter evaluations, and concluding perspectives.")
    doc.add_page_break()

    # ==================== MỤC LỤC TỔNG QUAN TOÀN BỘ ĐỒ ÁN ====================
    add_h1("MỤC LỤC TỔNG THỂ ĐỒ ÁN (3 PHẦN CHÍNH)")
    
    overall_toc = [
        ("LỜI CẢM ƠN", "i"),
        ("TÓM TẮT NỘI DUNG ĐỒ ÁN", "ii"),
        ("ABSTRACT", "iii"),
        ("MỤC LỤC TỔNG THỂ ĐỒ ÁN", "iv"),
        ("DANH MỤC CÁC KÝ HIỆU VÀ CHỮ VIẾT TẮT", "vi"),
        ("DANH MỤC CÁC BẢNG BIỂU VÀ HÌNH ẢNH", "vii"),
        ("LỜI NÓI ĐẦU", "1"),
        ("PHẦN 1: TỔNG QUAN ĐỀ TÀI VÀ CƠ SỞ LÝ THUYẾT (BÁO CÁO TIẾN ĐỘ ĐỢT 1)", "3"),
        ("  CHƯƠNG 1: TỔNG QUAN VỀ ĐỀ TÀI VÀ BÀI TOÁN NGHIÊN CỨU", "4"),
        ("    1.1. Lý do chọn đề tài và tính cấp thiết", "4"),
        ("    1.2. Mục tiêu nghiên cứu (Lý thuyết, Thực nghiệm, Đánh giá)", "6"),
        ("    1.3. Đối tượng và phạm vi nghiên cứu", "8"),
        ("    1.4. Phương pháp nghiên cứu", "10"),
        ("    1.5. Ý nghĩa khoa học và thực tiễn của đề tài", "11"),
        ("    1.6. Cấu trúc tổng thể của bản báo cáo đồ án", "12"),
        ("  CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ NGHIÊN CỨU", "13"),
        ("    2.1. Tổng quan bài toán Rate Limiting trong kiến trúc Microservices và Kubernetes", "13"),
        ("    2.2. Phân tích và so sánh các thuật toán Rate Limiting truyền thống", "16"),
        ("    2.3. Cơ chế xác định ngưỡng: Static Threshold vs. Adaptive Threshold", "22"),
        ("    2.4. Cơ sở toán học của cơ chế thích ứng và mô hình điều khiển phản hồi", "24"),
        ("    2.5. Tổng quan các công trình nghiên cứu và giải pháp liên quan (Related Work)", "28"),
        ("    2.6. Hệ sinh thái công nghệ nghiên cứu và triển khai", "32"),
        ("    2.7. Tóm tắt nội dung Phần 1 và định hướng Phần 2", "36"),
        ("PHẦN 2: THIẾT KẾ VÀ HIỆN THỰC HÓA HỆ THỐNG (DỰ KIẾN)", "37"),
        ("  CHƯƠNG 3: PHÂN TÍCH VÀ THIẾT KẾ KIẾN TRÚC HỆ THỐNG", "38"),
        ("    3.1. Phân tích yêu cầu chức năng và phi chức năng", "38"),
        ("    3.2. Thiết kế kiến trúc tổng thể trên nền tảng Kubernetes", "40"),
        ("    3.3. Thiết kế giải thuật Sliding Window Counter phân tán và Script Lua trên Redis", "42"),
        ("    3.4. Thiết kế Adaptive Threshold Controller theo mô hình MAPE-K", "45"),
        ("  CHƯƠNG 4: HIỆN THỰC VÀ TRIỂN KHAI HỆ THỐNG", "48"),
        ("    4.1. Đóng gói và tự động hóa triển khai bằng Helm Chart", "48"),
        ("    4.2. Hiện thực hóa mã nguồn Controller và tích hợp Prometheus API", "50"),
        ("    4.3. Cấu hình Ingress Kong Gateway và Plugin Rate Limiting Advanced", "52"),
        ("    4.4. Xây dựng Dashboard giám sát trực quan hóa trên Grafana", "54"),
        ("PHẦN 3: THỰC NGHIỆM, ĐÁNH GIÁ KẾT QUẢ VÀ KẾT LUẬN (DỰ KIẾN)", "56"),
        ("  CHƯƠNG 5: THỰC NGHIỆM VÀ ĐÁNH GIÁ ĐỐI CHUẨN HIỆU NĂNG", "57"),
        ("    5.1. Thiết lập môi trường và phương pháp luận đo kiểm", "57"),
        ("    5.2. Thiết kế 3 kịch bản kiểm thử tải chuyên sâu bằng Apache JMeter", "59"),
        ("    5.3. Kết quả thực nghiệm và đối chuẩn so sánh giữa Static và Adaptive Threshold", "62"),
        ("    5.4. Đánh giá ảnh hưởng của siêu tham số thống kê (alpha, k)", "66"),
        ("    5.5. Phân tích độ phức tạp tính toán và chi phí tài nguyên (Overhead)", "68"),
        ("  CHƯƠNG 6: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", "70"),
        ("    6.1. Đóng góp nổi bật của đề tài", "70"),
        ("    6.2. Hạn chế hiện tại và bài học kinh nghiệm", "71"),
        ("    6.3. Hướng nghiên cứu và mở rộng tiếp theo", "72"),
        ("TÀI LIỆU THAM KHẢO", "73")
    ]
    
    for item, page in overall_toc:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.15
        r1 = p.add_run(item)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(12)
        if "PHẦN" in item or "CHƯƠNG" in item or "TỔNG THỂ" in item:
            r1.bold = True
        
        # Add tab / dots and page number
        r2 = p.add_run(f" .................................................... {page}")
        r2.font.name = 'Times New Roman'
        r2.font.size = Pt(11)
        r2.font.color.rgb = RGBColor(120, 120, 120)

    doc.add_page_break()

    # ==================== DANH MỤC KÝ HIỆU & VIẾT TẮT ====================
    add_h1("DANH MỤC CÁC KÝ HIỆU VÀ CHỮ VIẾT TẮT")
    
    abbr_headers = ["Ký hiệu / Viết tắt", "Thuật ngữ Tiếng Anh", "Giải nghĩa Tiếng Việt"]
    abbr_data = [
        ["API", "Application Programming Interface", "Giao diện lập trình ứng dụng"],
        ["CPU", "Central Processing Unit", "Bộ xử lý trung tâm"],
        ["DDoS", "Distributed Denial of Service", "Tấn công từ chối dịch vụ phân tán"],
        ["EWMA", "Exponentially Weighted Moving Average", "Trung bình trượt có trọng số mũ"],
        ["FIFO", "First In First Out", "Cấu trúc hàng đợi vào trước ra trước"],
        ["HPA", "Horizontal Pod Autoscaler", "Bộ tự động co giãn Pod theo chiều ngang"],
        ["HTTP", "Hypertext Transfer Protocol", "Giao thức truyền tải siêu văn bản"],
        ["K8s", "Kubernetes", "Nền tảng điều phối container nguồn mở"],
        ["MAPE-K", "Monitor - Analyze - Plan - Execute - Knowledge", "Mô hình vòng lặp điều khiển tự trị hệ thống"],
        ["RAM", "Random Access Memory", "Bộ nhớ truy xuất ngẫu nhiên"],
        ["RPS", "Requests Per Second", "Số lượng yêu cầu xử lý trên mỗi giây"],
        ["RTT", "Round Trip Time", "Thời gian phản hồi khứ hồi của gói tin"],
        ["StdDev", "Standard Deviation", "Độ lệch chuẩn"],
        ["URI / URL", "Uniform Resource Identifier / Locator", "Định danh / Đường dẫn tài nguyên mạng"],
        ["YAML", "YAML Ain't Markup Language", "Định dạng ngôn ngữ tuần tự hóa dữ liệu"]
    ]
    add_table_data(abbr_headers, abbr_data, [1.5, 2.5, 2.5])

    # ==================== DANH MỤC BẢNG BIỂU ====================
    add_h1("DANH MỤC BẢNG BIỂU TRONG PHẦN 1")
    tbl_headers = ["Số hiệu", "Tên bảng", "Trang"]
    tbl_data = [
        ["Bảng 1.1", "Bảng phân loại các đại lượng và tham số cốt lõi trong mô hình đề tài", "9"],
        ["Bảng 2.1", "Bảng so sánh tổng hợp các giải thuật Rate Limiting kinh điển", "21"],
        ["Bảng 2.2", "Bảng so sánh cơ chế ngưỡng tĩnh (Static) và ngưỡng thích ứng (Adaptive)", "23"],
        ["Bảng 2.3", "Bảng đối chuẩn các công trình liên quan trên thế giới và đề tài đề xuất", "31"],
        ["Bảng 2.4", "Bảng thông số kỹ thuật và vai trò của các công nghệ thành phần", "35"]
    ]
    add_table_data(tbl_headers, tbl_data, [1.0, 4.5, 1.0])
    doc.add_page_break()

    # ==================== LỜI NÓI ĐẦU ====================
    add_h1("LỜI NÓI ĐẦU")
    add_p("Cùng với sự bùng nổ của mô hình điện toán đám mây và kiến trúc vi dịch vụ (Microservices), các hệ thống phần mềm quy mô lớn ngày càng chuyển dịch mạnh mẽ sang triển khai trên nền tảng điều phối container như Kubernetes. Lợi thế cốt lõi của kiến trúc này là tính phân tán cao, khả năng cô lập lỗi và cơ chế co giãn linh hoạt theo nhu cầu tải. Tuy nhiên, bản chất phân tán và động lực học phức tạp của mạng lưới dịch vụ cũng đặt ra thách thức gay gắt về tính ổn định và an ninh vận hành.")
    add_p("Trong thực tế vận hành, các hệ thống thường xuyên phải đối mặt với hai nguy cơ quá tải chính: thứ nhất là các đợt tăng vọt lưu lượng truy cập hợp lệ (Traffic Spikes) xuất phát từ các chiến dịch truyền thông hoặc sự kiện mua sắm quy mô lớn; thứ hai là các cuộc tấn công từ chối dịch vụ phân tán tầng ứng dụng (L7 DDoS, HTTP Flood), quét dữ liệu tự động (Web Scraping) hoặc tấn công dò mật khẩu (Brute-force). Nếu không được kiểm soát chặt chẽ ngay từ cổng ngõ biên, lưu lượng vượt tải sẽ nhanh chóng thâm nhập sâu vào mạng nội bộ, chiếm dụng cạn kiệt tài nguyên xử lý (CPU, RAM, Database Connection Pool, Thread Pool) của các microservice phía sau, dẫn tới hiện tượng suy thoái dây chuyền (Cascading Failure) và làm sụp đổ toàn bộ hệ thống.")
    add_p("Để bảo vệ hệ thống trước nguy cơ trên, kỹ thuật kiểm soát lưu lượng truy cập (Rate Limiting) là giải pháp tiêu chuẩn bắt buộc. Mặc dù vậy, các kỹ thuật kiểm soát lưu lượng hiện tại trong công nghiệp vẫn tồn tại những rào cản lớn: các thuật toán truyền thống bộc lộ lỗi tính toán hoặc không thích hợp với môi trường phân tán; đồng thời, việc áp dụng ngưỡng tĩnh (Static Threshold) khiến hệ thống phản ứng cứng nhắc, hoặc gây tắc nghẽn vô cớ đối với khách hàng hợp lệ trong giờ cao điểm, hoặc không đủ nhạy bén để bảo vệ backend khi năng lực phục vụ bị suy giảm.")
    add_p("Xuất phát từ yêu cầu thực tiễn và tính cấp thiết học thuật đó, đồ án tốt nghiệp này tập trung vào đề tài: 'Nghiên cứu và triển khai thuật toán Sliding Window kết hợp cơ chế Adaptive Threshold cho hệ thống Rate Limiting trên Kubernetes'. Đề tài hướng tới việc nghiên cứu toàn diện cơ sở lý thuyết, thiết kế kiến trúc điều khiển hai tầng (Data Plane và Control Plane) phi xâm lấn, hiện thực hóa thuật toán và đo kiểm thực nghiệm đối chuẩn nhằm khẳng định tính ưu việt của giải pháp thích ứng.")
    add_p("Bản báo cáo này đại diện cho Báo cáo tiến độ giai đoạn 1, tập trung trình bày toàn bộ Phần 1: Tổng quan đề tài và Cơ sở lý thuyết của đồ án.")
    doc.add_page_break()

    # ==================== BẮT ĐẦU PHẦN 1 ====================
    add_p("PHẦN 1", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=40, space_after=10, bold=True, font_size=20, color=RGBColor(16, 44, 87))
    add_p("TỔNG QUAN ĐỀ TÀI VÀ CƠ SỞ LÝ THUYẾT", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=20, bold=True, font_size=16, color=RGBColor(30, 60, 114))
    add_p("----------------------------------------------------------------", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=40, font_size=12)
    doc.add_page_break()

    # ==================== CHƯƠNG 1 ====================
    add_h1("CHƯƠNG 1: TỔNG QUAN VỀ ĐỀ TÀI VÀ BÀI TOÁN NGHIÊN CỨU")

    add_h2("1.1. Lý do chọn đề tài và tính cấp thiết")
    add_p("Kiến trúc vi dịch vụ (Microservices Architecture) trên nền tảng Kubernetes đã trở thành chuẩn mực công nghiệp trong phát triển và vận hành hệ thống phần mềm hiện đại. Mặc dù mang lại tính sẵn sàng cao, khả năng mở rộng linh hoạt và khả năng đóng gói chuẩn hóa, kiến trúc này cũng làm gia tăng đáng kể độ phức tạp trong việc kiểm soát lưu lượng mạng giữa người dùng cuối với các dịch vụ backend.")
    add_p("Trong quá trình vận hành, hệ thống thường xuyên chịu tác động bởi hai dạng lưu lượng nguy cơ cao:")
    add_bullet("1. Các đợt bùng nổ lưu lượng truy cập hợp lệ (Traffic Spikes):", "Xuất hiện đột ngột vào các khung giờ vàng, các chiến dịch Flash Sale hoặc các sự kiện truyền thông. Khi lưu lượng vượt quá khả năng tiếp nhận, việc thiếu vắng cơ chế điều tiết sẽ làm cạn kiệt Connection Pool và Thread Pool của ứng dụng.")
    add_bullet("2. Các hành vi lạm dụng và tấn công tầng ứng dụng (Abuse & L7 DDoS Attacks):", "Bao gồm các cuộc tấn công HTTP Flood, tấn công dò mật khẩu (Brute-force/Credential Stuffing) và các bot quét dữ liệu tự động (Web Scraping). Các tác nhân này liên tục gửi các yêu cầu giả mạo với cường độ cao nhằm làm suy kiệt tài nguyên xử lý.")
    add_p("Nếu không có giải pháp phòng thủ hiệu quả, hệ thống rất dễ rơi vào tình trạng sụp đổ dây chuyền (Cascading Failure): một dịch vụ ở mắt xích trung tâm bị tắc nghẽn sẽ giữ chặt các luồng xử lý của các dịch vụ gọi nó, kéo theo sự tê liệt của toàn bộ hạ tầng dịch vụ phụ thuộc.")
    add_p("Để giải quyết bài toán trên, cơ chế Rate Limiting (giới hạn tốc độ truy cập) được triển khai như một chốt chặn biên. Tuy nhiên, các giải pháp Rate Limiting đang vận hành rộng rãi hiện nay bộc lộ hai điểm nghẽn nghiêm trọng:")
    add_bullet("Hạn chế về thuật toán đo đếm:", "Các thuật toán kinh điển như Fixed Window Counter gặp phải lỗi nghiêm trọng tại ranh giới thời gian (Boundary Burst), có thể khiến lưu lượng lọt qua gấp 2 lần ngưỡng cấu hình. Trong khi đó, thuật toán Leaky Bucket lại quá cứng nhắc khi triệt tiêu hoàn toàn khả năng chịu tải bùng nổ hợp lệ; còn Sliding Window Log lại đòi hỏi dung lượng bộ nhớ O(N), không thể mở rộng khi số lượng request đạt hàng chục nghìn RPS.")
    add_bullet("Hạn chế về cơ chế ngưỡng tĩnh (Static Threshold):", "Hầu hết các kỹ sư hệ thống hiện nay phải thiết lập một ngưỡng cố định (ví dụ: 100 req/s/IP). Cách tiếp cận này dẫn tới hai hệ quả bất cập đối nghịch: (1) Trong giờ cao điểm hợp lệ, hệ thống backend còn dư thừa năng lực CPU nhưng Gateway vẫn thẳng thừng chặn nhầm khách hàng (Over-blocking / False Positive); (2) Khi backend gặp trục trặc (chậm cơ sở dữ liệu, nghẽn mạng nội bộ) khiến năng lực giảm còn 30 req/s, Gateway vẫn tiếp tục cho qua 100 req/s, dẫn đến sụp đổ hệ thống (Under-protection).")
    add_p("Từ những phân tích trên, đề tài đề xuất việc nghiên cứu và làm chủ thuật toán Sliding Window Counter (tối ưu hóa độ chính xác và tài nguyên O(1)) kết hợp với cơ chế ngưỡng động thích ứng (Adaptive Threshold) dựa trên mô hình điều khiển phản hồi MAPE-K và giải thuật thống kê EWMA kết hợp Rolling Standard Deviation. Cơ chế này giúp hệ thống tự động học và thích nghi với trạng thái tải thực tế, mang lại tính sẵn sàng tối đa và bảo vệ vững chắc hạ tầng Cloud-Native.")

    add_h2("1.2. Mục tiêu nghiên cứu")
    add_p("Đề tài xác định rõ 3 nhóm mục tiêu cốt lõi xuyên suốt quá trình thực hiện:")
    add_h3("1.2.1. Mục tiêu về lý thuyết và học thuật")
    add_bullet("-", "Nghiên cứu, phân tích toán học và so sánh định lượng các thuật toán Rate Limiting kinh điển: Fixed Window Counter, Leaky Bucket, Token Bucket, Sliding Window Log và Sliding Window Counter; chỉ ra ưu thế vượt trội của phương pháp nội suy tỷ trọng thời gian trong Sliding Window Counter.")
    add_bullet("-", "Xây dựng mô hình toán học cho cơ chế thích ứng Adaptive Threshold: kết hợp bộ lọc trung bình trượt có trọng số mũ EWMA (để nắm bắt xu thế tải dài hạn) với độ lệch chuẩn trượt Rolling Sample Standard Deviation (để xác lập dải dung sai biến động ngẫu nhiên) và cơ chế kẹp biên an toàn (Safety Clamping).")
    add_bullet("-", "Thiết lập mô hình điều khiển phản hồi tự trị MAPE-K (Monitor - Analyze - Plan - Execute - Knowledge) nhằm chuẩn hóa luồng trao đổi thông tin giữa tầng giám sát, tầng phân tích thuật toán và tầng thực thi Gateway.")
    
    add_h3("1.2.2. Mục tiêu về kỹ thuật và thực nghiệm")
    add_bullet("-", "Thiết kế và triển khai hoàn chỉnh hệ thống Rate Limiting trên nền tảng điều phối container Kubernetes theo kiến trúc phi xâm lấn (Non-intrusive Architecture), tuyệt đối không đòi hỏi sửa đổi mã nguồn của ứng dụng nghiệp vụ backend.")
    add_bullet("-", "Hiện thực hóa thuật toán Sliding Window Counter phân tán tại tầng Kong API Gateway, sử dụng Redis In-Memory làm kho trạng thái tập trung và thực thi bằng Script Lua nguyên tử (Atomic Execution) nhằm loại trừ hoàn toàn nguy cơ tranh chấp dữ liệu (Race Condition).")
    add_bullet("-", "Xây dựng thành phần điều khiển Adaptive Threshold Controller độc lập bằng Python, vận hành định kỳ để thu thập số liệu tải từ Prometheus, tính toán ngưỡng tối ưu và cập nhật động vào Kong Gateway thông qua Kong Admin API.")
    add_bullet("-", "Tự động hóa toàn bộ quy trình đóng gói và triển khai hạ tầng bằng Helm Chart chuẩn Kubernetes.")

    add_h3("1.2.3. Mục tiêu về kiểm thử và đánh giá đối chuẩn")
    add_bullet("-", "Xây dựng 3 kịch bản kiểm thử tải thực tế bằng Apache JMeter: (1) Tải ổn định thông thường (Normal Steady Load), (2) Tải tăng vọt đột ngột (Spike Load / Flash Sale), và (3) Tải tấn công lạm dụng (Stress / Application-layer Attack Simulation).")
    add_bullet("-", "Thu thập dữ liệu thực nghiệm và thực hiện đối chuẩn định lượng giữa giải pháp Adaptive Threshold đề xuất với phương pháp Static Threshold truyền thống dựa trên các tiêu chí chuẩn quốc tế: Độ trễ phân vị (p50, p95, p99 Latency), Thông lượng tối đa (Throughput), Tỷ lệ từ chối nhầm yêu cầu hợp lệ (False Positive Rate), và Mức độ suy hao tài nguyên hệ thống (CPU/RAM Overhead).")

    add_h2("1.3. Đối tượng và phạm vi nghiên cứu")
    add_h3("1.3.1. Đối tượng nghiên cứu")
    add_bullet("Đối tượng lý thuyết:", "Các giải thuật kiểm soát dòng lưu lượng mạng (Traffic Shaping & Policing), các mô hình chuỗi thời gian thống kê (EWMA, Rolling Standard Deviation) và lý thuyết vòng lặp điều khiển phản hồi tự trị.")
    add_bullet("Đối tượng công nghệ:", "Các thành phần hạ tầng phần mềm Cloud-Native bao gồm: Kubernetes Container Orchestrator, Kong API Gateway (mã nguồn mở), Redis In-Memory Key-Value Store, Prometheus Time-Series Database, Grafana Dashboard và Apache JMeter Performance Testing Engine.")

    add_h3("1.3.2. Phạm vi nghiên cứu")
    add_bullet("Phạm vi tầng mạng:", "Kiểm soát lưu lượng tại tầng ứng dụng L7 (HTTP/HTTPS RESTful API) thông qua định danh địa chỉ IP nguồn (Client IP-based Rate Limiting).")
    add_bullet("Phạm vi kiến trúc:", "Triển khai tại Ingress API Gateway, đóng vai trò là chốt chặn vòng ngoài bảo vệ cụm microservices nội bộ.")
    add_bullet("Phạm vi thuật toán:", "Tập trung khai thác giải thuật Sliding Window Counter; cơ chế thích ứng dựa trên phân tích thống kê chuỗi thời gian của lưu lượng RPS, kết hợp trần/sàn bảo vệ.")

    add_p("Bảng 1.1 dưới đây tổng hợp các biến số và tham số cốt lõi trong hệ thống nghiên cứu:")
    param_headers = ["Ký hiệu", "Tên chuyên môn", "Đơn vị", "Ý nghĩa và vai trò trong hệ thống"]
    param_data = [
        ["T", "Window Duration", "Giây (s)", "Kích thước độ dài của một cửa sổ thời gian (ví dụ: 1s hoặc 60s)"],
        ["t", "Current Timestamp", "Giây (s)", "Thời điểm hiện tại khi request gửi đến hoặc chu kỳ kích hoạt"],
        ["Count_curr", "Current Block Count", "Số nguyên", "Số lượng request đã được chấp thuận trong khối hiện tại"],
        ["Count_prev", "Previous Block Count", "Số nguyên", "Số lượng request đã được chấp thuận trong khối liền trước"],
        ["X(t)", "Observed Traffic", "RPS", "Lưu lượng truy cập thực tế quan sát được tại chu kỳ điều khiển t"],
        ["EWMA(t)", "Exponential Moving Avg", "RPS", "Giá trị trung bình trượt làm mịn biểu thị xu thế tải"],
        ["alpha", "Smoothing Factor", "Khoảng (0, 1]", "Trọng số suy giảm mũ quyết định độ nhạy của thuật toán EWMA"],
        ["StdDev(t)", "Standard Deviation", "RPS", "Độ lệch chuẩn trượt phản ánh mức độ biến động ngẫu nhiên"],
        ["k", "Tolerance Multiplier", "Số thực > 0", "Hệ số dung sai độ lệch chuẩn xác lập dải ngưỡng an toàn"],
        ["Threshold(t)", "Calculated Limit", "RPS", "Ngưỡng giới hạn thích ứng được áp dụng tự động vào Gateway"]
    ]
    add_table_data(param_headers, param_data, [1.0, 1.8, 1.0, 2.7])

    add_h2("1.4. Phương pháp nghiên cứu")
    add_p("Đề tài áp dụng phương pháp nghiên cứu kết hợp chặt chẽ giữa lý thuyết hàn lâm, kỹ thuật công nghệ và thực nghiệm đo kiểm định lượng:")
    add_bullet("1. Phương pháp nghiên cứu tài liệu và mô hình hóa lý thuyết:", "Nghiên cứu các công trình khoa học quốc tế, các chuẩn RFC về Rate Limiting và các tài liệu kỹ thuật chuyên sâu từ các tập đoàn công nghệ lớn (Netflix, Google, Lyft, Cloudflare). Từ đó mô hình hóa toán học các giải thuật và xây dựng công thức thích ứng tối ưu.")
    add_bullet("2. Phương pháp thiết kế kiến trúc và kỹ nghệ phần mềm:", "Áp dụng các mẫu thiết kế Cloud-Native hiện đại: tách biệt hoàn toàn giữa Data Plane (xử lý gói tin tốc độ cao) và Control Plane (tính toán chiến lược thông minh); sử dụng hạ tầng dưới dạng mã (Infrastructure as Code) với Helm Chart.")
    add_bullet("3. Phương pháp thực nghiệm mô phỏng và phân tích thống kê:", "Xây dựng môi trường thử nghiệm tải khép kín sử dụng Apache JMeter để kích hoạt các đợt traffic đa dạng; thu thập dữ liệu bằng Prometheus với tần suất cao; sử dụng các công cụ phân tích dữ liệu để vẽ biểu đồ và so sánh đối chuẩn hiệu năng.")

    add_h2("1.5. Ý nghĩa khoa học và thực tiễn của đề tài")
    add_h3("1.5.1. Ý nghĩa khoa học")
    add_bullet("-", "Hệ thống hóa và làm sáng tỏ bản chất toán học của các giải thuật Rate Limiting, đặc biệt là cơ chế nội suy tỷ trọng thời gian của Sliding Window Counter và sai số xấp xỉ của nó.")
    add_bullet("-", "Đóng góp một cách tiếp cận mới trong việc xác định ngưỡng Rate Limiting động: thay vì dựa vào các tham số tải tĩnh hoặc các mô hình học máy phức tạp đòi hỏi nhiều tài nguyên, đề tài kết hợp mô hình điều khiển phản hồi MAPE-K với thống kê nhẹ (EWMA + Rolling StdDev), vừa đảm bảo khả năng tự thích ứng vừa triệt tiêu chi phí tính toán trễ.")

    add_h3("1.5.2. Ý nghĩa thực tiễn")
    add_bullet("-", "Giải pháp được thiết kế hoàn toàn mở và sẵn sàng triển khai thực tế trên các hạ tầng Kubernetes doanh nghiệp, giúp các tổ chức bảo vệ hệ thống trước sự cố nghẽn tải mà không cần đầu tư các phần cứng chuyên dụng đắt đỏ.")
    add_bullet("-", "Đặc tính phi xâm lấn (Non-intrusive) giúp các đội ngũ phát triển phần mềm tiết kiệm hàng trăm giờ kỹ sư trong việc tích hợp SDK hoặc sửa đổi mã nguồn của các ứng dụng backend hiện hữu.")

    add_h2("1.6. Cấu trúc tổng thể của bản báo cáo đồ án")
    add_p("Báo cáo đồ án tốt nghiệp được tổ chức chặt chẽ thành 3 phần chính bao gồm 6 chương nội dung:")
    add_bullet("PHẦN 1: TỔNG QUAN ĐỀ TÀI VÀ CƠ SỞ LÝ THUYẾT (Nội dung của đợt nộp báo cáo tiến độ này)", "")
    add_p("  • Chương 1: Tổng quan về đề tài và bài toán nghiên cứu - Trình bày bối cảnh, lý do chọn đề tài, mục tiêu, đối tượng, phạm vi và phương pháp nghiên cứu.")
    add_p("  • Chương 2: Cơ sở lý thuyết và công nghệ nghiên cứu - Đi sâu phân tích các thuật toán Rate Limiting truyền thống, cơ sở toán học của cơ chế Adaptive Threshold, tổng quan các công trình liên quan và hệ sinh thái công nghệ hỗ trợ.")
    add_bullet("PHẦN 2: THIẾT KẾ VÀ HIỆN THỰC HÓA HỆ THỐNG", "")
    add_p("  • Chương 3: Phân tích và thiết kế kiến trúc hệ thống - Trình bày đặc tả yêu cầu, thiết kế kiến trúc phân tầng trên Kubernetes, thiết kế Data Plane với Script Lua trên Redis và Control Plane với Python Controller.")
    add_p("  • Chương 4: Hiện thực và triển khai hệ thống - Trình bày quy trình hiện thực mã nguồn, đóng gói Helm Chart, cấu hình Kong Gateway và thiết lập Dashboard giám sát thời gian thực.")
    add_bullet("PHẦN 3: THỰC NGHIỆM, ĐÁNH GIÁ KẾT QUẢ VÀ KẾT LUẬN", "")
    add_p("  • Chương 5: Thực nghiệm và đánh giá đối chuẩn hiệu năng - Trình bày thiết lập môi trường, 3 kịch bản kiểm thử Apache JMeter, kết quả đối chuẩn giữa Static và Adaptive Threshold, phân tích siêu tham số và chi phí tài nguyên.")
    add_p("  • Chương 6: Kết luận và hướng phát triển - Tổng kết các đóng góp nổi bật, những bài học kinh nghiệm, hạn chế và đề xuất các hướng mở rộng trong tương lai.")

    doc.add_page_break()

    # ==================== CHƯƠNG 2 ====================
    add_h1("CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ NGHIÊN CỨU")

    add_h2("2.1. Tổng quan bài toán Rate Limiting trong kiến trúc Microservices và Kubernetes")
    add_h3("2.1.1. Khái niệm và vai trò của Rate Limiting")
    add_p("Kiểm soát lưu lượng (Rate Limiting) là kỹ thuật định lượng và kiểm soát tốc độ tiếp nhận hoặc xử lý các yêu cầu (requests) của một hệ thống máy tính trong một đơn vị thời gian xác định (thường tính bằng giây hoặc phút). Mục tiêu cốt lõi của Rate Limiting là bảo vệ hệ thống khỏi tình trạng kiệt quệ tài nguyên, duy trì tính ổn định của các thỏa thuận mức dịch vụ (Service Level Agreements - SLA) và ngăn ngừa các nguy cơ an ninh mạng.")
    add_p("Trong mô hình điện toán phân tán, một request gửi tới không chỉ chiếm dụng băng thông mạng mà còn tiêu tốn một phần năng lực tính toán của CPU, dung lượng bộ nhớ RAM, các luồng thực thi trong Thread Pool, và đặc biệt là các kết nối đắt đỏ trong Database Connection Pool. Khi tốc độ request gửi đến vượt quá năng lực phục vụ tối đa (Maximum Service Capacity), hệ thống sẽ rơi vào trạng thái hàng đợi quá tải, dẫn đến hiện tượng trễ bùng nổ (Latency Explosion) và cuối cùng là sự cố sập ứng dụng (Crash).")

    add_h3("2.1.2. Thách thức quá tải trong môi trường Cloud-Native")
    add_p("Trong môi trường Kubernetes, các microservice được đóng gói trong các container và vận hành dưới dạng các Pod độc lập. Mặc dù Kubernetes hỗ trợ cơ chế tự động mở rộng theo chiều ngang (Horizontal Pod Autoscaler - HPA), cơ chế này tồn tại độ trễ phản hồi đáng kể (Cool-down delay, thường mất từ 1 đến 3 phút để phát hiện tải, cấp phát node mới, kéo container image và khởi động ứng dụng). Trong khoảng thời gian trễ này, một đợt bùng nổ lưu lượng đột ngột hoàn toàn có thể đánh gục toàn bộ các Pod đang chạy trước khi HPA kịp can thiệp.")
    add_p("Đặc biệt nguy hiểm là hiện tượng sụp đổ dây chuyền (Cascading Failure). Hãy xét một chuỗi phụ thuộc: API Gateway -> Order Service -> Payment Service -> Database. Nếu Order Service bị quá tải và phản hồi chậm, API Gateway sẽ phải duy trì hàng ngàn kết nối mở chờ đợi. Khi Thread Pool của Gateway bị cạn kiệt, toàn bộ các dịch vụ độc lập khác (như Product Catalog, User Profile) cũng sẽ bị phong tỏa theo, biến một sự cố nghẽn tải cục bộ thành thảm họa sập toàn bộ hệ thống doanh nghiệp.")

    add_h3("2.1.3. Mô hình triển khai tại API Gateway (Non-intrusive Architecture)")
    add_p("Để ngăn chặn triệt để nguy cơ quá tải ngay từ vòng ngoài, giải pháp tối ưu là triển khai Rate Limiting tại tầng biên: Ingress API Gateway. Lợi ích vượt trội của cách tiếp cận này bao gồm:")
    add_bullet("Tuyến phòng thủ vòng ngoài (Edge Defense):", "Mọi request vi phạm ngưỡng cho phép sẽ bị chặn đứng ngay tại Gateway và trả về mã lỗi HTTP 429 (Too Many Requests), hoàn toàn không được chuyển tiếp vào mạng nội bộ, bảo tồn 100% tài nguyên CPU và bộ nhớ cho backend.")
    add_bullet("Tính chất phi xâm lấn (Non-intrusive / Separation of Concerns):", "Toàn bộ logic bảo vệ được quản lý tập trung tại hạ tầng mạng. Đội ngũ kỹ sư phát triển backend không cần tích hợp các thư viện phức tạp, không phải viết lại code nghiệp vụ, và hoàn toàn độc lập với ngôn ngữ lập trình của các microservices (Java, Python, Go, Node.js...).")

    add_h2("2.2. Phân tích và so sánh các thuật toán Rate Limiting truyền thống")
    add_p("Để thiết kế một cơ chế kiểm soát tối ưu, việc phân tích thấu đáo bản chất thuật toán của các giải pháp truyền thống là bước đi mang tính quyết định.")

    add_h3("2.2.1. Thuật toán Fixed Window Counter (Bộ đếm cửa sổ cố định)")
    add_p("Nguyên lý hoạt động: Dòng thời gian được chia thành các khối cửa sổ tĩnh liên tiếp có kích thước T (ví dụ: [00:00, 00:01), [00:01, 00:02)...). Mỗi cửa sổ duy trì một biến đếm nguyên (Counter). Khi một request đến tại thời điểm t, hệ thống xác định khóa cửa sổ Window_ID = floor(t / T). Nếu Counter < L (ngưỡng giới hạn), request được chấp nhận và Counter tăng thêm 1; ngược lại, hệ thống trả về mã lỗi HTTP 429.")
    add_callout(
        "Lỗ hổng chí mạng (Boundary Burst Condition):\\n"
        "Nếu kẻ tấn công gửi L request vào 1 giây cuối cùng của cửa sổ 1 (thời điểm 00:00:59) và tiếp tục gửi thêm L request vào 1 giây đầu tiên của cửa sổ 2 (thời điểm 00:01:00), cả 2L request này đều được coi là hợp lệ theo nguyên lý Fixed Window. Kết quả là trong khoảng thời gian vỏn vẹn 2 giây, hệ thống phải gánh chịu lưu lượng gấp đôi ngưỡng thiết kế (2L requests), đủ để làm tê liệt các dịch vụ backend mỏng manh.",
        "ĐÁNH GIÁ NGUY CƠ FIXED WINDOW"
    )

    add_h3("2.2.2. Thuật toán Leaky Bucket (Thùng rò rỉ)")
    add_p("Nguyên lý hoạt động: Mô phỏng hình ảnh một chiếc thùng đáy thủng có dung tích chứa tối đa là C. Mọi request gửi đến được đổ vào thùng (tương ứng hàng đợi FIFO). Tại đáy thùng, các request 'rò rỉ' ra ngoài để chuyển cho backend xử lý với một tốc độ không đổi r (requests/giây). Nếu thùng đầy (hàng đợi vượt quá dung tích C), các request mới đến sẽ tràn ra ngoài và bị hủy bỏ lập tức.")
    add_bullet("Ưu điểm:", "Làm phẳng lưu lượng tuyệt đối (Traffic Smoothing), bảo đảm backend chỉ tiếp nhận tải với một tốc độ hoàn toàn cố định, loại bỏ triệt để mọi biến động.")
    add_bullet("Nhược điểm nghiêm trọng:", "Triệt tiêu hoàn toàn khả năng chịu tải bùng nổ hợp lệ (Burst Tolerance). Ngay cả khi backend đang hoàn toàn rỗi tài nguyên, một nhóm request hợp lệ gửi cùng lúc vẫn bị ép phải xếp hàng đợi rò rỉ dần, gây ra sự gia tăng nhân tạo vô lý cho thời gian trễ phản hồi (High Queuing Latency).")

    add_h3("2.2.3. Thuật toán Token Bucket (Thùng thẻ bài)")
    add_p("Nguyên lý hoạt động: Một thùng chứa có dung tích tối đa là B token. Một quy trình định kỳ bơm token vào thùng với tốc độ không đổi là R token/giây; nếu thùng đầy, token mới sẽ bị bỏ đi. Khi một request gửi đến, nó phải rút 1 token ra khỏi thùng để được quyền đi tiếp vào backend; nếu thùng hết token, request bị từ chối ngay lập tức.")
    add_bullet("Ưu điểm:", "Cho phép xử lý các đợt bùng nổ lưu lượng hợp lệ trong giới hạn dung lượng thùng B, đồng thời vẫn bảo đảm tốc độ trung bình dài hạn không vượt quá R token/giây.")
    add_bullet("Hạn chế trong môi trường phân tán:", "Để vận hành Token Bucket trên nhiều replica của Gateway, hệ thống phải lưu timestamp lần nạp token cuối cùng và số lượng token hiện có lên Redis. Mỗi request đòi hỏi thực hiện chuỗi thao tác Đọc - Tính toán số token mới sinh - Trừ token - Ghi lại (Read-Modify-Write). Thao tác này đòi hỏi khóa phân tán hoặc Script Lua phức tạp, tạo áp lực tính toán rất lớn lên CPU của Redis khi thông lượng đạt hàng chục ngàn RPS.")

    add_h3("2.2.4. Thuật toán Sliding Window Log (Nhật ký cửa sổ trượt)")
    add_p("Nguyên lý hoạt động: Hệ thống ghi lại chính xác mốc thời gian (timestamp) của từng request được chấp thuận vào một cấu trúc danh sách có thứ tự (như Redis Sorted Set - ZSET). Khi một request mới đến tại thời điểm t, thuật toán thực hiện: (1) Xóa toàn bộ các bản ghi timestamp cũ hơn thời điểm (t - T); (2) Đếm tổng số timestamp còn lại trong khoảng [t - T, t]; (3) Nếu số lượng nhỏ hơn ngưỡng L, ghi nhận timestamp mới và cho qua, ngược lại từ chối.")
    add_bullet("Ưu điểm:", "Đạt độ chính xác tuyệt đối 100%, loại bỏ hoàn toàn lỗi ranh giới thời gian.")
    add_bullet("Hạn chế bộ nhớ:", "Độ phức tạp không gian là O(N), với N là tổng số lượng request trong cửa sổ. Nếu một API tiếp nhận 100.000 requests/phút, hệ thống phải lưu trữ 100.000 phần tử trong RAM cho mỗi địa chỉ IP. Điều này sẽ nhanh chóng làm cạn kiệt bộ nhớ Redis khi phục vụ hàng triệu người dùng đồng thời.")

    add_h3("2.2.5. Thuật toán Sliding Window Counter (Giải pháp đề xuất của đề tài)")
    add_p("Nhận thấy các hạn chế cố hữu của các giải thuật trên, đề tài lựa chọn thuật toán Sliding Window Counter (Bộ đếm cửa sổ trượt). Đây là giải pháp lai kết hợp giữa tính gọn nhẹ tài nguyên của Fixed Window và độ chính xác của Sliding Window Log thông qua nguyên lý nội suy tỷ trọng thời gian (Time-Window Interpolation).")
    add_p("Nguyên lý toán học: Giả định rằng lưu lượng trong cửa sổ liền trước phân bố đều theo thời gian. Khi một request đến tại thời điểm t thuộc cửa sổ hiện tại có độ dài T, vị trí tương đối của thời điểm t so với mốc bắt đầu cửa sổ t_start được xác định. Số lượng request ước tính nằm trọn vẹn trong khoảng cửa sổ trượt [t - T, t] được tính theo công thức nội suy:")
    
    add_callout(
        "Count_sliding = Count_current + Count_previous * (1 - (t - t_start) / T)\\n\\n"
        "Trong đó:\\n"
        "• Count_current: Số lượng request đã được chấp thuận trong cửa sổ hiện tại.\\n"
        "• Count_previous: Tổng số lượng request đã được chấp thuận trong cửa sổ liền trước.\\n"
        "• (1 - (t - t_start) / T): Hệ số suy giảm trọng số (Time Decay Weight) đại diện cho phần diện tích thời gian của cửa sổ trước chồng lấn vào cửa sổ trượt.",
        "CÔNG THỨC NỘI SUY SLIDING WINDOW COUNTER"
    )
    
    add_bullet("Đặc tính hiệu năng:", "Độ phức tạp thời gian là O(1) và độ phức tạp không gian là O(1) cho mỗi IP (chỉ cần lưu đúng 2 số nguyên đại diện cho 2 block).")
    add_bullet("Độ chính xác:", "Các nghiên cứu và thực nghiệm công nghiệp của Cloudflare chỉ ra rằng sai số tối đa của phương pháp nội suy này chỉ dao động quanh mức ~5% đối với các đợt biến động bất thường, hoàn toàn chấp nhận được trong kiểm soát lưu lượng thực tế đổi lại sự tối ưu tuyệt đối về hiệu năng bộ nhớ.")

    add_h3("2.2.6. Bảng so sánh tổng hợp các giải thuật Rate Limiting")
    add_p("Bảng 2.1 tổng hợp sự so sánh toàn diện giữa 5 giải thuật kinh điển:")
    algo_headers = ["Tiêu chí đánh giá", "Fixed Window", "Leaky Bucket", "Token Bucket", "Sliding Window Log", "Sliding Window Counter"]
    algo_data = [
        ["Độ phức tạp thời gian", "O(1)", "O(1)", "O(1)", "O(log N)", "O(1)"],
        ["Độ phức tạp không gian", "O(1)", "O(C)", "O(1)", "O(N) - Tốn RAM", "O(1) - Tối ưu"],
        ["Chính xác tại ranh giới", "Rất kém (Lỗi x2)", "Tốt", "Tốt", "Tuyệt đối (100%)", "Rất tốt (~95%)"],
        ["Dung sai lưu lượng Burst", "Có (nhưng lỗi)", "Không (Làm phẳng)", "Có (trong biên B)", "Có", "Có (chính xác)"],
        ["Đồng bộ phân tán", "Rất đơn giản", "Phức tạp", "Trung bình / Cao", "Rất nặng Redis", "Đơn giản & Nhẹ"],
        ["Áp dụng thực tiễn", "Hạn chế", "Traffic shaping", "API Gateway", "Ít dùng (tốn RAM)", "Chuẩn Cloud-Native"]
    ]
    add_table_data(algo_headers, algo_data, [1.5, 1.0, 1.0, 1.0, 1.0, 1.0])

    add_h2("2.3. Cơ chế xác định ngưỡng: Static Threshold vs. Adaptive Threshold")
    add_h3("2.3.1. Hạn chế của cơ chế ngưỡng tĩnh (Static Threshold)")
    add_p("Trong đại đa số các hệ thống hiện tại, ngưỡng giới hạn tốc độ L được cấu hình thủ công dưới dạng một hằng số cố định (ví dụ: limit = 100 RPS/IP). Cách tiếp cận này bộc lộ sự bất lực hoàn toàn trước tính chất động của môi trường Cloud-Native:")
    add_bullet("Rủi ro chặn nhầm (Over-blocking / False Positive):", "Vào các đợt sự kiện khuyến mãi lớn, lượng truy cập từ các khách hàng thân thiết tăng đột biến. Khi đó, tài nguyên của cụm Kubernetes vẫn đang rất dồi dào (CPU chỉ 30%), nhưng hệ thống Gateway lại chặn đứng các request này bằng lỗi HTTP 429 chỉ vì vượt qua ngưỡng tĩnh cứng nhắc, gây tổn thất doanh thu trực tiếp cho doanh nghiệp.")
    add_bullet("Rủi ro bảo vệ thiếu (Under-protection):", "Khi một dịch vụ cơ sở dữ liệu phía sau gặp sự cố nghẽn khóa (Deadlock) hoặc suy giảm hiệu năng, khả năng chịu tải của backend có thể tụt từ 100 RPS xuống còn 30 RPS. Lúc này, Gateway vẫn duy trì ngưỡng tĩnh 100 RPS, tiếp tục cho phép 100 RPS đổ dồn vào một dịch vụ chỉ xử lý được 30 RPS, dẫn tới sập hoàn toàn hệ thống.")

    add_h3("2.3.2. Nguyên lý ngưỡng động thích ứng (Adaptive Threshold)")
    add_p("Để khắc phục triệt để nghịch lý trên, giải pháp Adaptive Threshold biến ngưỡng giới hạn thành một hàm biến thiên theo thời gian: Threshold = f(t). Hệ thống liên tục quan sát lưu lượng thực tế, đo lường độ phân tán và tự động nâng hoặc hạ ngưỡng bảo vệ tương ứng với năng lực thực tế của hệ thống tại từng thời điểm.")
    add_p("Bảng 2.2 làm rõ sự đối lập giữa hai cơ chế tiếp cận:")
    cmp_headers = ["Đặc tính so sánh", "Cơ chế ngưỡng tĩnh (Static)", "Cơ chế ngưỡng thích ứng (Adaptive)"]
    cmp_data = [
        ["Cơ chế xác định ngưỡng", "Cấu hình thủ công cứng trong file YAML", "Tự động tính toán liên tục theo thời gian thực"],
        ["Khả năng thích ứng biến động tải", "Hoàn toàn không có, cứng nhắc", "Rất linh hoạt, tự động mở rộng dải ngưỡng"],
        ["Rủi ro từ chối nhầm (False Positive)", "Rất cao vào giờ cao điểm / flash sales", "Rất thấp, tự động dung sai cho burst hợp lệ"],
        ["Khả năng bảo vệ khi suy thoái", "Kém, dễ để lọt tải gây sập hệ thống", "Tốt, tự động hạ ngưỡng bảo vệ theo trần an toàn"],
        ["Chi phí quản trị vận hành", "Tốn nhiều công sức tinh chỉnh thủ công", "Tự vận hành (Zero-touch Configuration)"]
    ]
    add_table_data(cmp_headers, cmp_data, [2.0, 2.2, 2.3])

    add_h2("2.4. Cơ sở toán học của cơ chế thích ứng và mô hình điều khiển phản hồi")
    add_h3("2.4.1. Mô hình điều khiển tự trị MAPE-K")
    add_p("Hệ thống thích ứng trong đề tài được chuẩn hóa kiến trúc dựa trên mô hình vòng lặp điều khiển tự trị nổi tiếng MAPE-K (Monitor - Analyze - Plan - Execute - Knowledge) do tập đoàn IBM đề xuất:")
    add_bullet("M (Monitor - Thu thập):", "Adaptive Threshold Controller định kỳ truy vấn Prometheus để lấy giá trị lưu lượng thực tế X(t) được đẩy lên từ Kong Gateway.")
    add_bullet("A (Analyze - Phân tích):", "Bộ điều khiển áp dụng công thức EWMA để lọc nhiễu và tính toán độ lệch chuẩn Rolling StdDev trên cửa sổ mẫu lịch sử gần nhất.")
    add_bullet("P (Plan - Lập kế hoạch):", "Tính toán ngưỡng lý thuyết và chạy qua bộ lọc kẹp biên an toàn (Safety Clamping) để xác định giá trị Threshold(t) tối ưu.")
    add_bullet("E (Execute - Thực thi):", "Gọi trực tiếp Kong Admin API để cập nhật tức thì cấu hình Rate Limiting mới xuống các Gateway Pod.")
    add_bullet("K (Knowledge - Tri thức):", "Lưu trữ lịch sử chuỗi thời gian, các siêu tham số cấu hình và các trạng thái học được của hệ thống.")

    add_h3("2.4.2. Thuật toán trung bình trượt có trọng số mũ EWMA")
    add_p("Để theo dõi xu hướng biến động của lưu lượng truy cập mà không bị tác động quá mức bởi các đột biến ngẫu nhiên nhất thời (noise), đề tài sử dụng bộ lọc trung bình trượt có trọng số mũ EWMA (Exponentially Weighted Moving Average). Công thức toán học đệ quy được định nghĩa như sau:")
    add_callout(
        "EWMA(t) = alpha * X(t) + (1 - alpha) * EWMA(t - 1)\\n\\n"
        "Trong đó:\\n"
        "• X(t): Giá trị lưu lượng thực tế đo được tại chu kỳ điều khiển t (tính bằng RPS).\\n"
        "• EWMA(t - 1): Giá trị trung bình trượt đã tính ở chu kỳ liền trước.\\n"
        "• alpha: Hệ số làm mịn (Smoothing Factor) nằm trong khoảng (0, 1].",
        "CÔNG THỨC LÀM MỊN EWMA"
    )
    add_p("Ý nghĩa của hệ số alpha: alpha quyết định tốc độ suy giảm trọng số của các quan sát trong quá khứ. Nếu alpha lớn (tiến gần 1), mô hình phản ứng cực kỳ nhanh nhạy với biến động tức thời nhưng dễ bị ảnh hưởng bởi nhiễu. Ngược lại, nếu alpha nhỏ (tiến gần 0), mô hình có quán tính cao, phản ánh xu hướng dài hạn mượt mà nhưng phản ứng chậm trước các thay đổi thực sự.")

    add_h3("2.4.3. Phân tích độ biến động với độ lệch chuẩn trượt (Rolling Standard Deviation)")
    add_p("Chỉ sử dụng giá trị trung bình EWMA là chưa đủ, bởi vì lưu lượng mạng luôn có dao động tự nhiên quanh mức trung bình. Để xác lập một khoảng dung sai an toàn, hệ thống tính toán độ lệch chuẩn mẫu hiệu chỉnh (Sample Standard Deviation) trên một cửa sổ W mẫu quan sát gần nhất:")
    add_callout(
        "StdDev_W(t) = sqrt( (1 / (W - 1)) * SUM_{i=0}^{W-1} (X(t - i) - Mean_W(t))^2 )\\n\\n"
        "Trong đó:\\n"
        "• W: Kích thước cửa sổ trượt lịch sử (ví dụ: W = 10 mẫu chu kỳ).\\n"
        "• Mean_W(t): Giá trị trung bình số học của W mẫu lưu lượng gần nhất.\\n"
        "• StdDev_W(t): Độ lệch chuẩn phản ánh mức độ phân tán và biến động ngẫu nhiên của tải.",
        "CÔNG THỨC ĐỘ LỆCH CHUẨN MẪU"
    )

    add_h3("2.4.4. Công thức tính toán ngưỡng thích ứng và bộ kẹp biên an toàn (Safety Clamping)")
    add_p("Kết hợp xu hướng trung bình dài hạn (EWMA) và độ biến động ngẫu nhiên (StdDev), ngưỡng giới hạn tính toán lý thuyết được xác định:")
    add_p("Threshold_raw(t) = EWMA(t) + k * StdDev_W(t)", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True)
    add_p("Hệ số k (Tolerance Multiplier) đóng vai trò xác lập khoảng tin cậy thống kê (theo nguyên lý phân phối chuẩn, k = 2 tương ứng vùng tin cậy xấp xỉ 95%, k = 3 tương ứng 99.7%).")
    add_p("Tuy nhiên, trong các tình huống cực đoan (như hệ thống vừa khởi động khi chưa có traffic, hoặc khi xảy ra tấn công ồ ạt kéo dài làm thổi phồng cả EWMA lẫn StdDev), giá trị Threshold_raw có thể bị trượt ra ngoài ranh giới cho phép. Do đó, đề tài thiết kế một bộ kẹp biên an toàn 2 đầu (Safety Clamping):")
    add_callout(
        "Threshold(t) = max( Threshold_min, min( Threshold_max, Threshold_raw(t) ) )\\n\\n"
        "Trong đó:\\n"
        "• Threshold_min: Ngưỡng sàn bảo vệ tối thiểu, bảo đảm rằng hệ thống không bao giờ tự động hạ ngưỡng xuống quá thấp làm nghẽn dịch vụ người dùng cơ bản.\\n"
        "• Threshold_max: Ngưỡng trần bảo vệ tuyệt đối, được tính toán dựa trên giới hạn chịu tải tới hạn của hạ tầng phần cứng backend (CPU/Database), bảo đảm không một đợt tấn công nào có thể đẩy ngưỡng vượt quá năng lực phục vụ tối đa.",
        "CƠ CHẾ KẸP BIÊN AN TOÀN (SAFETY CLAMPING)"
    )

    add_h2("2.5. Tổng quan các công trình nghiên cứu và giải pháp liên quan (Related Work)")
    add_p("Để khẳng định vị trí học thuật và đóng góp mới của đề tài, các giải pháp công nghiệp và học thuật tiêu biểu trên thế giới được khảo cứu và đối chiếu:")
    add_h3("2.5.1. Lyft / Envoy Rate Limit Service")
    add_p("Envoy Proxy cung cấp một dịch vụ Rate Limit ngoài băng giao tiếp qua giao thức gRPC. Mặc dù hỗ trợ kiến trúc phân tán rất tốt và tích hợp sâu với Service Mesh (Istio), giải pháp của Lyft hoàn toàn dựa trên các tập luật cấu hình tĩnh (Static Descriptor Rules). Quản trị viên phải định nghĩa thủ công giới hạn cho từng loại request, do đó hoàn toàn không có khả năng tự động thích ứng với trạng thái tải thực tế.")

    add_h3("2.5.2. Netflix Concurrency Limits")
    add_p("Năm 2018, Netflix giới thiệu thư viện Concurrency Limits áp dụng các thuật toán điều khiển tắc nghẽn của giao thức TCP (như TCP Vegas và Gradient Algorithm) để tự động điều chỉnh số lượng luồng đồng thời dựa trên thời gian trễ khứ hồi RTT (Round Trip Time). Khi RTT tăng cao (dấu hiệu backend bắt đầu nghẽn), thuật toán sẽ chủ động hạ giới hạn kết nối.")
    add_bullet("Hạn chế so với đề tài:", "Giải pháp của Netflix mang tính chất xâm lấn (Intrusive), đòi hỏi phải tích hợp trực tiếp thư viện Java/gRPC vào từng microservice, không thể áp dụng cho các hệ sinh thái đa ngôn ngữ hoặc các ứng dụng đóng kín mã nguồn.")

    add_h3("2.5.3. Google SRE Client-Side Adaptive Throttling")
    add_p("Trong cuốn cẩm nang kỹ nghệ độ tin cậy Site Reliability Engineering (SRE), các kỹ sư Google đề xuất kỹ thuật Adaptive Throttling tại phía Client. Client tự động tính toán xác suất loại bỏ request dựa trên tỷ lệ giữa số request gửi đi và số request được backend chấp nhận thành công.")
    add_bullet("Hạn chế so với đề tài:", "Giải pháp này hoàn toàn phụ thuộc vào sự tuân thủ tự nguyện của Client. Nó hoàn toàn vô hiệu trước các cuộc tấn công DDoS, botnet độc hại hoặc các client bên ngoài không nằm dưới quyền kiểm soát của tổ chức.")

    add_h3("2.5.4. Bảng đối chiếu các công trình liên quan và tính mới của đề tài")
    add_p("Bảng 2.3 tổng hợp sự so sánh toàn diện giữa các công trình với giải pháp đề xuất của đề tài:")
    rw_headers = ["Giải pháp / Công trình", "Vị trí triển khai", "Cơ chế ngưỡng", "Ưu điểm nổi bật", "Hạn chế so với đề tài"]
    rw_data = [
        ["Envoy Rate Limit (Lyft)", "Ingress / Service Mesh", "Static Rules (Cấu hình cứng)", "Phân tán tốt, chuẩn gRPC", "Ngưỡng tĩnh, không thích ứng"],
        ["Cloudflare / AWS Gateway", "Cloud Edge / CDN", "Static Tiered Limits", "Chịu tải toàn cầu rất lớn", "Đóng kín, chi phí rất cao"],
        ["Netflix Concurrency Limits", "Client SDK / Inside Service", "Adaptive TCP Vegas (Latency)", "Tự động hạ ngưỡng theo RTT", "Xâm lấn, phải sửa code dịch vụ"],
        ["Google SRE Throttling", "Client Library", "Client Drop Probability", "Giảm tải hiệu quả cho backend", "Vô hiệu trước client độc hại/DDoS"],
        ["Đề tài đề xuất", "Kong API Gateway + K8s", "Feedback Loop (EWMA+StdDev)", "Phi xâm lấn, bảo vệ tại biên", "Độ trễ chu kỳ phản hồi 10-15s"]
    ]
    add_table_data(rw_headers, rw_data, [1.5, 1.2, 1.3, 1.3, 1.2])

    add_callout(
        "TÍNH MỚI VÀ ĐÓNG GÓP HỌC THUẬT CỦA ĐỀ TÀI:\\n"
        "1. Kiến trúc bảo vệ biên phi xâm lấn (Non-intrusive Edge Defense): Kết hợp kiểm soát lưu lượng tại Ingress Gateway với vòng lặp điều khiển ngoài băng, bảo vệ toàn diện hệ thống mà không cần sửa đổi bất kỳ dòng mã nào của ứng dụng nghiệp vụ.\\n"
        "2. Thuật toán thích ứng hai tham số tối ưu tài nguyên: Kết hợp cả xu thế dài hạn (EWMA) và độ biến động ngẫu nhiên (Rolling StdDev) kèm kẹp biên an toàn, phân biệt chính xác giữa đột biến tải hợp lệ (Flash Crowd) và tấn công bất thường với chi phí tính toán O(1).",
        "ĐÓNG GÓP MỚI CỦA ĐỀ TÀI"
    )

    add_h2("2.6. Hệ sinh thái công nghệ nghiên cứu và triển khai")
    add_p("Để hiện thực hóa giải pháp thành một hệ thống hoàn chỉnh có tính ứng dụng cao, đề tài đã lựa chọn và làm chủ một hệ sinh thái công nghệ Cloud-Native chuẩn mực:")
    add_bullet("1. Nền tảng điều phối cụm Kubernetes (K8s):", "Đóng vai trò là nền tảng hạ tầng cốt lõi, quản lý vòng đời, phân bổ tài nguyên, điều phối mạng nội bộ và hỗ trợ tự động mở rộng Pod.")
    add_bullet("2. Kong API Gateway:", "Cổng ngõ API Gateway mã nguồn mở hàng đầu thế giới được xây dựng trên nền tảng Nginx và OpenResty/Lua, đạt thông lượng xử lý cực cao với độ trễ micro-giây. Kong cung cấp sẵn kiến trúc Plugin cho phép can thiệp vào vòng đời xử lý request HTTP.")
    add_bullet("3. Cơ sở dữ liệu bộ nhớ In-Memory Redis:", "Lưu trữ trạng thái các bộ đếm Sliding Window Counter tập trung. Nhờ cấu trúc dữ liệu tối ưu trong RAM và khả năng thực thi Script Lua đơn luồng nguyên tử, Redis giải quyết triệt để bài toán đồng bộ trạng thái khi Kong Gateway chạy nhiều bản sao (Multi-replica).")
    add_bullet("4. Hệ thống giám sát Prometheus & Grafana:", "Prometheus liên tục cào (scrape) các số liệu thống kê lưu lượng từ Kong Gateway theo định dạng Time-Series. Grafana cung cấp giao diện trực quan hóa thời gian thực về lưu lượng truy cập và ngưỡng thích ứng.")
    add_bullet("5. Công cụ kiểm thử tải Apache JMeter:", "Bộ công cụ mã nguồn mở tiêu chuẩn công nghiệp dùng để thiết kế và thực thi các kịch bản kiểm thử tải đa luồng, mô phỏng chính xác hành vi của hàng ngàn người dùng đồng thời.")

    add_p("Bảng 2.4 tóm tắt vai trò và thông số của các thành phần công nghệ:")
    tech_headers = ["Thành phần", "Công nghệ sử dụng", "Vai trò trong hệ thống", "Phiên bản / Đặc tả"]
    tech_data = [
        ["Container Orchestrator", "Kubernetes", "Điều phối hạ tầng, quản lý Pods, mạng và dịch vụ", "v1.28+"],
        ["Ingress API Gateway", "Kong Gateway", "Thực thi Rate Limiting tại tầng biên, tiếp nhận traffic", "v3.6+ (OpenResty)"],
        ["Central State Store", "Redis In-Memory", "Lưu trữ bộ đếm cửa sổ trượt tập trung, chạy Script Lua", "v7.2+"],
        ["Adaptive Controller", "Python 3.11+", "Hiện thực vòng lặp MAPE-K, tính toán EWMA & StdDev", "Tự phát triển (Custom)"],
        ["Metrics Collector", "Prometheus", "Thu thập và lưu trữ số liệu chuỗi thời gian của Gateway", "v2.45+"],
        ["Visualization", "Grafana", "Trực quan hóa dashboard lưu lượng và ngưỡng thích ứng", "v10.0+"],
        ["Load Generator", "Apache JMeter", "Tạo tải kiểm thử theo kịch bản Normal, Spike, Attack", "v5.6+"]
    ]
    add_table_data(tech_headers, tech_data, [1.5, 1.4, 2.3, 1.3])

    add_h2("2.7. Tóm tắt nội dung Phần 1 và định hướng Phần 2")
    add_p("Chương 1 và Chương 2 thuộc Phần 1 của đồ án đã hoàn thành trọn vẹn các mục tiêu nghiên cứu lý thuyết:")
    add_bullet("-", "Làm rõ tính cấp thiết của bài toán kiểm soát lưu lượng thích ứng trong môi trường Cloud-Native Kubernetes.")
    add_bullet("-", "Phân tích, chứng minh toán học và đối sánh toàn diện 5 giải thuật Rate Limiting kinh điển, khẳng định ưu thế vượt trội về hiệu năng và độ chính xác của Sliding Window Counter.")
    add_bullet("-", "Xây dựng nền tảng toán học vững chắc cho cơ chế Adaptive Threshold dựa trên mô hình điều khiển MAPE-K kết hợp bộ lọc EWMA, Rolling StdDev và cơ chế kẹp biên an toàn.")
    add_bullet("-", "Khảo cứu sâu sắc các công trình nghiên cứu trên thế giới, chỉ rõ tính mới và các đóng góp học thuật của đề tài.")
    add_bullet("-", "Xác lập và làm chủ hệ sinh thái công nghệ Cloud-Native phục vụ triển khai.")
    add_p("Những kết quả nghiên cứu lý thuyết trong Phần 1 là cơ sở khoa học trực tiếp để bước vào thực hiện PHẦN 2: THIẾT KẾ VÀ HIỆN THỰC HÓA HỆ THỐNG, với trọng tâm là thiết kế chi tiết kiến trúc phân tầng, lập trình Script Lua nguyên tử trên Redis, xây dựng mã nguồn Adaptive Threshold Controller bằng Python và tự động hóa triển khai bằng Helm Chart.")

    # ==================== TÀI LIỆU THAM KHẢO ====================
    add_h1("TÀI LIỆU THAM KHẢO PHẦN 1")
    refs = [
        "[1] Beyer, B., Jones, C., Petoff, J., & Murphy, N. R. (2016). Site Reliability Engineering: How Google Runs Production Systems. O'Reilly Media, Inc. (Chương 21: Addressing Cascading Failures).",
        "[2] Netflix Technology Blog (2018). Performance Under Load: Adaptive Concurrency Limits. Netflix Open Source Software.",
        "[3] Lyft Engineering (2017). Announcing Envoy Rate Limit Service. Lyft Technology Blog.",
        "[4] Cloudflare Engineering (2020). How We Built Rate Limiting Capable of Handling Billions of Requests per Day. Cloudflare Blog.",
        "[5] Kephart, J. O., & Chess, D. M. (2003). The Vision of Autonomic Computing. IEEE Computer, 36(1), 41-50. (Nền tảng mô hình MAPE-K).",
        "[6] Hunter, J. S. (1986). The Exponentially Weighted Moving Average. Journal of Quality Technology, 18(4), 203-210.",
        "[7] Burns, B., Grant, B., Oppenheimer, D., Brewer, E., & Wilkes, J. (2016). Borg, Omega, and Kubernetes. Communications of the ACM, 59(5), 50-57.",
        "[8] Kong Inc. (2024). Kong Gateway Documentation: Rate Limiting Advanced Plugin Architecture. Kong Docs Official.",
        "[9] Redis Ltd. (2024). Redis Programmability and Lua Scripting: Atomicity and Performance. Redis Official Documentation.",
        "[10] Apache Software Foundation (2024). Apache JMeter User's Manual: Distributed Load Testing and Component Reference."
    ]
    for r in refs:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.2
        run = p.add_run(r)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(11.5)

    doc.save(filepath)
    print(f"Report generated successfully at: {filepath}")

if __name__ == "__main__":
    output_path = "d:/Đề tài nghiên cứu/Bao_Cao_Tien_Do_Phan_1.docx"
    build_docx_report(output_path)
