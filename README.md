# Chatbot Nhà Hàng - Menu Món Ăn

## 👥 Thành viên nhóm:
- **Nguyễn Thành Luân** - MSHV: 2591312
- **Nguyễn Anh Quốc** - MSHV: 2591321

## 🎯 Mục tiêu đề tài:
Xây dựng một chatbot đơn giản theo hướng rule-based bằng Python, có giao diện HTML, CSS, JS cơ bản. Trong chatbot có các tính năng cho chủ đề hỏi đáp về menu một nhà hàng có các dịch vụ về món ăn, đồ uống, và xây dựng trên ngôn ngữ hoàn toàn bằng tiếng Việt (có hỗ trợ hỏi tiếng Anh trả lời tiếng Việt).

---

Một chatbot rule-based được xây dựng bằng Python Flask với giao diện web HTML/CSS/JavaScript đơn giản, chuyên hỗ trợ khách hàng tìm hiểu về menu món ăn của nhà hàng.

## 🍽️ Tính năng

- **Chatbot thông minh**: Sử dụng 10+ luật từ khóa-phản hồi về menu món ăn
- **Giao diện đẹp**: Thiết kế hiện đại, responsive trên mọi thiết bị
- **Tương tác mượt mà**: Nút nhanh, phím tắt, hiệu ứng animation
- **Ngôn ngữ tiếng Việt**: Hoàn toàn bằng tiếng Việt (hỗ trợ hỏi tiếng Anh)
- **Chạy localhost**: Dễ dàng triển khai và sử dụng

## 📋 Menu được hỗ trợ

### Món ăn
- **Khai vị**: Gỏi cuốn, nem nướng, chả cá, salad...
- **Món chính**: Phở, bún bò, cơm tấm, bánh mì, lẩu...
- **Món canh**: Canh chua, canh khổ qua, súp cua...
- **Đồ chiên/rán**: Gà rán, cá chiên, tôm chiên...
- **Đồ nướng**: Thịt bò nướng, cá nướng, tôm nướng...
- **Món chay**: Cơm chay, bún chay, phở chay...

### Dịch vụ
- **Đồ uống**: Nước ngọt, nước ép, trà, cà phê, sinh tố...
- **Tráng miệng**: Chè, bánh flan, kem, tiramisu...
- **Thông tin**: Giá cả, địa chỉ, giờ mở cửa, đặc sản
- **Đặt bàn**: Hướng dẫn đặt bàn qua hotline, website, Facebook
- **Khuyến mãi**: Combo, giảm giá, ưu đãi đặc biệt
- **Giao hàng**: Dịch vụ ship tận nơi, phí ship, thời gian giao
- **Thành phần**: Thông tin nguyên liệu, dị ứng, món chay
- **Feedback**: Đánh giá, góp ý, liên hệ

## 🚀 Cài đặt và chạy

### Yêu cầu hệ thống
- Python 3.7+
- pip (Python package manager)

### Bước 1: Clone hoặc tải project
```bash
# Nếu có git
git clone <repository-url>
cd chatbot-nha-hang

# Hoặc tải và giải nén file zip
```

### Bước 2: Cài đặt dependencies
```bash
pip install -r requirements.txt
```

### Bước 3: Chạy ứng dụng
```bash
python app.py
```

### Bước 4: Truy cập chatbot
Mở trình duyệt và truy cập: `http://localhost:5000`

## 🎯 Cách sử dụng

### Giao diện chính
- **Chat area**: Khu vực trò chuyện với chatbot
- **Quick buttons**: Nút nhanh để hỏi về các chủ đề phổ biến
- **Input box**: Ô nhập tin nhắn ở cuối trang

### Các câu hỏi mẫu
```
Tiếng Việt:
- "Chào bạn"
- "Món khai vị có gì?"
- "Giá cả như thế nào?"
- "Địa chỉ nhà hàng ở đâu?"
- "Món chay có không?"
- "Đồ uống gì ngon?"
- "Tráng miệng có gì?"
- "Giờ mở cửa thế nào?"
- "Đặt bàn như thế nào?"
- "Có khuyến mãi gì không?"

Tiếng Anh (trả lời tiếng Việt):
- "Hello"
- "What appetizers do you have?"
- "What is the price?"
- "Where is the restaurant?"
- "Do you have vegetarian food?"
- "What drinks are good?"
- "What desserts do you have?"
- "What are your opening hours?"
```

