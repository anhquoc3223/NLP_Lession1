from flask import Flask, render_template, request, jsonify
import re
import random

app = Flask(__name__)

class RestaurantChatbot:
    def __init__(self):
        # Định nghĩa các luật từ khóa - phản hồi
        self.rules = {
            # Chào hỏi
            'chào|hello|hi|xin chào|chào bạn': [
                "Xin chào! Tôi là chatbot của nhà hàng. Tôi có thể giúp bạn tìm hiểu về menu món ăn của chúng tôi. Bạn muốn biết gì?",
                "Chào bạn! Chào mừng đến với nhà hàng của chúng tôi. Tôi sẵn sàng giúp bạn khám phá các món ăn ngon!"
            ],
            
            # Món khai vị
            'khai vị|appetizer|món đầu|đồ ăn nhẹ': [
                "Chúng tôi có các món khai vị hấp dẫn:\n• Gỏi cuốn tôm thịt - 45,000đ\n• Nem nướng Nha Trang - 55,000đ\n• Chả cá Lã Vọng - 65,000đ\n• Salad rau củ tươi - 35,000đ\nBạn muốn thử món nào?",
                "Món khai vị của chúng tôi rất đa dạng:\n• Bánh xèo miền Tây - 50,000đ\n• Bún chả Hà Nội - 60,000đ\n• Phở cuốn - 40,000đ\n• Chả cá Lã Vọng - 65,000đ"
            ],
            
            # Món chính
            'món chính|main course|đồ ăn chính|món ăn chính': [
                "Món chính của chúng tôi bao gồm:\n• Phở bò tái - 75,000đ\n• Bún bò Huế - 80,000đ\n• Cơm tấm sườn nướng - 70,000đ\n• Bánh mì thịt nướng - 45,000đ\n• Cơm gà nướng - 65,000đ\n• Lẩu thái chua cay - 180,000đ (cho 2-3 người)",
                "Các món chính đặc sắc:\n• Bún chả Hà Nội - 60,000đ\n• Phở gà - 70,000đ\n• Cơm sườn nướng - 75,000đ\n• Bánh canh cua - 55,000đ\n• Mì Quảng - 65,000đ"
            ],
            
            # Món canh
            'canh|soup|món canh|súp': [
                "Chúng tôi có các món canh ngon:\n• Canh chua cá lóc - 85,000đ\n• Canh khổ qua nhồi thịt - 75,000đ\n• Canh bí đỏ thịt bằm - 65,000đ\n• Canh chua tôm - 80,000đ\n• Súp cua - 45,000đ",
                "Món canh đặc sắc:\n• Canh chua cá bông lau - 90,000đ\n• Canh măng chua - 70,000đ\n• Canh rau củ thập cẩm - 60,000đ\n• Súp nấm - 50,000đ"
            ],
            
            # Món chiên/rán
            'chiên|rán|fried|đồ chiên': [
                "Món chiên giòn ngon:\n• Gà rán giòn - 95,000đ\n• Cá chiên xù - 85,000đ\n• Tôm chiên bột - 90,000đ\n• Khoai tây chiên - 35,000đ\n• Chả cá chiên - 70,000đ",
                "Đồ chiên hấp dẫn:\n• Cánh gà chiên mắm - 80,000đ\n• Cá basa chiên nước mắm - 75,000đ\n• Bánh xèo - 50,000đ\n• Nem rán - 45,000đ"
            ],
            
            # Món nướng
            'nướng|grilled|barbecue|đồ nướng': [
                "Món nướng thơm ngon:\n• Thịt bò nướng - 120,000đ\n• Cá nướng muối ớt - 95,000đ\n• Tôm nướng bơ tỏi - 100,000đ\n• Sườn nướng BBQ - 110,000đ\n• Gà nướng mật ong - 85,000đ",
                "Đồ nướng đặc sắc:\n• Bò nướng lá lốt - 90,000đ\n• Cá lóc nướng trui - 80,000đ\n• Tôm nướng sa tế - 95,000đ\n• Thịt heo nướng - 75,000đ"
            ],
            
            # Món chay
            'chay|vegetarian|món chay|đồ chay': [
                "Món chay thanh đạm:\n• Cơm chay thập cẩm - 55,000đ\n• Bún chay - 45,000đ\n• Phở chay - 50,000đ\n• Gỏi cuốn chay - 40,000đ\n• Canh chua chay - 60,000đ",
                "Thực đơn chay phong phú:\n• Lẩu chay - 120,000đ (cho 2-3 người)\n• Cơm sườn chay - 50,000đ\n• Bánh xèo chay - 45,000đ\n• Salad chay - 35,000đ"
            ],
            
            # Đồ uống
            'đồ uống|drink|nước|beverage': [
                "Đồ uống đa dạng:\n• Nước ngọt các loại - 15,000đ\n• Nước cam ép - 25,000đ\n• Nước dừa tươi - 20,000đ\n• Trà đá - 10,000đ\n• Cà phê đen/đá - 15,000đ\n• Sinh tố các loại - 30,000đ",
                "Thức uống giải khát:\n• Nước chanh dây - 20,000đ\n• Trà sữa - 25,000đ\n• Nước mía - 15,000đ\n• Bia Sài Gòn - 25,000đ\n• Rượu vang - 150,000đ/chai"
            ],
            
            # Tráng miệng
            'tráng miệng|dessert|đồ ngọt|bánh ngọt': [
                "Món tráng miệng ngọt ngào:\n• Chè đậu đỏ - 20,000đ\n• Chè ba màu - 25,000đ\n• Bánh flan - 18,000đ\n• Kem dừa - 15,000đ\n• Bánh tiramisu - 35,000đ",
                "Đồ ngọt hấp dẫn:\n• Chè khúc bạch - 22,000đ\n• Bánh bông lan - 20,000đ\n• Kem ốc quế - 12,000đ\n• Chè thái - 25,000đ"
            ],
            
            # Giá cả
            'giá|price|cost|bao nhiêu|đắt|rẻ': [
                "Giá cả của chúng tôi rất hợp lý:\n• Món khai vị: 35,000đ - 65,000đ\n• Món chính: 45,000đ - 120,000đ\n• Món canh: 60,000đ - 90,000đ\n• Đồ uống: 10,000đ - 30,000đ\n• Tráng miệng: 12,000đ - 35,000đ\nTất cả đều tươi ngon và đảm bảo chất lượng!",
                "Chúng tôi cam kết giá cả hợp lý và chất lượng tốt. Bạn có thể xem chi tiết giá từng món khi hỏi về loại món cụ thể. Tất cả nguyên liệu đều tươi ngon và được chế biến cẩn thận."
            ],
            
            # Đặc sản
            'đặc sản|specialty|món đặc biệt|signature': [
                "Đặc sản của nhà hàng:\n• Phở bò tái (đặc sản Hà Nội) - 75,000đ\n• Bún bò Huế (đặc sản Huế) - 80,000đ\n• Cơm tấm sườn nướng (đặc sản Sài Gòn) - 70,000đ\n• Lẩu thái chua cay - 180,000đ\n• Gà rán giòn (công thức gia truyền) - 95,000đ",
                "Món đặc biệt không thể bỏ qua:\n• Bún chả Hà Nội - 60,000đ\n• Canh chua cá lóc - 85,000đ\n• Thịt bò nướng - 120,000đ\n• Bánh xèo miền Tây - 50,000đ"
            ],
            
            # Thông tin nhà hàng
            'giờ mở cửa|opening hours|thời gian|mở cửa': [
                "Giờ mở cửa của nhà hàng:\n• Thứ 2 - Chủ nhật: 6:00 - 22:00\n• Giờ cao điểm: 11:30 - 13:30 và 18:00 - 20:00\n• Chúng tôi phục vụ cả ngày, không nghỉ trưa",
                "Thời gian hoạt động:\n• Mở cửa: 6:00 sáng\n• Đóng cửa: 22:00 tối\n• Phục vụ liên tục từ sáng đến tối"
            ],
            
            # Địa chỉ
            'địa chỉ|address|location|ở đâu': [
                "Địa chỉ nhà hàng:\n📍 123 Đường Lê Lợi, Quận 1, TP.HCM\n📞 Hotline: 0901 234 567\n📧 Email: info@nhahang.com\n\nChúng tôi nằm ngay trung tâm thành phố, rất dễ tìm!",
                "Thông tin liên hệ:\n• Địa chỉ: 123 Đường Lê Lợi, Quận 1, TP.HCM\n• Điện thoại: 0901 234 567\n• Website: www.nhahang.com\n• Facebook: Nhà Hàng Đặc Sản"
            ],
            
            # Cảm ơn
            'cảm ơn|thank you|thanks|cám ơn': [
                "Không có gì! Rất vui được phục vụ bạn. Chúc bạn có bữa ăn ngon miệng tại nhà hàng của chúng tôi!",
                "Cảm ơn bạn đã quan tâm! Hẹn gặp lại bạn tại nhà hàng. Chúc bạn ngon miệng!"
            ],
            
            # Đặt bàn
            'đặt bàn|reservation|book table|đặt chỗ|booking': [
                "Để đặt bàn, bạn có thể:\n📞 Gọi hotline: 0901 234 567\n💬 Nhắn tin Facebook: Nhà Hàng Đặc Sản\n🌐 Đặt online: www.nhahang.com\n\nChúng tôi khuyến khích đặt bàn trước, đặc biệt vào cuối tuần!",
                "Đặt bàn rất dễ dàng:\n• Gọi điện: 0901 234 567\n• Đặt qua website\n• Nhắn tin Facebook\n• Đến trực tiếp nhà hàng\n\nLưu ý: Đặt bàn trước 30 phút để đảm bảo có chỗ!"
            ],
            
            # Khuyến mãi
            'khuyến mãi|promotion|giảm giá|discount|ưu đãi': [
                "🎉 Khuyến mãi hiện tại:\n• Giảm 20% cho combo 2 người (áp dụng 17:00-19:00)\n• Miễn phí tráng miệng cho đơn từ 200,000đ\n• Giảm 15% cho sinh nhật (có CMND)\n• Combo gia đình 4 người chỉ 350,000đ\n\nChi tiết: 0901 234 567",
                "Ưu đãi đặc biệt:\n• Happy Hour: 14:00-17:00 giảm 30% đồ uống\n• Thứ 2: Giảm 25% món chay\n• Thứ 6: Buffet lẩu 199,000đ/người\n• Combo ngày lễ: Giảm 40% cho nhóm 6+ người"
            ],
            
            # Dịch vụ giao hàng
            'giao hàng|delivery|ship|mang về|take away': [
                "🚚 Dịch vụ giao hàng:\n• Phí ship: 15,000đ (đơn tối thiểu 100,000đ)\n• Miễn phí ship đơn từ 200,000đ\n• Thời gian giao: 30-45 phút\n• Khu vực: Bán kính 5km từ nhà hàng\n• Hotline đặt hàng: 0901 234 567",
                "Giao hàng tận nơi:\n• Đặt hàng: 0901 234 567\n• Thời gian: 30-45 phút\n• Phí ship: 15,000đ (miễn phí đơn 200k+)\n• Thanh toán: Tiền mặt, chuyển khoản\n• Khu vực: Quận 1, 3, 5, 10, Bình Thạnh"
            ],
            
            # Thành phần món ăn
            'thành phần|ingredient|nguyên liệu|allergen|dị ứng': [
                "Thông tin thành phần món ăn:\n• Tất cả món đều sử dụng nguyên liệu tươi\n• Không sử dụng chất bảo quản\n• Món chay: 100% thực vật, không trứng/sữa\n• Món có gluten: Bánh mì, bánh xèo, phở\n• Món cay: Có dấu hiệu 🌶️ trong menu\n\nCần thông tin chi tiết, vui lòng hỏi nhân viên!",
                "Nguyên liệu và dị ứng:\n• Hải sản: Tôm, cua, cá (một số món)\n• Đậu phộng: Có trong một số món chay\n• Sữa: Có trong bánh flan, kem\n• Gluten: Bánh mì, bún, phở\n• Ớt: Món cay có dấu hiệu 🌶️\n\nBáo nhân viên nếu có dị ứng!"
            ],
            
            # Feedback và đánh giá
            'feedback|đánh giá|review|góp ý|phản hồi': [
                "💬 Chúng tôi rất quan tâm đến ý kiến của bạn:\n• Facebook: Nhà Hàng Đặc Sản\n• Google Review: Tìm 'Nhà Hàng Đặc Sản'\n• Email: feedback@nhahang.com\n• Hotline: 0901 234 567\n\nMọi góp ý đều được ghi nhận và cải thiện!",
                "Đánh giá và góp ý:\n• Facebook: Nhà Hàng Đặc Sản\n• Google Maps: Đánh giá 5 sao\n• Zalo: 0901 234 567\n• Website: Mục 'Liên hệ'\n\nCảm ơn bạn đã tin tưởng và ủng hộ!"
            ]
        }
    
    def find_response(self, user_input):
        """Tìm phản hồi phù hợp dựa trên input của người dùng"""
        user_input = user_input.lower().strip()
        
        # Kiểm tra từng luật
        for pattern, responses in self.rules.items():
            if re.search(pattern, user_input):
                return random.choice(responses)
        
        # Phản hồi mặc định
        default_responses = [
            "Xin lỗi, tôi chưa hiểu rõ câu hỏi của bạn. Bạn có thể hỏi về menu, giá cả, địa chỉ, hoặc giờ mở cửa của nhà hàng.",
            "Tôi có thể giúp bạn tìm hiểu về menu món ăn, giá cả, địa chỉ nhà hàng. Bạn muốn biết gì cụ thể?",
            "Hãy cho tôi biết bạn quan tâm đến món gì? Tôi có thể giới thiệu về khai vị, món chính, canh, đồ nướng, món chay, đồ uống, hoặc tráng miệng.",
            "Bạn có thể hỏi tôi về:\n• Menu các món ăn\n• Giá cả\n• Địa chỉ nhà hàng\n• Giờ mở cửa\n• Đặc sản của nhà hàng"
        ]
        return random.choice(default_responses)

# Khởi tạo chatbot
chatbot = RestaurantChatbot()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '')
    bot_response = chatbot.find_response(user_message)
    return jsonify({'response': bot_response})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
