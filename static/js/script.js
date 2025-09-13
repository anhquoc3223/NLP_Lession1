// Chatbot JavaScript functionality
class RestaurantChatbot {
    constructor() {
        this.chatMessages = document.getElementById('chatMessages');
        this.messageInput = document.getElementById('messageInput');
        this.sendButton = document.getElementById('sendButton');
        this.loadingSpinner = document.getElementById('loadingSpinner');
        
        this.initializeEventListeners();
        this.scrollToBottom();
    }

    initializeEventListeners() {
        // Send message on button click
        this.sendButton.addEventListener('click', () => this.sendMessage());
        
        // Send message on Enter key press
        this.messageInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        });
        
        // Enable/disable send button based on input
        this.messageInput.addEventListener('input', () => {
            this.sendButton.disabled = this.messageInput.value.trim() === '';
        });
        
    }

    async sendMessage() {
        const message = this.messageInput.value.trim();
        if (!message) return;

        // Add user message to chat
        this.addMessage(message, 'user');
        
        // Clear input and disable send button
        this.messageInput.value = '';
        this.sendButton.disabled = true;
        
        // Show loading spinner
        this.showLoading();
        
        try {
            // Send message to backend
            const response = await fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message: message })
            });
            
            if (!response.ok) {
                throw new Error('Network response was not ok');
            }
            
            const data = await response.json();
            
            // Hide loading spinner
            this.hideLoading();
            
            // Add bot response to chat
            setTimeout(() => {
                this.addMessage(data.response, 'bot');
            }, 500); // Small delay for better UX
            
        } catch (error) {
            console.error('Error:', error);
            this.hideLoading();
            this.addMessage('Xin lỗi, có lỗi xảy ra. Vui lòng thử lại sau.', 'bot');
        }
    }

    addMessage(content, sender) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;
        
        const avatar = document.createElement('div');
        avatar.className = 'message-avatar';
        avatar.innerHTML = sender === 'bot' ? '<i class="fas fa-robot"></i>' : '<i class="fas fa-user"></i>';
        
        const messageContent = document.createElement('div');
        messageContent.className = 'message-content';
        
        const messageText = document.createElement('p');
        messageText.textContent = content;
        
        const messageTime = document.createElement('span');
        messageTime.className = 'message-time';
        messageTime.textContent = this.getCurrentTime();
        
        messageContent.appendChild(messageText);
        messageContent.appendChild(messageTime);
        
        messageDiv.appendChild(avatar);
        messageDiv.appendChild(messageContent);
        
        this.chatMessages.appendChild(messageDiv);
        this.scrollToBottom();
    }

    getCurrentTime() {
        const now = new Date();
        const hours = now.getHours().toString().padStart(2, '0');
        const minutes = now.getMinutes().toString().padStart(2, '0');
        return `${hours}:${minutes}`;
    }

    scrollToBottom() {
        this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
    }

    showLoading() {
        this.loadingSpinner.style.display = 'block';
    }

    hideLoading() {
        this.loadingSpinner.style.display = 'none';
    }

    // Method for quick action buttons
    sendQuickMessage(message) {
        this.messageInput.value = message;
        this.sendMessage();
    }
}

// Global function for quick action buttons
function sendQuickMessage(message) {
    if (window.chatbot) {
        window.chatbot.sendQuickMessage(message);
    }
}

// Global function for send button
function sendMessage() {
    if (window.chatbot) {
        window.chatbot.sendMessage();
    }
}

// Initialize chatbot when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.chatbot = new RestaurantChatbot();
    
    // Add some helpful tips
    setTimeout(() => {
        const tips = [
            "💡 Bạn có thể hỏi về: món khai vị, món chính, canh, đồ nướng, món chay, đồ uống, tráng miệng",
            "💡 Hoặc hỏi về: giá cả, địa chỉ, giờ mở cửa, đặc sản của nhà hàng",
            "💡 Sử dụng các nút nhanh bên dưới để khám phá menu dễ dàng hơn!"
        ];
        
        let tipIndex = 0;
        const showTip = () => {
            if (tipIndex < tips.length) {
                window.chatbot.addMessage(tips[tipIndex], 'bot');
                tipIndex++;
                setTimeout(showTip, 3000);
            }
        };
        
        setTimeout(showTip, 2000);
    }, 1000);
});

// Interactive features
document.addEventListener('DOMContentLoaded', () => {
    const messageInput = document.getElementById('messageInput');
    const quickButtons = document.querySelectorAll('.quick-btn');
    
    // Focus effects
    messageInput.addEventListener('focus', () => {
        messageInput.parentElement.style.transform = 'scale(1.02)';
    });
    
    messageInput.addEventListener('blur', () => {
        messageInput.parentElement.style.transform = 'scale(1)';
    });
    
    // Quick button animations
    quickButtons.forEach(button => {
        button.addEventListener('click', () => {
            button.style.transform = 'scale(0.95)';
            setTimeout(() => button.style.transform = 'scale(1)', 150);
        });
    });
});

// Keyboard shortcuts
document.addEventListener('keydown', (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
        e.preventDefault();
        document.getElementById('messageInput').focus();
    }
    
    if (e.key === 'Escape') {
        document.getElementById('messageInput').value = '';
        document.getElementById('messageInput').blur();
    }
});

// Network status
window.addEventListener('offline', () => {
    if (window.chatbot) {
        window.chatbot.addMessage('Mất kết nối mạng. Vui lòng kiểm tra kết nối và thử lại.', 'bot');
    }
});