### Phím tắt
- **Enter**: Gửi tin nhắn
- **Ctrl/Cmd + K**: Focus vào ô nhập
- **Escape**: Xóa nội dung ô nhập

## 🏗️ Cấu trúc project

```
chatbot-nha-hang/
├── app.py                 # Backend Flask chính
├── requirements.txt       # Dependencies Python
├── README.md             # Hướng dẫn sử dụng
├── templates/
│   └── index.html        # Giao diện HTML
└── static/
    ├── css/
    │   └── style.css     # Styling CSS
    └── js/
        └── script.js     # JavaScript tương tác
```

## 🔧 Tùy chỉnh

### Thêm luật mới
Chỉnh sửa file `app.py`, thêm vào dictionary `self.rules`:

```python
'keyword_pattern': [
    "Phản hồi 1",
    "Phản hồi 2"
]
```

### Thay đổi giao diện
- **CSS**: Chỉnh sửa `static/css/style.css`
- **HTML**: Chỉnh sửa `templates/index.html`
- **JavaScript**: Chỉnh sửa `static/js/script.js`

### Thay đổi menu
Cập nhật nội dung phản hồi trong `app.py` để phù hợp với menu thực tế của nhà hàng.

## 🎨 Tính năng giao diện

- **Responsive design**: Tương thích mobile, tablet, desktop
- **Modern UI**: Gradient background, glass morphism effect
- **Smooth animations**: Hover effects, loading spinner, slide animations
- **Interactive elements**: Quick action buttons, typing indicators
- **Accessibility**: Keyboard navigation, focus management

## 🐛 Xử lý lỗi

### Lỗi thường gặp

1. **Port 5000 đã được sử dụng**
   ```bash
   # Thay đổi port trong app.py
   app.run(debug=True, host='0.0.0.0', port=5001)
   ```

2. **Module không tìm thấy**
   ```bash
   # Cài đặt lại dependencies
   pip install -r requirements.txt
   ```

3. **Lỗi kết nối**
   - Kiểm tra firewall
   - Đảm bảo Python đang chạy
   - Kiểm tra log trong terminal

## 📱 Tương thích

- **Trình duyệt**: Chrome, Firefox, Safari, Edge (phiên bản mới)
- **Hệ điều hành**: Windows, macOS, Linux
- **Thiết bị**: Desktop, laptop, tablet, smartphone

## 🔮 Phát triển tương lai

- [ ] Thêm tính năng đặt bàn
- [ ] Thêm thông tin khuyến mãi
- [ ] Thêm dịch vụ giao hàng
- [ ] Thêm thông tin thành phần món ăn
- [ ] Thêm tính năng feedback
- [ ] Tích hợp cơ sở dữ liệu
- [ ] Tích hợp thanh toán
- [ ] Hỗ trợ đa ngôn ngữ
- [ ] AI/ML để cải thiện phản hồi
- [ ] Tích hợp mạng xã hội

## 📞 Hỗ trợ

Nếu gặp vấn đề hoặc có câu hỏi, vui lòng:
1. Kiểm tra phần "Xử lý lỗi" trong README
2. Xem log lỗi trong terminal
3. Tạo issue trên repository

## 📄 License

Dự án này được phát hành dưới giấy phép MIT. Xem file LICENSE để biết thêm chi tiết.

---

## 📚 Tài liệu tham khảo

- **Flask Documentation**: https://flask.palletsprojects.com/
- **HTML/CSS/JavaScript**: W3Schools, MDN Web Docs
- **Rule-based Chatbot**: Pattern matching với Regular Expression
- **Vietnamese NLP**: Xử lý ngôn ngữ tự nhiên tiếng Việt

---

**Được phát triển bởi: Nguyễn Thành Luân & Nguyễn Anh Quốc**  
**Chúc bạn sử dụng chatbot vui vẻ! 🍽️✨**
