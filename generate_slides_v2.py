# -*- coding: utf-8 -*-
import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# 1. Định nghĩa bảng màu (Premium Theme - Police / Firefighting)
NAVY = RGBColor(11, 27, 61)         # Deep Navy Blue (#0B1B3D) - Màu chủ đạo
RED = RGBColor(211, 47, 47)         # Crimson Red (#D32F2F) - Màu nhấn cứu hỏa
BG_LIGHT = RGBColor(248, 249, 250)   # Light Gray (#F8F9FA) - Màu nền slide nội dung
WHITE = RGBColor(255, 255, 255)     # White (#FFFFFF)
DARK_GRAY = RGBColor(40, 44, 48)     # Dark Gray (#282C30) - Chữ thân slide
LIGHT_GRAY = RGBColor(241, 243, 244) # Light Gray (#F1F3F4) - Màu thẻ phụ
GREEN = RGBColor(16, 185, 129)       # Success Green (#10B981)
YELLOW = RGBColor(245, 158, 11)      # Amber/Yellow (#F59E0B)

FONT_NAME = "Segoe UI"  # Font chữ hiện đại, rõ nét

def create_cover_slide(prs, title, subtitle, metadata):
    """Tạo slide bìa nền xanh Navy đậm chuyên nghiệp"""
    blank_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(blank_layout)
    
    # Nền Navy đậm
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = NAVY
    bg.line.fill.background()
    
    # Vạch đỏ dọc bên trái làm điểm nhấn nghệ thuật
    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.25), prs.slide_height)
    accent.fill.solid()
    accent.fill.fore_color.rgb = RED
    accent.line.fill.background()
    
    # Hộp văn bản tiêu đề chính
    tx_box = slide.shapes.add_textbox(Inches(1.2), Inches(1.5), Inches(11.0), Inches(5.0))
    tf = tx_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT_NAME
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.space_after = Pt(24)
    
    p2 = tf.add_paragraph()
    p2.text = subtitle
    p2.font.name = FONT_NAME
    p2.font.size = Pt(20)
    p2.font.bold = True
    p2.font.color.rgb = RED
    p2.space_after = Pt(50)
    
    for meta in metadata:
        p_meta = tf.add_paragraph()
        p_meta.text = meta
        p_meta.font.name = FONT_NAME
        p_meta.font.size = Pt(16)
        p_meta.font.color.rgb = RGBColor(180, 195, 215)
        p_meta.space_after = Pt(6)
        
    return slide

def create_base_slide(prs, title, subtitle=""):
    """Tạo slide nội dung tiêu chuẩn có Header Bar"""
    blank_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(blank_layout)
    
    # Nền sáng
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = BG_LIGHT
    bg.line.fill.background()
    
    # Thanh tiêu đề Navy
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2))
    header.fill.solid()
    header.fill.fore_color.rgb = NAVY
    header.line.fill.background()
    
    # Đường kẻ đỏ bên dưới thanh tiêu đề
    stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(1.2), prs.slide_width, Inches(0.08))
    stripe.fill.solid()
    stripe.fill.fore_color.rgb = RED
    stripe.line.fill.background()
    
    # Tiêu đề slide
    tx_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.1), prs.slide_width - Inches(1.2), Inches(1.0))
    tf = tx_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT_NAME
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    if subtitle:
        p2 = tf.add_paragraph()
        p2.text = subtitle.upper()
        p2.font.name = FONT_NAME
        p2.font.size = Pt(12)
        p2.font.bold = True
        p2.font.color.rgb = RED
        p2.space_before = Pt(2)
        
    # Số trang slide
    page_num_box = slide.shapes.add_textbox(prs.slide_width - Inches(1.5), prs.slide_height - Inches(0.5), Inches(1.0), Inches(0.4))
    tf_page = page_num_box.text_frame
    p_page = tf_page.paragraphs[0]
    p_page.text = f"Trang {len(prs.slides)}"
    p_page.font.name = FONT_NAME
    p_page.font.size = Pt(11)
    p_page.font.color.rgb = RGBColor(120, 120, 120)
    p_page.alignment = PP_ALIGN.RIGHT
    
    return slide

def add_card(slide, left, top, width, height, title, content_lines, card_color=WHITE, border_color=None, text_color=NAVY):
    """Vẽ một thẻ thông tin bo góc chứa tiêu đề và nội dung"""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = card_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(2)
    else:
        shape.line.fill.background()
        
    margin = Inches(0.2)
    tx_box = slide.shapes.add_textbox(left + margin, top + margin, width - (2 * margin), height - (2 * margin))
    tf = tx_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT_NAME
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = text_color
    p.space_after = Pt(12)
    
    for line in content_lines:
        p2 = tf.add_paragraph()
        p2.text = line
        p2.font.name = FONT_NAME
        p2.font.size = Pt(14)
        p2.font.color.rgb = DARK_GRAY
        p2.space_after = Pt(6)

def add_two_columns(slide, title_left, lines_left, title_right, lines_right, card_color_left=WHITE, card_color_right=WHITE, border_color_left=None, border_color_right=None):
    """Bố cục 2 cột song song"""
    col_width = Inches(5.8)
    col_height = Inches(5.0)
    top_pos = Inches(1.6)
    
    add_card(slide, Inches(0.6), top_pos, col_width, col_height, title_left, lines_left, card_color_left, border_color_left)
    add_card(slide, Inches(6.9), top_pos, col_width, col_height, title_right, lines_right, card_color_right, border_color_right)

