# -*- coding: utf-8 -*-
"""
Script sinh slide PowerPoint báo cáo đề tài: "Hệ thống kiểm tra phương tiện & thiết bị nghiệp vụ"
Đã cập nhật:
1. Đổi thuật ngữ "Tủ" thành "Ngăn / Ngăn chứa phương tiện".
2. Sử dụng font chữ hiện đại "Segoe UI" để dễ nhìn và chuyên nghiệp hơn.
3. Tăng cỡ chữ để các slide trông đầy đặn, rõ nét và trực quan hơn.
"""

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
DARK_GRAY = RGBColor(40, 44, 48)     # Dark Gray (#282C30) - Chữ thân slide (tăng độ tương phản)
LIGHT_GRAY = RGBColor(241, 243, 244) # Light Gray (#F1F3F4) - Màu thẻ phụ
GREEN = RGBColor(16, 185, 129)       # Success Green (#10B981)
YELLOW = RGBColor(245, 158, 11)      # Amber/Yellow (#F59E0B)

FONT_NAME = "Segoe UI"  # Font chữ hiện đại, rõ nét và dễ nhìn hơn

def create_cover_slide(prs, title, subtitle, metadata):
    """Tạo slide bìa nền xanh Navy đậm chuyên nghiệp"""
    blank_layout = prs.slide_layouts[6] # layout trống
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
    p.font.size = Pt(44)  # Tăng từ 36 lên 44
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.space_after = Pt(24)
    
    p2 = tf.add_paragraph()
    p2.text = subtitle
    p2.font.name = FONT_NAME
    p2.font.size = Pt(22)  # Tăng từ 18 lên 22
    p2.font.bold = True
    p2.font.color.rgb = RED
    p2.space_after = Pt(50)
    
    for meta in metadata:
        p_meta = tf.add_paragraph()
        p_meta.text = meta
        p_meta.font.name = FONT_NAME
        p_meta.font.size = Pt(16)  # Tăng từ 13 lên 16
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
    p.font.size = Pt(32)  # Tăng từ 26 lên 32
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    if subtitle:
        p2 = tf.add_paragraph()
        p2.text = subtitle.upper()
        p2.font.name = FONT_NAME
        p2.font.size = Pt(12)  # Tăng từ 10 lên 12
        p2.font.bold = True
        p2.font.color.rgb = RED
        p2.space_before = Pt(2)
        
    # Số trang slide (ở chân slide)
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
    """Vẽ một thẻ thông tin bo góc có bóng hoặc viền, chứa tiêu đề và danh sách dòng"""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = card_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(2)
    else:
        shape.line.fill.background()
        
    # Text box chồng lên để căn lề đẹp hơn
    margin = Inches(0.2)
    tx_box = slide.shapes.add_textbox(left + margin, top + margin, width - (2 * margin), height - (2 * margin))
    tf = tx_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT_NAME
    p.font.size = Pt(18)  # Tăng từ 15 lên 18
    p.font.bold = True
    p.font.color.rgb = text_color
    p.space_after = Pt(12)
    
    for line in content_lines:
        p2 = tf.add_paragraph()
        p2.text = line
        p2.font.name = FONT_NAME
        p2.font.size = Pt(14)  # Tăng từ 11.5 lên 14
        p2.font.color.rgb = DARK_GRAY
        p2.space_after = Pt(6)

def add_two_columns(slide, title_left, lines_left, title_right, lines_right, card_color_left=WHITE, card_color_right=WHITE, border_color_left=None, border_color_right=None):
    """Layout 2 cột song song"""
    col_width = Inches(5.8)
    col_height = Inches(5.0)
    top_pos = Inches(1.6)
    
    # Cột Trái
    add_card(slide, Inches(0.6), top_pos, col_width, col_height, title_left, lines_left, card_color_left, border_color_left)
    # Cột Phải
    add_card(slide, Inches(6.9), top_pos, col_width, col_height, title_right, lines_right, card_color_right, border_color_right)

def add_large_callout(slide, title, lines):
    """Layout toàn chiều rộng chứa văn bản quan trọng"""
    top_pos = Inches(1.6)
    width = Inches(12.13)
    height = Inches(5.0)
    
    # Vẽ hộp chứa
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), top_pos, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    shape.line.color.rgb = RED
    shape.line.width = Pt(2)
    
    # Vẽ vệt đỏ nhấn mạnh bên trái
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
    p.font.size = Pt(26)  # Tăng từ 22 lên 26
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(20)
    
    for line in lines:
        p2 = tf.add_paragraph()
        p2.text = line
        p2.font.name = FONT_NAME
        p2.font.size = Pt(16)  # Tăng từ 14 lên 16
        p2.font.color.rgb = DARK_GRAY
        p2.space_after = Pt(12)

