# Hệ Thống Kiểm Tra Phương Tiện & Thiết Bị Nghiệp Vụ (DUANCHECKV1)

Hệ thống quản lý, kiểm tra trực quan phương tiện và trang thiết bị chuyên dụng phục vụ công tác chữa cháy, cứu nạn, cứu hộ hàng ngày. Hệ thống tích hợp giữa giao diện Web di động (quét mã QR, sơ đồ xe trực quan), Cơ sở dữ liệu Google Sheets và kênh giám sát Discord (Webhook & Bot).

---

## 🚀 Các Tính Năng Chính
1. **Quét mã QR định danh:** Quét mã QR vật lý dán trên xe để truy cập trực tiếp vào giao diện kiểm tra của xe đó.
2. **Sơ đồ xe chữa cháy trực quan:** Giao diện mô phỏng thân xe với các vị trí ngăn chứa thiết bị (Cabin trái/phải, ngăn đầu bơm sau). Nút bấm đổi màu động biểu diễn trạng thái kiểm tra.
3. **Kiểm tra chi tiết & Đối chiếu ảnh mẫu:** Cán bộ đối chiếu thiết bị thực tế với ảnh mẫu quy chuẩn hiển thị sẵn trên web để đảm bảo sự ngăn nắp, đầy đủ.
4. **Quản lý mức năng lượng & báo hỏng:** Cho phép nhập thông số kỹ thuật (Ví dụ: `80%`, `300 bar`) đối với thiết bị cần đo năng lượng và bôi đỏ nổi bật khi báo hỏng.
5. **Đồng bộ Google Sheets tự động:** Lưu trữ dữ liệu lịch sử và thông số xe vận hành hàng ngày (Nhiên liệu, Nước, Bọt).
6. **Giám sát thời gian thực qua Discord:** Gửi thông báo trực ban qua Webhook và hỗ trợ truy vấn báo cáo nhanh qua câu lệnh Discord Bot (`!baocao`).

---

## 📂 Cấu Trúc Thư Mục
* **`trang1.html`**: Trang chủ truy cập, hỗ trợ quét mã QR qua camera điện thoại và xác thực mã cán bộ trực ban.
* **`trang2.html`**: Trang kiểm tra chi tiết, sơ đồ xe chữa cháy, checklist thiết bị và form cập nhật thông số xe.
* **`style.css`**: Giao diện thiết kế cao cấp (Premium Navy/Red Theme), mượt mà, hỗ trợ Responsive co giãn trên di động.
* **`config.js`**: Cấu hình cơ sở dữ liệu mô phỏng tĩnh và thuật toán mã hóa khóa QR (`Base36 Custom Cipher`).
* **`discord_bot.js`**: Mã nguồn Discord Bot (Node.js) nhận lệnh tra cứu và phản hồi báo cáo trực ca.
* **`google_apps_script.js`**: Backend chạy trên Google Sheets (đọc/ghi dữ liệu, tự tạo sheet theo ngày, đẩy Webhook).
* **`generate_slides.py`**: Script sinh bộ slide báo cáo thuyết trình tự động (20 trang) phục vụ trình bày Lãnh đạo.

---

## 🛠️ Hướng Dẫn Thiết Lập Hệ Thống

### 1. Cấu hình Google Sheets & Apps Script
1. Tạo một bảng tính Google Sheets mới.
2. Tạo thêm một tab tên là `cán_bộ` có 2 cột: `Mã số` (Mã cán bộ gồm 6 số) và `Tên` (Họ và tên cán bộ). Nhập danh sách cán bộ của bạn vào đây.
3. Vào **Tiện ích mở rộng (Extensions)** > **Apps Script**.
4. Copy toàn bộ nội dung tệp `google_apps_script_to_paste.js` dán vào cửa sổ soạn thảo.
5. Cập nhật biến `DISCORD_WEBHOOK_URL` ở đầu script bằng URL Webhook phòng chat Discord của bạn.
6. Lưu dự án lại và nhấn **Triển khai (Deploy)** > **Triển khai mới (New deployment)**:
   - Loại triển khai: **Ứng dụng khách Web (Web app)**.
   - Thực thi dưới quyền: **Tôi (Me)**.
   - Quyền truy cập: **Bất kỳ ai (Anyone)**.
7. Copy đường dẫn Web App URL nhận được và cập nhật vào:
   - Biến `GOOGLE_SCRIPT_API_URL` ở đầu file `discord_bot.js`.
   - Biến `GOOGLE_SCRIPT_API_URL` trong tệp `trang2.html` (khoảng dòng 1238).

### 2. Thiết lập Discord Bot (Chạy cục bộ hoặc Máy chủ)
1. Tải và cài đặt Node.js trên máy của bạn.
2. Trong thư mục này, tạo một tệp tin tên là `.env` (nằm cạnh tệp `discord_bot.js`) để chứa Token của Bot Discord bảo mật:
   ```env
   DISCORD_TOKEN=MÃ_TOKEN_BOT_DISCORD_CỦA_BẠN
   ```
3. Mở Terminal tại thư mục này và cài đặt các thư viện cần thiết:
   ```bash
   npm install
   ```
4. Khởi chạy Bot Discord:
   ```bash
   npm start
   ```

---

## 📋 Các Câu Lệnh Discord Bot
* `!huongdan` hoặc `!help`: Xem hướng dẫn sử dụng bot.
* `!check [BKS]` (Ví dụ: `!check 14A01582`): Tra cứu nhanh tiến độ kiểm tra của xe chữa cháy cụ thể.
* `!baocao` hoặc `!summary`: Hiển thị báo cáo tổng hợp nhanh tình trạng xe và thiết bị trong ngày.