def add_large_callout(slide, title, lines):
    """Bố cục toàn màn hình làm điểm nhấn"""
    top_pos = Inches(1.6)
    width = Inches(12.13)
    height = Inches(5.0)
    
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), top_pos, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    shape.line.color.rgb = RED
    shape.line.width = Pt(2)
    
    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), top_pos + Inches(0.2), Inches(0.12), height - Inches(0.4))
    accent.fill.solid()
    accent.fill.fore_color.rgb = RED
    accent.line.fill.background()
    
    tx_box = slide.shapes.add_textbox(Inches(0.9), top_pos + Inches(0.25), width - Inches(0.5), height - Inches(0.5))
    tf = tx_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT_NAME
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(20)
    
    for line in lines:
        p2 = tf.add_paragraph()
        p2.text = line
        p2.font.name = FONT_NAME
        p2.font.size = Pt(16)
        p2.font.color.rgb = DARK_GRAY
        p2.space_after = Pt(12)

def add_flow_steps(slide, steps):
    """Bố cục quy trình 5 bước nằm ngang"""
    num_steps = len(steps)
    top_pos = Inches(2.2)
    step_width = Inches(2.1)
    step_height = Inches(4.0)
    gap = Inches(0.3)
    
    start_left = Inches(0.6) + ((Inches(12.13) - (step_width * num_steps + gap * (num_steps - 1))) / 2)
    
    for i, (num_str, title, desc_lines) in enumerate(steps):
        left_pos = start_left + i * (step_width + gap)
        
        # Hộp chứa bước
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, top_pos, step_width, step_height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = WHITE
        shape.line.color.rgb = NAVY if i % 2 == 0 else RED
        shape.line.width = Pt(2)
        
        # Số thứ tự hình tròn
        circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, left_pos + (step_width - Inches(1.0))/2, top_pos - Inches(0.5), Inches(1.0), Inches(1.0))
        circle.fill.solid()
        circle.fill.fore_color.rgb = NAVY if i % 2 == 0 else RED
        circle.line.fill.background()
        
        tf_c = circle.text_frame
        p_c = tf_c.paragraphs[0]
        p_c.text = num_str
        p_c.font.name = FONT_NAME
        p_c.font.size = Pt(22)
        p_c.font.bold = True
        p_c.font.color.rgb = WHITE
        p_c.alignment = PP_ALIGN.CENTER
        
        # Nội dung văn bản
        tx_box = slide.shapes.add_textbox(left_pos + Inches(0.1), top_pos + Inches(0.7), step_width - Inches(0.2), step_height - Inches(0.8))
        tf = tx_box.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = FONT_NAME
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = NAVY
        p.alignment = PP_ALIGN.CENTER
        p.space_after = Pt(12)
        
        for line in desc_lines:
            p2 = tf.add_paragraph()
            p2.text = line
            p2.font.name = FONT_NAME
            p2.font.size = Pt(12)
            p2.font.color.rgb = DARK_GRAY
            p2.alignment = PP_ALIGN.CENTER
            p2.space_after = Pt(6)
            
        # Mũi tên liên kết
        if i < num_steps - 1:
            arrow = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, left_pos + step_width + Inches(0.05), top_pos + step_height/2 - Inches(0.15), gap - Inches(0.1), Inches(0.3))
            arrow.fill.solid()
            arrow.fill.fore_color.rgb = RGBColor(200, 200, 200)
            arrow.line.fill.background()

def add_metrics_layout(slide, metrics):
    """Layout 3 chỉ số số liệu lớn"""
    num_metrics = len(metrics)
    top_pos = Inches(2.2)
    card_width = Inches(3.6)
    card_height = Inches(3.8)
    gap = Inches(0.66)
    
    start_left = Inches(0.6)
    
    for i, (big_num, title, desc_lines) in enumerate(metrics):
        left_pos = start_left + i * (card_width + gap)
        
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, top_pos, card_width, card_height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = WHITE
        shape.line.color.rgb = RED if i == 0 else NAVY
        shape.line.width = Pt(2.5)
        
        # Số lớn
        tx_box = slide.shapes.add_textbox(left_pos + Inches(0.2), top_pos + Inches(0.2), card_width - Inches(0.4), Inches(1.2))
        tf = tx_box.text_frame
        p = tf.paragraphs[0]
        p.text = big_num
        p.font.name = FONT_NAME
        p.font.size = Pt(54)
        p.font.bold = True
        p.font.color.rgb = RED if i == 0 else NAVY
        p.alignment = PP_ALIGN.CENTER
        
        # Mô tả
        tx_box_desc = slide.shapes.add_textbox(left_pos + Inches(0.2), top_pos + Inches(1.4), card_width - Inches(0.4), card_height - Inches(1.6))
        tf_desc = tx_box_desc.text_frame
        tf_desc.word_wrap = True
        
        p_t = tf_desc.paragraphs[0]
        p_t.text = title
        p_t.font.name = FONT_NAME
        p_t.font.size = Pt(18)
        p_t.font.bold = True
        p_t.font.color.rgb = NAVY
        p_t.alignment = PP_ALIGN.CENTER
        p_t.space_after = Pt(10)
        
        for line in desc_lines:
            p_d = tf_desc.add_paragraph()
            p_d.text = line
            p_d.font.name = FONT_NAME
            p_d.font.size = Pt(13)
            p_d.font.color.rgb = DARK_GRAY
            p_d.alignment = PP_ALIGN.CENTER
            p_d.space_after = Pt(6)