def add_flow_steps(slide, steps):
    """Layout quy trình nằm ngang (tối đa 5 bước)"""
    num_steps = len(steps)
    top_pos = Inches(2.2)
    step_width = Inches(2.1)
    step_height = Inches(4.0)  # Tăng chiều cao thêm một chút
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
        p_c.font.size = Pt(22)  # Tăng từ 18 lên 22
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
        p.font.size = Pt(15)  # Tăng từ 13 lên 15
        p.font.bold = True
        p.font.color.rgb = NAVY
        p.alignment = PP_ALIGN.CENTER
        p.space_after = Pt(12)
        
        for line in desc_lines:
            p2 = tf.add_paragraph()
            p2.text = line
            p2.font.name = FONT_NAME
            p2.font.size = Pt(12)  # Tăng từ 10 lên 12
            p2.font.color.rgb = DARK_GRAY
            p2.alignment = PP_ALIGN.CENTER
            p2.space_after = Pt(6)
            
        # Vẽ mũi tên liên kết giữa các bước (trừ bước cuối)
        if i < num_steps - 1:
            arrow = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, left_pos + step_width + Inches(0.05), top_pos + step_height/2 - Inches(0.15), gap - Inches(0.1), Inches(0.3))
            arrow.fill.solid()
            arrow.fill.fore_color.rgb = RGBColor(200, 200, 200)
            arrow.line.fill.background()