def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # -------------------------------------------------------------
    # SLIDE 1: TRANG TIÊU ĐỀ BÌA
    # -------------------------------------------------------------
    title = "PHƯƠNG ÁN ĐỔI MỚI CÔNG NGHỆ SỐ\nTRONG TUẦN TRA & KIỂM TRA PHƯƠNG TIỆN"
    subtitle = "Số hóa quy trình kiểm tra các khoang chứa phương tiện, tích hợp IoT, AI và giám sát trực ban thời gian thực"
    metadata = [
        "Đơn vị tác chiến: Đội Cảnh sát PCCC & CNCH",
        "Giải pháp kỹ thuật: Ứng dụng Quản lý & Giám sát Số DUANCHECKV1",
        "Thời gian trình bày: Tháng 06 Năm 2026"
    ]
    create_cover_slide(prs, title, subtitle, metadata)
    
    # -------------------------------------------------------------
    # SLIDE 2: THỰC TRẠNG PHƯƠNG PHÁP CŨ
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Thực trạng Công tác Tuần tra & Kiểm tra Phương tiện", "Phần 1: Giới thiệu & Đặt vấn đề")
    add_two_columns(
        slide,
        "Quy trình thủ công truyền thống (Sổ giấy)",
        [
            "• Cán bộ trực ban phải ghi chép thông số kỹ thuật (nhiên liệu, lượng nước, lượng bọt) bằng tay trên sổ nhật ký trực ban.",
            "• Việc kiểm tra các khoang chứa phương tiện trên xe chữa cháy yêu cầu mở thủ công từng khoang và chép tay ra giấy nháp trước khi tổng hợp.",
            "• Thiếu công cụ so sánh đối chiếu trực quan vị trí bố trí quy chuẩn của trang thiết bị bên trong các khoang chứa phương tiện.",
            "• Chỉ huy đơn vị khó nắm bắt nhanh chóng và chính xác mức độ sẵn sàng chiến đấu của các xe."
        ],
        "Hạn chế và Rủi ro tồn tại ngoài thực địa",
        [
            "• Hao phí thời gian: Trung bình mất 35-45 phút cho mỗi đầu xe để kiểm tra và hoàn thành báo cáo thủ công.",
            "• Rủi ro thất lạc dữ liệu: Sổ sách giấy dễ rách nát, thông tin lịch sử tuần tra bị trôi ngày và khó tra cứu khi cần thiết.",
            "• Khó kiểm chứng: Không thể xác thực thời gian và vị trí thực tế mà cán bộ thực sự kiểm tra kỹ các khoang chứa phương tiện.",
            "• Ra quyết định chậm: Chỉ huy không có số liệu tức thời về nhiên liệu, lượng nước chữa cháy thực tế khi cần xuất xe khẩn cấp."
        ],
        card_color_right=LIGHT_GRAY, border_color_right=RED
    )
    
    # -------------------------------------------------------------
    # SLIDE 3: NHU CẦU ĐỔI MỚI
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Tầm nhìn Phát triển & Đổi mới Phương thức", "Phần 1: Giới thiệu & Đặt vấn đề")
    add_large_callout(
        slide,
        "Định hướng và các lý do thực tiễn cần đổi mới công nghệ",
        [
            "1. Chuyển đổi số toàn diện quy trình kiểm tra các khoang chứa phương tiện và trang thiết bị tác chiến ngoài hiện trường.",
            "2. Thiết lập cơ chế định danh số độc bản (kép QR Code & NFC) cho từng khoang chứa phương tiện và các thiết bị nghiệp vụ.",
            "3. Sử dụng trợ lý công nghệ (AI Voice-to-Text & Image Matching) để mô tả sự cố kỹ thuật và kiểm tra hao mòn thiết bị.",
            "4. Đồng bộ dữ liệu kiểm tra tức thì lên đám mây (Google Sheets) và tự động cập nhật nhật ký trực ban điện tử.",
            "5. Nâng cao tính kỷ luật, tự giác của cán bộ tuần ca thông qua minh bạch hóa thời gian và quy trình thực hiện.",
            "6. Cung cấp báo cáo thời gian thực trực quan giúp Lãnh đạo chủ động chỉ huy điều động phương tiện tác chiến khi có sự cố cháy nổ."
        ]
    )
    
    # -------------------------------------------------------------
    # SLIDE 4: MỤC TIÊU DỰ ÁN
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Mục tiêu Xây dựng Hệ thống Quản lý Số", "Phần 1: Giới thiệu & Đặt vấn đề")
    add_card(slide, Inches(0.6), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Số hóa Quy trình", 
             [
                 "• Phát triển ứng dụng Web di động hoạt động không cần cài đặt, truy cập nhanh qua camera điện thoại.",
                 "• Định danh và quản lý chi tiết trạng thái kiểm tra của từng khoang chứa phương tiện ngoài thực địa."
             ], border_color=NAVY)
    add_card(slide, Inches(4.76), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Giám sát Thông minh", 
             [
                 "• Trực quan hóa sơ đồ bố trí các khoang chứa phương tiện trên xe chữa cháy qua giao diện màu sắc động.",
                 "• Hỗ trợ đối chiếu ảnh quy chuẩn và ảnh thực tế của khoang chứa để phát hiện thiết bị bị thất lạc hoặc sai lệch."
             ], border_color=NAVY)
    add_card(slide, Inches(8.93), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Đồng bộ Đa kênh", 
             [
                 "• Ghi nhận thông số xe (Nước, Bọt, Nhiên liệu) tức thì lên Google Sheets.",
                 "• Đẩy thông báo tự động (Discord Webhook) kèm báo cáo chi tiết đến phòng chat trực ban thời gian thực."
             ], border_color=RED)

    # -------------------------------------------------------------
    # SLIDE 5: LỢI ÍCH CỐT LÕI MANG LẠI
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Lợi ích Cốt lõi của Giải pháp Đổi mới", "Phần 1: Giới thiệu & Đặt vấn đề")
    add_card(slide, Inches(0.6), Inches(1.6), Inches(5.8), Inches(2.35),
             "Tiết kiệm 85% thời gian",
             [
                 "Rút ngắn thời gian kiểm tra từ 40 phút xuống dưới 5 phút mỗi xe. Loại bỏ hoàn toàn thủ tục hành chính chép tay rườm rà."
             ], card_color=LIGHT_GRAY)
    add_card(slide, Inches(6.9), Inches(1.6), Inches(5.8), Inches(2.35),
             "Xác thực chính xác 100%",
             [
                 "Ràng buộc trách nhiệm tuần ban chính xác qua số hiệu CAND và mã QR/NFC định vị riêng cho từng khoang chứa phương tiện."
             ])
    add_card(slide, Inches(0.6), Inches(4.2), Inches(5.8), Inches(2.35),
             "Chỉ đạo điều động thông minh",
             [
                 "Chỉ huy biết chính xác xe nào đang sẵn sàng chiến đấu, lượng nước, lượng bọt thực tế trong téc xe là bao nhiêu trước khi điều hành xuất xe."
             ])
    add_card(slide, Inches(6.9), Inches(4.2), Inches(5.8), Inches(2.35),
             "Quản trị không cần viết mã",
             [
                 "Lãnh đạo dễ dàng thay đổi nhân sự cán bộ hoặc danh mục thiết bị trong từng khoang chứa phương tiện trực tiếp trên Google Sheets."
             ], card_color=LIGHT_GRAY)
              
    # -------------------------------------------------------------
    # SLIDE 6: TỔNG QUAN KIẾN TRÚC HỆ THỐNG
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Kiến trúc Kỹ thuật & Luồng dữ liệu", "Phần 2: Kiến trúc & Tính năng")
    add_card(slide, Inches(0.6), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Lớp Trình diễn (Frontend)", 
             [
                 "• Giao diện Web di động Responsive dùng HTML5/CSS3 Vanilla thích ứng mọi thiết bị di động.",
                 "• Mô phỏng sơ đồ các khoang chứa phương tiện trực quan bằng CSS Grid hiện đại.",
                 "• Thư viện quét mã vạch html5-qrcode tích hợp thẳng vào trình duyệt web."
             ])
    add_card(slide, Inches(4.76), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Lớp Trung gian (API RESTful)", 
             [
                 "• Google Apps Script làm API trung gian kết nối Front-end và Sheets.",
                 "• Xử lý xác thực động thông tin cán bộ, ghi nhận báo cáo và đẩy thông báo Webhook.",
                 "• Cơ chế tự động khởi tạo nhật ký ca trực ngày mới vào lúc 7h30 sáng."
             ], card_color=LIGHT_GRAY, border_color=RED)
    add_card(slide, Inches(8.93), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Lớp Lưu trữ & Thông báo", 
             [
                 "• Lưu trữ: Cơ sở dữ liệu đám mây Google Sheets (tab cán_bộ, tab kiểm tra ngày).",
                 "• Giám sát: Discord Webhook đẩy tin báo cáo ca trực định dạng Embed card.",
                 "• Bot truy vấn: Discord Bot (Node.js) nhận lệnh và truy xuất báo cáo trực ban nhanh."
             ])

    # -------------------------------------------------------------
    # SLIDE 7: CÁC TÍNH NĂNG NỔI BẬT
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Những Điểm Đổi mới Công nghệ Nổi bật", "Phần 2: Kiến trúc & Tính năng")
    add_card(slide, Inches(0.6), Inches(1.8), Inches(3.8), Inches(4.8), 
             "1. Định danh QR & NFC Kép", 
             [
                 "• Dán thẻ định danh vật lý (QR Code & thẻ chip NFC) độc bản bên ngoài từng khoang chứa phương tiện.",
                 "• Cán bộ trực quét mã để mở ngay giao diện kiểm tra của khoang đó, ngăn chặn việc báo cáo khống mà không đến hiện trường."
             ])
    add_card(slide, Inches(4.76), Inches(1.8), Inches(3.8), Inches(4.8), 
             "2. Sơ đồ Khoang chứa Động", 
             [
                 "• Bản đồ mô phỏng xe chữa cháy trực quan (Khoang trái LL1 - LL4, khoang phải RR1 - RR4, khoang bơm sau BS10).",
                 "• Tự động đổi màu thể hiện tiến độ: Xám (Chưa kiểm), Xanh dương (Đang kiểm), Xanh lá (Đã kiểm xong)."
             ], card_color=LIGHT_GRAY)
    add_card(slide, Inches(8.93), Inches(1.8), Inches(3.8), Inches(4.8), 
             "3. Đối chiếu Ảnh Quy chuẩn", 
             [
                 "• Tải ảnh mẫu quy chuẩn sắp xếp bên trong từng khoang chứa phương tiện trực tiếp trên giao diện kiểm tra.",
                 "• Hỗ trợ cán bộ so sánh tức thì thực tế với hình ảnh chuẩn chỉnh để kịp thời chấn chỉnh tác phong ngăn nắp."
             ])

    # -------------------------------------------------------------
    # SLIDE 8: QUY TRÌNH VẬN HÀNH TỔNG QUÁT (HORIZONTAL FLOW)
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Quy trình Kiểm tra & Giám sát Hàng ngày", "Phần 2: Kiến trúc & Tính năng")
    steps = [
        ("1", "Quét QR/NFC", ["Cán bộ quét mã định danh dán ngoài khoang chứa phương tiện để mở trang web."]),
        ("2", "Xác thực danh tính", ["Nhập số hiệu CAND 6 số, hệ thống tự động xác thực tên cán bộ từ cơ sở dữ liệu."]),
        ("3", "Kiểm tra khoang xe", ["Nhấp vào từng khoang chứa phương tiện trên sơ đồ, đối chiếu ảnh mẫu và tích chọn."]),
        ("4", "Cập nhật téc xe", ["Nhập các thông số vận hành xe chữa cháy (nhiên liệu, nước chữa cháy, bọt hóa chất)."]),
        ("5", "Gửi & Đồng bộ", ["Bấm gửi báo cáo, dữ liệu tự động đồng bộ lên Google Sheets và đẩy tin nhắn sang Discord."])
    ]
    add_flow_steps(slide, steps)

    # -------------------------------------------------------------
    # SLIDE 9: HƯỚNG DẪN BƯỚC 1: TRUY CẬP HỆ THỐNG
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hướng dẫn - Bước 1: Tiếp cận & Quét mã định danh", "Phần 3: Hướng dẫn sử dụng")
    add_two_columns(
        slide,
        "Thao tác ngoài thực địa của Cán bộ",
        [
            "1. Mang thiết bị di động (điện thoại thông minh/máy tính bảng) ra bãi đỗ phương tiện tác chiến.",
            "2. Sử dụng chức năng camera hoặc ứng dụng quét mã QR tích hợp sẵn trên Web App.",
            "3. Quét mã định danh được dán ngoài các khoang chứa phương tiện hoặc cabin xe.",
            "4. Đảm bảo thiết bị kết nối mạng di động (4G) để tải cấu hình và đồng bộ dữ liệu."
        ],
        "Mô tả Giao diện Trang 1 (Đăng nhập)",
        [
            "• Giao diện thiết kế gọn gàng, hiển thị thông tin giới thiệu đơn vị trực chiến.",
            "• Cung cấp nút 'Bật quét Camera' để quét nhanh mã vạch trực tiếp từ trình duyệt web.",
            "• Ô nhập Mã phương tiện (BKS xe) và Ô nhập Mã số Cán bộ (Số hiệu CAND) để định danh ca trực."
        ]
    )

    # -------------------------------------------------------------
    # SLIDE 10: HƯỚNG DẪN BƯỚC 2: XÁC THỰC CÁN BỘ
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hướng dẫn - Bước 2: Xác thực & Phân quyền Cán bộ", "Phần 3: Hướng dẫn sử dụng")
    add_two_columns(
        slide,
        "Quy trình tự động xác thực động",
        [
            "1. Cán bộ nhập 6 chữ số số hiệu CAND vào ô Người kiểm tra.",
            "2. Hệ thống Web tự động gửi yêu cầu xác thực API (Trigger onInput) đến Google Sheets.",
            "3. Đối chiếu mã số nhập vào với tab 'cán_bộ' chứa danh sách nhân sự được phân quyền.",
            "4. Nếu mã hợp lệ, tên cán bộ sẽ hiển thị màu xanh lá: '✔ Cán bộ: Nguyễn Văn A' và mở khóa nút tiếp tục."
        ],
        "Ý nghĩa trong công tác quản lý ca trực",
        [
            "• Chống nhập sai: Loại bỏ hoàn toàn lỗi gõ nhầm tên cán bộ kiểm tra ca trực.",
            "• Quản lý tập trung: Cấp chỉ huy chỉ cần cập nhật danh sách cán bộ trên file Sheets, giao diện Web sẽ tự động đồng bộ theo.",
            "• Ràng buộc trách nhiệm: Lưu trữ chính xác người thực hiện kiểm tra các khoang chứa phương tiện phục vụ tra cứu sau này."
        ],
        card_color_right=LIGHT_GRAY
    )

    # -------------------------------------------------------------
    # SLIDE 11: HƯỚNG DẪN BƯỚC 3: SƠ ĐỒ XE TRỰC QUAN
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hướng dẫn - Bước 3: Sơ đồ các Khoang chứa Phương tiện", "Phần 3: Hướng dẫn sử dụng")
    add_two_columns(
        slide,
        "Mô phỏng vị trí các khoang chứa",
        [
            "• Khi đăng nhập thành công vào Trang 2, hệ thống hiển thị sơ đồ cấu trúc xe chữa cháy trực quan:",
            "  - Dãy khoang bên trái (LL): Gồm các khoang chứa phương tiện 1, 2, 3, 4.",
            "  - Dãy khoang bên phải (RR): Gồm các khoang chứa phương tiện 1, 2, 3, 4.",
            "  - Khoang đầu bơm phía sau (BS): Ngăn số 10 chứa máy bơm và van xả nước/bọt."
        ],
        "Thao tác điều khiển trên sơ đồ",
        [
            "• Cán bộ chạm trực tiếp trên màn hình điện thoại vào nút đại diện cho khoang chứa phương tiện muốn kiểm tra.",
            "• Khoang được chọn sẽ chuyển sang màu xanh dương phát sáng, đồng thời tự động cuộn xuống mở rộng danh sách thiết bị chi tiết của khoang đó ở bên dưới."
        ]
    )

    # -------------------------------------------------------------
    # SLIDE 12: HƯỚNG DẪN BƯỚC 4: TRẠNG THÁI MÀU SẮC KHOANG XE
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hướng dẫn - Bước 4: Trạng thái của Khoang chứa Phương tiện", "Phần 3: Hướng dẫn sử dụng")
    add_card(slide, Inches(0.6), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Chưa Kiểm tra (Màu Xám)", 
             [
                 "• Trạng thái mặc định khi bắt đầu ca trực.",
                 "• Khoang chứa phương tiện này chưa được cán bộ trực ban bấm mở rà soát thiết bị.",
                 "• Yêu cầu kiểm tra tất cả các khoang trên sơ đồ mới có thể gửi báo cáo tổng kết."
             ])
    add_card(slide, Inches(4.76), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Đang kiểm tra (Màu Xanh Dương)", 
             [
                 "• Thể hiện khoang chứa phương tiện đang được mở rộng và rà soát chi tiết.",
                 "• Giao diện hiển thị danh mục thiết bị của khoang này kèm theo nút đối chiếu ảnh quy chuẩn."
             ], card_color=LIGHT_GRAY, border_color=RED)
    add_card(slide, Inches(8.93), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Đã kiểm xong (Màu Xanh Lá)", 
             [
                 "• Tất cả thiết bị trong khoang đã được tích chọn trạng thái và cán bộ đã bấm nút 'Lưu trạng thái khoang'.",
                 "• Ghi nhận dữ liệu tạm thời lên bộ nhớ trình duyệt để sẵn sàng gửi tổng hợp."
             ])

    # -------------------------------------------------------------
    # SLIDE 13: HƯỚNG DẪN BƯỚC 5: KIỂM TRA CHI TIẾT THIẾT BỊ
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hướng dẫn - Bước 5: Kiểm tra Chi tiết từng Khoang chứa", "Phần 3: Hướng dẫn sử dụng")
    add_two_columns(
        slide,
        "Rà soát danh mục trang thiết bị",
        [
            "• Khi nhấp mở một khoang chứa phương tiện, danh sách thiết bị phân bổ trong khoang đó sẽ hiển thị đầy đủ:",
            "  - Tên thiết bị (ví dụ: lăng phun, cuộn vòi cứu hỏa, rìu phá dỡ) kèm mã số định danh.",
            "  - Thông tin lịch sử: Người kiểm tra gần nhất và ngày bảo dưỡng định kỳ.",
            "  - Trạng thái hoạt động tốt/hỏng."
        ],
        "Đối chiếu hình ảnh mẫu quy chuẩn",
        [
            "• Bấm nút mở 'Xem ảnh mẫu' để hiển thị hình ảnh sắp xếp tiêu chuẩn của khoang chứa phương tiện đó.",
            "• Cán bộ đối chiếu thực tế cách sắp xếp và vệ sinh của khoang xe đơn vị mình với ảnh mẫu.",
            "• Giúp duy trì nghiêm túc quy định ngăn nắp, khoa học, đảm bảo lấy thiết bị nhanh nhất khi ra trận."
        ]
    )

    # -------------------------------------------------------------
    # SLIDE 14: HƯỚNG DẪN BƯỚC 6: NHẬP NĂNG LƯỢNG & BÁO HỎNG
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hướng dẫn - Bước 6: Ghi nhận Chỉ số Năng lượng & Sự cố", "Phần 3: Hướng dẫn sử dụng")
    add_two_columns(
        slide,
        "Đo đạc chỉ số năng lượng thiết bị",
        [
            "• Với thiết bị cần theo dõi năng lượng (Máy bơm cứu hỏa, bình khí SCBA), hệ thống hiển thị ô nhập số liệu.",
            "• Cán bộ nhập chỉ số đo được ngoài thực tế (Ví dụ: '92% xăng', '300 bar khí').",
            "• Hỗ trợ theo dõi chi tiết khả năng sẵn sàng hoạt động thay vì chỉ tích chọn trạng thái chung chung."
        ],
        "Báo cáo sự cố & Trợ lý AI",
        [
            "• Tích chọn 'Hỏng' nếu phát hiện thiết bị bị hư hỏng, rách cuộn vòi, hoặc thiếu hụt dụng cụ.",
            "• Nhập chi tiết sự cố vào ô ghi chú. Hỗ trợ nhập liệu bằng giọng nói (AI Voice-to-Text) giúp cán bộ thao tác nhanh khi đeo găng tay.",
            "• Thiết bị báo hỏng sẽ hiển thị màu đỏ cảnh báo nổi bật trên nhóm Discord để chỉ huy lập kế hoạch thay thế."
        ],
        card_color_right=LIGHT_GRAY, border_color_right=RED
    )

    # -------------------------------------------------------------
    # SLIDE 15: HƯỚNG DẪN BƯỚC 7: CẬP NHẬT THÔNG SỐ VẬN HÀNH XE
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hướng dẫn - Bước 7: Cập nhật Thông số Vận hành Xe chữa cháy", "Phần 3: Hướng dẫn sử dụng")
    add_two_columns(
        slide,
        "Nhập thông số téc chứa của xe chữa cháy",
        [
            "• Phía dưới sơ đồ các khoang chứa phương tiện là bảng cập nhật thông số xe chữa cháy:",
            "  - Lượng nước chữa cháy hiện có trong téc xe (Lít).",
            "  - Lượng hóa chất bọt chữa cháy mang theo (Lít).",
            "  - Mức nhiên liệu động cơ xe còn lại (%)."
        ],
        "Cơ chế tự động lưu và Fallback",
        [
            "• Nhấn 'Lưu thông số xe' để ghi nhận trạng thái xe lên bảng thống kê trực tuyến.",
            "• Cơ chế kế thừa (Fallback): Nếu hôm nay chưa nhập thông số, hệ thống tự động tải lại dữ liệu của ngày gần nhất để tránh tình trạng số liệu bị trống."
        ]
    )

    # -------------------------------------------------------------
    # SLIDE 16: HƯỚNG DẪN BƯỚC 8: GỬI BÁO CÁO & ĐỒNG BỘ
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hướng dẫn - Bước 8: Gửi Báo cáo & Đồng bộ Nhật ký", "Phần 3: Hướng dẫn sử dụng")
    add_two_columns(
        slide,
        "Gửi Báo cáo Tổng hợp và Khóa dữ liệu",
        [
            "1. Cán bộ kiểm tra đủ tất cả các khoang chứa phương tiện trên sơ đồ xe chữa cháy (chuyển sang màu xanh lá).",
            "2. Điền và lưu bảng thông số téc nước/bọt/nhiên liệu của xe.",
            "3. Nhấn nút 'Gửi báo cáo kiểm tra xe' để đẩy toàn bộ dữ liệu qua API Apps Script lên Google Sheets.",
            "4. Hệ thống sẽ khóa và tạo nhật ký số ca trực ngày hôm đó cho phương tiện."
        ],
        "Chu kỳ Ngày kiểm tra mới",
        [
            "• Mốc bắt đầu ngày mới kiểm tra được thiết lập cố định là 7h30 sáng hàng ngày (phù hợp giờ giao nhận ca trực ban tại đơn vị).",
            "• Sau 7h30 sáng, khi truy cập, hệ thống tự động kiểm tra và khởi tạo trang tính kiểm tra ngày mới trên Sheets."
        ],
        card_color_right=LIGHT_GRAY
    )

    # -------------------------------------------------------------
    # SLIDE 17: GIÁM SÁT QUA DISCORD WEBHOOK & BOT
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Giám sát thông minh qua Kênh Discord Trực ban", "Phần 4: Quản lý & Định hướng")
    add_two_columns(
        slide,
        "Đẩy tin nhắn Webhook tự động thời gian thực",
        [
            "• Ngay sau khi cán bộ nhấn gửi báo cáo, tin nhắn lập tức được đẩy sang nhóm giám sát Discord đơn vị.",
            "• Định dạng tin nhắn Embed card chuyên nghiệp:",
            "  - Tiêu đề nổi bật BKS xe và loại phương tiện.",
            "  - Các biểu tượng trực quan thể hiện thông số xe (⛽ Nhiên liệu | 💧 Lượng nước | ✨ Lượng bọt).",
            "  - Liệt kê chi tiết các thiết bị báo hỏng (nếu có) bôi đỏ để cảnh báo chỉ huy đôn đốc thay thế."
        ],
        "Tra cứu nhanh bằng câu lệnh Discord Bot",
        [
            "• Lãnh đạo đơn vị có thể tra cứu nhanh tình hình kiểm tra xe trực ban thông qua các câu lệnh chat.",
            "• Lệnh: `!baocao` hoặc `!check [BKS_XE]` (ví dụ: `!check 14A01582`).",
            "• Bot Discord tự động truy xuất dữ liệu từ Sheets và gửi kết quả báo cáo nhanh vào phòng chat sau 1 giây.",
            "• Cảnh báo nếu xe chưa được kiểm tra trong ngày để chỉ huy kịp thời chỉ đạo trực ban."
        ],
        border_color_right=RED
    )

    # -------------------------------------------------------------
    # SLIDE 18: QUẢN TRỊ DỄ DÀNG TRÊN GOOGLE SHEETS
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Quản trị Cơ sở Dữ liệu trực quan trên Google Sheets", "Phần 4: Quản lý & Định hướng")
    add_card(slide, Inches(0.6), Inches(1.8), Inches(5.8), Inches(4.8), 
             "1. Quản lý Danh bạ Cán bộ & Phân quyền", 
             [
                 "• Lưu trữ toàn bộ thông tin cán bộ trực ban được cấp quyền tại tab 'cán_bộ' của file Google Sheets.",
                 "• Bảng gồm hai cột: 'Mã số' (6 chữ số hiệu CAND) và 'Tên' (Họ tên cán bộ).",
                 "• Cấp chỉ huy muốn thêm cán bộ mới hoặc điều chỉnh danh sách chỉ cần sửa trực tiếp dòng dữ liệu trên Sheets.",
                 "• Giao diện Web App tự động áp dụng dữ liệu nhân sự mới tức thì để xác thực cán bộ."
             ])
    add_card(slide, Inches(6.9), Inches(1.8), Inches(5.8), Inches(4.8), 
             "2. Quản lý Nhật ký & Lịch sử Kiểm tra", 
             [
                 "• Hệ thống tự động phân chia các tab kiểm tra chi tiết theo ngày ('Thống kê ngày' và 'Chi tiết ngày').",
                 "• Lưu trữ toàn bộ lịch sử trạng thái thiết bị của các khoang chứa phương tiện, mức năng lượng và ghi chú hỏng hóc.",
                 "• Thuận tiện cho việc trích xuất số liệu báo cáo tuần/tháng/quý hoặc xuất Excel để phục vụ thanh tra, kiểm tra định kỳ."
             ], card_color=LIGHT_GRAY, border_color=RED)

    # -------------------------------------------------------------
    # SLIDE 19: KẾT QUẢ VÀ ĐÁNH GIÁ THỰC TẾ
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hiệu quả Thực tiễn & Các Chỉ số Đổi mới", "Phần 4: Quản lý & Định hướng")
    metrics = [
        ("-85%", "Thời gian kiểm tra", [
            "Rút ngắn thời gian kiểm tra xe chữa cháy từ 35-40 phút xuống dưới 5 phút mỗi đầu xe.",
            "Tự động hóa hoàn toàn khâu lập nhật ký số, loại bỏ hoàn toàn việc viết tay báo cáo."
        ]),
        ("100%", "Độ chính xác dữ liệu", [
            "Xác thực danh tính cán bộ qua số hiệu CAND và định danh số cho từng khoang chứa phương tiện.",
            "Không xảy ra sai sót dữ liệu, thất lạc thông tin lịch sử kiểm tra."
        ]),
        ("24/7", "Năng lực chỉ đạo từ xa", [
            "Lãnh đạo đơn vị có thể theo dõi tình trạng sẵn sàng chiến đấu của các phương tiện mọi lúc mọi nơi.",
            "Chỉ đạo điều động phương tiện chính xác dựa trên lượng nước/bọt thực tế mang theo của xe."
        ])
    ]
    add_metrics_layout(slide, metrics)

    # -------------------------------------------------------------
    # SLIDE 20: ĐỊNH HƯỚNG PHÁT TRIỂN & KẾT LUẬN
    # -------------------------------------------------------------
    title_end = "KẾ HOẠCH NÂNG CẤP & KẾT LUẬN ĐỀ ÁN"
    subtitle_end = "Tiếp tục đẩy mạnh ứng dụng công nghệ số nâng cao sức chiến đấu của lực lượng PCCC & CNCH"
    metadata_end = [
        "Kế hoạch nâng cấp và phát triển tiếp theo:",
        "1. Nghiên cứu tích hợp cảm biến IoT tự động đo lượng nước/bọt trong téc xe và gửi dữ liệu về Web.",
        "2. Áp dụng AI phân tích hình ảnh thực tế của khoang chứa phương tiện để tự động phát hiện lệch vị trí.",
        "3. Tích hợp bản đồ trực tuyến điều phối xe chữa cháy thời gian thực phục vụ chỉ huy tác chiến.",
        "",
        "Xin trân trọng cảm ơn Ban Chỉ huy đơn vị đã quan tâm chỉ đạo thực hiện!"
    ]
    create_cover_slide(prs, title_end, subtitle_end, metadata_end)
    
    # -------------------------------------------------------------
    # LƯU FILE POWERPOINT
    # -------------------------------------------------------------
    output_path = "/Users/maxi/Library/CloudStorage/OneDrive-Personal/AI Antigravity/he_thong_kiem_tra_slide_v2.pptx"
    desktop_path = "/Users/maxi/Desktop/he_thong_kiem_tra_slide_v2.pptx"
    
    success = True
    try:
        prs.save(output_path)
        print(f"SUCCESS: Slide created successfully at workspace: {output_path}")
    except Exception as e:
        print(f"ERROR: Failed to save presentation at workspace: {str(e)}")
        success = False
        
    try:
        prs.save(desktop_path)
        print(f"SUCCESS: Slide created successfully at desktop: {desktop_path}")
    except Exception as e:
        print(f"ERROR: Failed to save presentation at desktop: {str(e)}")
        success = False
        
    if success:
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