def add_metrics_layout(slide, metrics):
    """Layout hiển thị 3 chỉ số lớn nổi bật"""
    num_metrics = len(metrics)
    top_pos = Inches(2.2)
    card_width = Inches(3.6)
    card_height = Inches(3.8)  # Tăng chiều cao lên 3.8
    gap = Inches(0.66)
    
    start_left = Inches(0.6)
    
    for i, (big_num, title, desc_lines) in enumerate(metrics):
        left_pos = start_left + i * (card_width + gap)
        
        # Thẻ thông tin
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, top_pos, card_width, card_height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = WHITE
        shape.line.color.rgb = RED if i == 0 else NAVY
        shape.line.width = Pt(2.5)
        
        # Số lớn ở trên
        tx_box = slide.shapes.add_textbox(left_pos + Inches(0.2), top_pos + Inches(0.2), card_width - Inches(0.4), Inches(1.2))
        tf = tx_box.text_frame
        p = tf.paragraphs[0]
        p.text = big_num
        p.font.name = FONT_NAME
        p.font.size = Pt(54)  # Tăng từ 46 lên 54
        p.font.bold = True
        p.font.color.rgb = RED if i == 0 else NAVY
        p.alignment = PP_ALIGN.CENTER
        
        # Tiêu đề & nội dung
        tx_box_desc = slide.shapes.add_textbox(left_pos + Inches(0.2), top_pos + Inches(1.4), card_width - Inches(0.4), card_height - Inches(1.6))
        tf_desc = tx_box_desc.text_frame
        tf_desc.word_wrap = True
        
        p_t = tf_desc.paragraphs[0]
        p_t.text = title
        p_t.font.name = FONT_NAME
        p_t.font.size = Pt(18)  # Tăng từ 14 lên 18
        p_t.font.bold = True
        p_t.font.color.rgb = NAVY
        p_t.alignment = PP_ALIGN.CENTER
        p_t.space_after = Pt(10)
        
        for line in desc_lines:
            p_d = tf_desc.add_paragraph()
            p_d.text = line
            p_d.font.name = FONT_NAME
            p_d.font.size = Pt(13)  # Tăng từ 11 lên 13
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
    title = "HỆ THỐNG KIỂM TRA TRỰC QUAN\nPHƯƠNG TIỆN & THIẾT BỊ NGHIỆP VỤ"
    subtitle = "Đề án ứng dụng công nghệ số và tự động hóa quy trình trực ban tại đơn vị PCCC & CNCH"
    metadata = [
        "Đơn vị: Đội Cảnh sát PCCC & CNCH",
        "Người báo cáo: Tổ Công tác Chuyển đổi số",
        "Thời gian: Tháng 06 Năm 2026"
    ]
    create_cover_slide(prs, title, subtitle, metadata)
    
    # -------------------------------------------------------------
    # SLIDE 2: THỰC TRẠNG PHƯƠNG PHÁP CŨ
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Thực trạng Công tác Kiểm tra Truyền thống", "Phần 1: Giới thiệu & Đặt vấn đề")
    add_two_columns(
        slide,
        "Quy trình kiểm tra thủ công (Sổ giấy)",
        [
            "• Ghi chép trên sổ nhật ký trực ban hàng ngày bằng tay.",
            "• Cán bộ phải tự đi đến từng ngăn chứa thiết bị trên xe, mở ngăn kiểm tra rồi ghi chú ra giấy nháp trước khi chép lại vào sổ.",
            "• Thông tin kiểm định kỳ hạn được lưu riêng biệt hoặc chỉ ghi nhớ cá nhân, dễ dẫn tới trôi ngày.",
            "• Khi có sự cố đột xuất, chỉ huy chỉ nắm tình hình chung qua báo cáo miệng của trực ban."
        ],
        "Hạn chế và Rủi ro tồn tại",
        [
            "• Tốn nhiều thời gian: Trung bình mất 35-45 phút mỗi xe chữa cháy để kiểm tra và lập báo cáo.",
            "• Dễ xảy ra sai sót: Thất lạc sổ giấy, chữ viết khó đọc, ghi nhận thông tin không đồng nhất.",
            "• Tra cứu khó khăn: Không có lịch sử trực tuyến, mất thời gian tìm kiếm lại các phiếu sửa chữa, bảo dưỡng cũ.",
            "• Thiếu tính cập nhật: Lãnh đạo không biết chính xác mức nhiên liệu, lượng nước, lượng bọt hiện tại của xe để kịp thời điều động tác chiến."
        ],
        card_color_right=LIGHT_GRAY, border_color_right=RED
    )
    
    # -------------------------------------------------------------
    # SLIDE 3: NHU CẦU ĐỔI MỚI (TỪ ẢNH YÊU CẦU CỦA USER)
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Nhu cầu Đổi mới Phương thức Kiểm tra", "Phần 1: Giới thiệu & Đặt vấn đề")
    add_large_callout(
        slide,
        "Định hướng và các lý do thực tiễn cần đổi mới",
        [
            "1. Đổi mới triệt để phương thức kiểm tra trang thiết bị, phương tiện từ thủ công sang công nghệ số.",
            "2. Giảm đáng kể thời gian kiểm tra và lập báo cáo thực tế ngoài hiện trường cho cán bộ trực ban.",
            "3. Giảm khối lượng công việc hành chính nặng nề cho đội ngũ tổ chức kiểm tra hàng ngày.",
            "4. Tăng tốc độ thống kê, tra cứu nhanh và đối chiếu kết quả kiểm tra định kỳ.",
            "5. Quản lý chặt chẽ trang thiết bị, phương tiện phục vụ chữa cháy, cứu nạn, cứu hộ hàng ngày.",
            "6. Xác định rõ tình trạng trang thiết bị, phương tiện tại đơn vị, giúp Lãnh đạo chủ động điều động khi cần thiết."
        ]
    )
    
    # -------------------------------------------------------------
    # SLIDE 4: MỤC TIÊU DỰ ÁN
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Mục tiêu Xây dựng Hệ thống Website", "Phần 1: Giới thiệu & Đặt vấn đề")
    add_card(slide, Inches(0.6), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Số hóa Quy trình", 
             [
                 "• Phát triển ứng dụng Web trực quan tối ưu trên mọi thiết bị di động (Smartphone, Tablet) của cán bộ kiểm tra.",
                 "• Không cần cài đặt phần mềm phức tạp, truy cập ngay qua việc quét mã QR vật lý dán trực tiếp trên phương tiện tác chiến."
             ], border_color=NAVY)
    add_card(slide, Inches(4.76), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Quản lý Chặt chẽ", 
             [
                 "• Quản lý chi tiết vị trí thiết bị nghiệp vụ theo sơ đồ bố trí ngăn chứa trên xe.",
                 "• Tự động theo dõi mức nhiên liệu xe, lượng nước chữa cháy, lượng bọt hóa chất và mức năng lượng kỹ thuật của thiết bị."
             ], border_color=NAVY)
    add_card(slide, Inches(8.93), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Kết nối Trực ca", 
             [
                 "• Đồng bộ dữ liệu lập tức về trung tâm chỉ huy qua Google Sheets.",
                 "• Kênh thông báo tự động (Discord Webhook) để gửi tin nhắn giám sát và truy vấn thông tin qua chatbot trực tiếp."
             ], border_color=RED)

    # -------------------------------------------------------------
    # SLIDE 5: LỢI ÍCH CỐT LÕI MANG LẠI
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Các Lợi ích Cốt lõi của Giải pháp mới", "Phần 1: Giới thiệu & Đặt vấn đề")
    add_card(slide, Inches(0.6), Inches(1.6), Inches(5.8), Inches(2.35),
             "Tiết kiệm 85% thời gian",
             [
                 "Giảm thời gian kiểm tra xe từ 35 phút xuống dưới 5 phút. Tự động hóa khâu làm báo cáo, loại bỏ hoàn toàn việc viết tay."
             ], card_color=LIGHT_GRAY)
    add_card(slide, Inches(6.9), Inches(1.6), Inches(5.8), Inches(2.35),
             "Cập nhật thời gian thực",
             [
                 "Dữ liệu gửi từ hiện trường được đẩy trực tiếp lên Cloud. Cấp chỉ huy nắm bắt tình trạng xe ngay sau khi cán bộ kiểm tra bấm nút gửi."
             ])
    add_card(slide, Inches(0.6), Inches(4.2), Inches(5.8), Inches(2.35),
             "Chỉ đạo điều động thông minh",
             [
                 "Biết chính xác xe nào đang sẵn sàng chiến đấu, lượng nước/bọt thực tế là bao nhiêu để phân công nhiệm vụ khi xuất xe."
             ])
    add_card(slide, Inches(6.9), Inches(4.2), Inches(5.8), Inches(2.35),
             "Quản trị không cần viết mã",
             [
                 "Chỉ huy dễ dàng quản lý danh sách cán bộ, danh mục thiết bị ngay trên Google Sheets mà không cần nhân viên kỹ thuật phần mềm."
             ], card_color=LIGHT_GRAY)
             
    # -------------------------------------------------------------
    # SLIDE 6: TỔNG QUAN KIẾN TRÚC HỆ THỐNG
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Sơ đồ Kiến trúc & Mô hình Vận hành", "Phần 2: Kiến trúc & Tính năng")
    add_card(slide, Inches(0.6), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Lớp Trình diễn (Web App UI)", 
             [
                 "• Ngôn ngữ: HTML5, CSS3 Vanilla, JavaScript thuần.",
                 "• Thư viện quét QR: Html5-Qrcode hoạt động trên camera điện thoại di động.",
                 "• Giao diện sơ đồ xe trực quan vẽ bằng lưới CSS Grid, tự động co giãn tối ưu trên mọi màn hình (Responsive Design)."
             ])
    add_card(slide, Inches(4.76), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Lớp Dịch vụ (Google Apps Script)", 
             [
                 "• Đóng vai trò là RESTful API kết nối giữa Web Client và Google Sheets.",
                 "• Hàm doGet/doPost xử lý lấy cấu hình, xác thực cán bộ, ghi nhận báo cáo và đẩy webhook.",
                 "• Cơ chế lập chu kỳ tự động tạo trang tính kiểm tra ngày mới lúc 7h30 sáng."
             ], card_color=LIGHT_GRAY, border_color=RED)
    add_card(slide, Inches(8.93), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Lớp Lưu trữ & Thông báo", 
             [
                 "• Lưu trữ: Google Sheets làm cơ sở dữ liệu (các tab Thống kê ngày, Chi tiết ngày và Danh bạ Cán bộ).",
                 "• Giám sát: Discord Webhook gửi thông báo embed định dạng chuyên nghiệp.",
                 "• Truy vấn: Discord Bot viết bằng Node.js kết nối API để hiển thị báo cáo nhanh qua câu lệnh."
             ])

    # -------------------------------------------------------------
    # SLIDE 7: CÁC TÍNH NĂNG NỔI BẬT
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Các Tính năng Nổi bật của Hệ thống", "Phần 2: Kiến trúc & Tính năng")
    add_card(slide, Inches(0.6), Inches(1.8), Inches(3.8), Inches(4.8), 
             "1. Định danh QR Code Vật lý", 
             [
                 "• Mỗi xe và thiết bị nghiệp vụ được gán một QR code độc bản chứa chuỗi mã hóa.",
                 "• Cán bộ quét mã để truy cập tức thì vào đúng giao diện phương tiện, loại bỏ thao tác tìm kiếm hay nhập liệu sai sót.",
                 "• Hỗ trợ Base36 Custom Cipher để ẩn giấu đường dẫn thực tế."
             ])
    add_card(slide, Inches(4.76), Inches(1.8), Inches(3.8), Inches(4.8), 
             "2. Sơ đồ Ngăn Thiết bị Trực quan", 
             [
                 "• Vẽ mô phỏng thân xe với các vị trí ngăn (LL1 - LL4 bên trái, RR1 - RR4 bên phải, BS10 phía sau).",
                 "• Hiển thị trực quan trạng thái ngăn chứa bằng các màu sắc: Xám (Chưa kiểm), Xanh dương (Đang kiểm), Xanh lá (Đã kiểm xong).",
                 "• Nhấp trực tiếp vào ngăn chứa để mở danh sách thiết bị."
             ], card_color=LIGHT_GRAY)
    add_card(slide, Inches(8.93), Inches(1.8), Inches(3.8), Inches(4.8), 
             "3. Quản lý Mức Năng lượng", 
             [
                 "• Đối với thiết bị có động cơ hoặc bình chứa (máy bơm, bình dưỡng khí SCBA), hệ thống cho phép nhập trực tiếp mức năng lượng dạng văn bản (Ví dụ: 80% xăng, 300 bar khí).",
                 "• Giúp giám sát chi tiết khả năng vận hành thay vì chỉ tích chọn trạng thái tốt/hỏng."
             ])

    # -------------------------------------------------------------
    # SLIDE 8: QUY TRÌNH VẬN HÀNH TỔNG QUÁT (HORIZONTAL FLOW)
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Quy trình Vận hành Kiểm tra Hàng ngày", "Phần 2: Kiến trúc & Tính năng")
    steps = [
        ("1", "Quét QR & Truy cập", ["Chiến sĩ trực ban dùng điện thoại quét mã QR dán trên xe để truy cập hệ thống."]),
        ("2", "Xác thực Cán bộ", ["Nhập Mã số Cán bộ. Hệ thống tự tra cứu và hiện tên cán bộ từ Google Sheets."]),
        ("3", "Kiểm tra Ngăn Chứa", ["Bấm vào từng ngăn trên sơ đồ, tích chọn trạng thái thiết bị và nhập mức năng lượng."]),
        ("4", "Cập nhật Thông số Xe", ["Điền mức nhiên liệu, lượng nước, lượng bọt hiện tại của xe chữa cháy."]),
        ("5", "Gửi Báo cáo & Đồng bộ", ["Bấm gửi báo cáo. Dữ liệu đẩy lên Sheets và tin nhắn thông báo đẩy sang Discord."])
    ]
    add_flow_steps(slide, steps)

    # -------------------------------------------------------------
    # SLIDE 9: HƯỚNG DẪN BƯỚC 1: TRUY CẬP HỆ THỐNG
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hướng dẫn - Bước 1: Truy cập & Nhập thông tin", "Phần 3: Hướng dẫn sử dụng")
    add_two_columns(
        slide,
        "Thao tác của Cán bộ kiểm tra",
        [
            "1. Sử dụng ứng dụng camera mặc định trên điện thoại hoặc phần mềm quét QR bất kỳ.",
            "2. Quét mã QR dán trên cabin xe chữa cháy/cứu nạn.",
            "3. Nhấp vào liên kết web hiện ra để truy cập giao diện Trang 1.",
            "4. Đảm bảo điện thoại được kết nối mạng (Wifi hoặc 4G) ngoài bãi đỗ xe."
        ],
        "Mô tả Giao diện Trang 1",
        [
            "• Giao diện gồm 3 phần chính:",
            "  - Tiêu đề hệ thống và thông tin giới thiệu đơn vị tác chiến.",
            "  - Khung quét mã QR trực tiếp qua camera tích hợp trong trang web (bấm nút để bật camera quét nhanh).",
            "  - Khung nhập thông tin thủ công: Ô nhập Mã phương tiện (BKS) và Ô nhập Người kiểm tra (Mã số Cán bộ)."
        ]
    )

    # -------------------------------------------------------------
    # SLIDE 10: HƯỚNG DẪN BƯỚC 2: XÁC THỰC CÁN BỘ
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hướng dẫn - Bước 2: Tự động Xác thực Cán bộ", "Phần 3: Hướng dẫn sử dụng")
    add_two_columns(
        slide,
        "Quy trình tự động xác thực danh tính",
        [
            "1. Cán bộ nhập 6 chữ số Mã số Cán bộ (Số hiệu CAND) vào ô Người kiểm tra.",
            "2. Hệ thống tự động kích hoạt tính năng tra cứu động (Trigger onInput).",
            "3. Gửi yêu cầu truy vấn đến Google Sheets dựa trên mã vừa nhập.",
            "4. Nếu mã số hợp lệ, tên cán bộ sẽ hiển thị màu xanh lá ngay bên dưới ô nhập: '✔ Cán bộ: Nguyễn Văn A'."
        ],
        "Mục đích và Cơ chế bảo vệ",
        [
            "• Ngăn ngừa sai sót: Loại bỏ hoàn toàn lỗi nhập sai tên cán bộ kiểm tra.",
            "• Bảo mật thông tin: Hệ thống chỉ cho phép tiếp tục vào Trang 2 khi mã cán bộ tồn tại trong danh bạ hợp lệ trên Google Sheets.",
            "• Quản lý tập trung: Ban chỉ huy thêm/bớt cán bộ trực tiếp trên Sheets, hệ thống web tự động cập nhật mà không cần lập trình lại."
        ],
        card_color_right=LIGHT_GRAY
    )

    # -------------------------------------------------------------
    # SLIDE 11: HƯỚNG DẪN BƯỚC 3: SƠ ĐỒ XE TRỰC QUAN
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hướng dẫn - Bước 3: Sơ đồ Ngăn chứa Phương tiện", "Phần 3: Hướng dẫn sử dụng")
    add_two_columns(
        slide,
        "Khái quát Sơ đồ Ngăn chứa",
        [
            "• Khi vào Trang 2, hệ thống hiển thị sơ đồ trực quan của xe chữa cháy.",
            "• Sơ đồ mô phỏng thân xe với cấu trúc 3 phần rõ ràng:",
            "  - Phía bên trái (Left - LL): Gồm các nút bấm ngăn chứa số 1, 2, 3, 4.",
            "  - Phía bên phải (Right - RR): Gồm các nút bấm ngăn chứa số 1, 2, 3, 4.",
            "  - Phía sau xe (Back - BS): Ngăn đầu bơm nước chữa cháy (ngăn số 10)."
        ],
        "Hướng dẫn Thao tác",
        [
            "• Cán bộ nhấp chuột hoặc chạm trực tiếp trên điện thoại vào nút đại diện cho ngăn/ngăn chứa muốn kiểm tra.",
            "• Khi nhấp chọn, nút ngăn sẽ chuyển sang trạng thái hoạt động (màu xanh dương nổi bật), đồng thời mở ra khu vực kiểm tra chi tiết thiết bị bên dưới."
        ]
    )

    # -------------------------------------------------------------
    # SLIDE 12: HƯỚNG DẪN BƯỚC 4: TRẠNG THÁI KHOANG XE QUA MÀU SẮC
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hướng dẫn - Bước 4: Nhận biết Trạng thái Ngăn Chứa", "Phần 3: Hướng dẫn sử dụng")
    # 3 cards
    add_card(slide, Inches(0.6), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Trạng thái 1: Chưa Kiểm tra", 
             [
                 "• Màu sắc nút: Màu Xám Nhạt.",
                 "• Ý nghĩa: Ngăn thiết bị này chưa được cán bộ nhấp chọn và thực hiện lưu trạng thái trong ngày hôm nay.",
                 "• Lưu ý: Cán bộ bắt buộc phải kiểm tra tất cả các ngăn mới có thể gửi báo cáo tổng kết toàn diện."
             ])
    add_card(slide, Inches(4.76), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Trạng thái 2: Đang Chọn", 
             [
                 "• Màu sắc nút: Gradient Xanh Dương và có hiệu ứng phát sáng (Glow).",
                 "• Ý nghĩa: Ngăn chứa hiện tại đang được mở rộng và hiển thị danh mục thiết bị chi tiết để cán bộ tiến hành tích chọn trạng thái từng món."
             ], card_color=LIGHT_GRAY, border_color=RED)
    add_card(slide, Inches(8.93), Inches(1.8), Inches(3.8), Inches(4.8), 
             "Trạng thái 3: Đã Kiểm xong", 
             [
                 "• Màu sắc nút: Gradient Xanh Lá cây.",
                 "• Ý nghĩa: Tất cả các trang thiết bị bên trong ngăn chứa này đã được cán bộ kiểm tra và lưu trạng thái tạm thời thành công lên hệ thống."
             ])

    # -------------------------------------------------------------
    # SLIDE 13: HƯỚNG DẪN BƯỚC 5: KIỂM TRA CHI TIẾT THIẾT BỊ
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hướng dẫn - Bước 5: Kiểm tra chi tiết Thiết bị", "Phần 3: Hướng dẫn sử dụng")
    add_two_columns(
        slide,
        "Danh mục thiết bị trong ngăn",
        [
            "• Khi chọn một ngăn, danh mục thiết bị được phân bổ trong ngăn đó sẽ hiện ra.",
            "• Mỗi thiết bị hiển thị rõ ràng:",
            "  - Tên thiết bị và mã số tài sản nghiệp vụ.",
            "  - Trạng thái bảo dưỡng gần nhất và người kiểm tra gần nhất.",
            "  - Hình ảnh thực tế của thiết bị mẫu để cán bộ trực ban tiện so sánh."
        ],
        "Đối chiếu hình ảnh mẫu",
        [
            "• Hệ thống hiển thị ảnh mẫu sắp xếp chuẩn của ngăn xe đó.",
            "• Chiến sĩ kiểm tra cách sắp đặt, vệ sinh thực tế của xe đơn vị mình với hình ảnh mẫu để đảm bảo đúng quy chuẩn sắp đặt chiến đấu.",
            "• Giúp duy trì sự ngăn nắp, khoa học, rút ngắn thời gian lấy thiết bị khi có sự cố khẩn cấp xảy ra."
        ]
    )

    # -------------------------------------------------------------
    # SLIDE 14: HƯỚNG DẪN BƯỚC 6: NHẬP NĂNG LƯỢNG & BÁO HỎNG
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hướng dẫn - Bước 6: Nhập Năng lượng & Báo hỏng", "Phần 3: Hướng dẫn sử dụng")
    add_two_columns(
        slide,
        "Đo thông số Năng lượng / Nhiên liệu",
        [
            "• Tích chọn checkbox 'Mức năng lượng' đối với các thiết bị cần đo thông số kỹ thuật (Ví dụ: Máy bơm cứu hỏa, Bình dưỡng khí SCBA, Thiết bị cắt thủy lực...).",
            "• Nhập giá trị cụ thể đo được ngoài thực tế vào ô văn bản hiện ra (Ví dụ: nhập '90%', '300 bar', 'Đầy dầu').",
            "• Đối với thiết bị thường (vòi, lăng, rìu), hệ thống mặc định để 'Không áp dụng'."
        ],
        "Ghi nhận Sự cố & Báo hỏng",
        [
            "• Tích chọn checkbox 'Hỏng' nếu phát hiện thiết bị bị hỏng hóc, nứt vỡ hoặc thiếu hụt.",
            "• Nhập chi tiết mô tả lỗi vào ô ghi chú.",
            "• Thiết bị báo hỏng sẽ được hệ thống bôi đỏ nổi bật khi gửi tin nhắn giám sát sang Discord để chỉ huy lập tức có phương án thay thế kịp thời."
        ],
        card_color_right=LIGHT_GRAY, border_color_right=RED
    )

    # -------------------------------------------------------------
    # SLIDE 15: HƯỚNG DẪN BƯỚC 7: CẬP NHẬT THÔNG SỐ VẬN HÀNH XE
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hướng dẫn - Bước 7: Cập nhật Thông số Xe chữa cháy", "Phần 3: Hướng dẫn sử dụng")
    add_two_columns(
        slide,
        "Nhập thông số vận hành của Xe",
        [
            "• Phía dưới sơ đồ xe có bảng cập nhật thông số vận hành động cơ và chất chữa cháy mang theo:",
            "  - Nhiên liệu xe: Nhập số phần trăm (%) bình xăng/dầu còn lại.",
            "  - Lượng nước: Nhập số lít nước chữa cháy hiện có trong téc xe (Ví dụ: 4000L).",
            "  - Lượng bọt: Nhập số lít hóa chất bọt chữa cháy mang theo (Ví dụ: 400L)."
        ],
        "Lưu trữ và Gửi thông tin",
        [
            "• Nhấn nút 'Lưu thông số xe' để gửi báo cáo vận hành riêng biệt lên bảng thống kê.",
            "• Dữ liệu này được lưu trữ trong bảng Thống kê hàng ngày trên Sheets.",
            "• Cơ chế Fallback thông minh: Tự động tải lại dữ liệu của ngày gần nhất nếu hôm nay chưa cập nhật thông số xe, tránh việc bỏ trống số liệu."
        ]
    )

    # -------------------------------------------------------------
    # SLIDE 16: HƯỚNG DẪN BƯỚC 8: GỬI BÁO CÁO & ĐỒNG BỘ
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hướng dẫn - Bước 8: Gửi báo cáo & Kết thúc", "Phần 3: Hướng dẫn sử dụng")
    add_two_columns(
        slide,
        "Gửi Báo cáo Tổng hợp",
        [
            "1. Sau khi kiểm tra đủ 9 ngăn chứa (tất cả các nút chuyển sang màu xanh lá) và lưu thông số xe.",
            "2. Bấm nút 'Gửi báo cáo kiểm tra xe' ở chân trang web.",
            "3. Hệ thống sẽ tự động tổng hợp dữ liệu, gửi qua API Apps Script để ghi nhận lên Google Sheets.",
            "4. Đồng thời đẩy tin nhắn thông báo tình trạng xe qua Webhook sang kênh Discord trực ban."
        ],
        "Chu kỳ Ngày kiểm tra mới",
        [
            "• Điểm đổi mới kỹ thuật: Mốc ngày mới được quy định cố định là 7h30 sáng hàng ngày (phù hợp giờ bàn giao ca trực ban tại đơn vị).",
            "• Khi cán bộ mở trang web sau 7h30 sáng, hệ thống tự động kiểm tra xem có sheet dữ liệu của ngày hôm đó chưa. Nếu chưa, Apps Script tự động tạo mới các sheet ngày."
        ],
        card_color_right=LIGHT_GRAY
    )

    # -------------------------------------------------------------
    # SLIDE 17: GIÁM SÁT QUA DISCORD WEBHOOK & BOT
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Hệ thống Giám sát qua Webhook & Bot Discord", "Phần 4: Quản lý & Định hướng")
    add_two_columns(
        slide,
        "Đẩy tin nhắn Webhook thời gian thực",
        [
            "• Khi cán bộ lưu thông số xe hoặc gửi báo cáo ngăn thiết bị, tin nhắn lập tức xuất hiện trên nhóm Discord.",
            "• Định dạng tin nhắn Embed đẹp mắt:",
            "  - Tiêu đề ghi rõ BKS xe và tên xe chữa cháy.",
            "  - Các thông số vận hành hiển thị bằng biểu tượng trực quan: ⛽ Nhiên liệu | 💧 Nước | ✨ Bọt.",
            "  - Ghi nhận chi tiết cán bộ thực hiện và mốc thời gian gửi báo cáo chính xác đến từng giây."
        ],
        "Truy vấn báo cáo nhanh qua Bot",
        [
            "• Chỉ huy đơn vị có thể truy vấn nhanh tình trạng xe trực ban bằng dòng lệnh Discord.",
            "• Câu lệnh: `!baocao` hoặc `!summary`.",
            "• Discord Bot tự động gọi API Apps Script đọc bảng tính Google Sheets và trả về thông tin tổng hợp trực quan ngay trong phòng chat.",
            "• Nếu hôm nay chưa kiểm tra, bot sẽ báo lỗi để chỉ huy kịp thời đôn đốc trực ban."
        ],
        border_color_right=RED
    )

    # -------------------------------------------------------------
    # SLIDE 18: QUẢN TRỊ DỄ DÀNG TRÊN GOOGLE SHEETS
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Quản trị dễ dàng trực tiếp trên Google Sheets", "Phần 4: Quản lý & Định hướng")
    add_card(slide, Inches(0.6), Inches(1.8), Inches(5.8), Inches(4.8), 
             "1. Quản lý Danh bạ Cán bộ", 
             [
                 "• Danh sách cán bộ kiểm tra được lưu tại tab 'cán_bộ' của file Google Sheets.",
                 "• Bảng gồm hai cột đơn giản: 'Mã số' (6 chữ số hiệu CAND) và 'Tên' (Họ tên cán bộ).",
                 "• Chỉ huy muốn thêm cán bộ mới hoặc điều chuyển cán bộ đi chỉ cần chỉnh sửa trực tiếp dòng dữ liệu trên Google Sheets.",
                 "• Web App sẽ tự động cập nhật danh sách xác thực động mà không cần can thiệp vào mã nguồn Front-end."
             ])
    add_card(slide, Inches(6.9), Inches(1.8), Inches(5.8), Inches(4.8), 
             "2. Quản lý Dữ liệu Lịch sử Kiểm tra", 
             [
                 "• Bảng dữ liệu tự động tạo mới theo ngày gồm hai tab chính:",
                 "  - Tab 'Thống kê DD-MM-YYYY': Lưu thông số xe và thông tin chung về ca trực.",
                 "  - Tab 'Chi tiết DD-MM-YYYY': Lưu chi tiết tình trạng của từng thiết bị nghiệp vụ.",
                 "• Thuận tiện cho việc xuất báo cáo tuần, tháng, quý hoặc xuất file Excel phục vụ công tác thanh tra, kiểm tra định kỳ của cấp trên."
             ], card_color=LIGHT_GRAY, border_color=RED)

    # -------------------------------------------------------------
    # SLIDE 19: KẾT QUẢ VÀ ĐÁNH GIÁ THỰC TẾ
    # -------------------------------------------------------------
    slide = create_base_slide(prs, "Kết quả Thử nghiệm & Đánh giá Thực tế", "Phần 4: Quản lý & Định hướng")
    metrics = [
        ("-85%", "Rút ngắn Thời gian", [
            "Giảm thời gian kiểm tra xe chữa cháy từ 35-40 phút xuống còn dưới 5 phút mỗi xe.",
            "Không còn tình trạng viết tay báo cáo, nâng cao năng suất trực ban."
        ]),
        ("100%", "Độ chính xác Dữ liệu", [
            "Xác thực chính xác danh tính cán bộ kiểm tra qua số hiệu CAND.",
            "Không xảy ra sai sót dữ liệu, thất lạc thông tin lịch sử kiểm tra."
        ]),
        ("24/7", "Khả năng Giám sát", [
            "Lãnh đạo đơn vị có thể theo dõi tình trạng xe sẵn sàng chiến đấu mọi lúc mọi nơi.",
            "Chỉ đạo điều động phương tiện chính xác dựa trên lượng nước/bọt thực tế."
        ])
    ]
    add_metrics_layout(slide, metrics)

    # -------------------------------------------------------------
    # SLIDE 20: ĐỊNH HƯỚNG PHÁT TRIỂN & KẾT LUẬN
    # -------------------------------------------------------------
    title_end = "KẾT LUẬN & ĐỊNH HƯỚNG NÂNG CẤP"
    subtitle_end = "Tiếp tục cải tiến ứng dụng công nghệ để nâng cao sức chiến đấu của lực lượng PCCC & CNCH"
    metadata_end = [
        "Định hướng nâng cấp:",
        "1. Tích hợp định vị GPS của xe chữa cháy để đồng bộ tọa độ thời gian thực.",
        "2. Áp dụng AI nhận diện thiết bị qua camera để tự động chấm điểm hao mòn vật lý.",
        "3. Xây dựng bản đồ cấp nước chữa cháy trực tuyến phục vụ chỉ huy chữa cháy.",
        "",
        "Xin trân trọng cảm ơn Ban Chỉ huy đơn vị đã quan tâm chỉ đạo thực hiện!"
    ]
    create_cover_slide(prs, title_end, subtitle_end, metadata_end)
    
    # -------------------------------------------------------------
    # LƯU FILE POWERPOINT (LƯU VÀO CẢ WORKSPACE VÀ DESKTOP)
    # -------------------------------------------------------------
    output_path = "/Users/maxi/Library/CloudStorage/OneDrive-Personal/AI Antigravity/he_thong_kiem_tra_slide.pptx"
    desktop_path = "/Users/maxi/Desktop/he_thong_kiem_tra_slide.pptx"
    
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
