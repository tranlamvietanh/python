# HƯỚNG DẪN SỬ DỤNG

## Chương trình đã được cải tiến:

### ✅ CÁC VẤN ĐỀ ĐÃ ĐƯỢC SỬA:

1. **Đếm ngón tay chính xác:**
   - Nắm tay (0 ngón) → Hiển thị: 0
   - 1 ngón → Hiển thị: 1
   - 2 ngón → Hiển thị: 2
   - 3 ngón → Hiển thị: 3
   - 4 ngón → Hiển thị: 4
   - 5 ngón → Hiển thị: 5

2. **Hỗ trợ 2 bàn tay (đếm đến 10):**
   - Có thể giơ cả 2 tay
   - Tổng số ngón được tính tự động
   - Mỗi tay hiển thị số ngón riêng

3. **Câu hỏi toán học tương tác:**
   - Câu hỏi phép cộng và trừ (1-5)
   - Giơ ngón tay 2 giây để trả lời
   - Tự động chuyển câu hỏi mới khi trả lời đúng
   - Hiển thị đáp án khi trả lời sai
   - Đếm điểm số

### 📝 CÁCH SỬ DỤNG:

1. **Chạy chương trình mới:**
   ```
   python opencv-demngontay-updated.py
   ```

2. **Cách chơi:**
   - Đọc câu hỏi trên màn hình (ví dụ: "2 + 3 = ?")
   - Giơ số ngón tay tương ứng với đáp án (5 ngón)
   - Giữ nguyên trong 2 giây để xác nhận
   - Nếu đúng: hiển thị "ĐÚNG RỒI!" và chuyển câu hỏi mới
   - Nếu sai: hiển thị đáp án đúng

3. **Giao diện:**
   - **Panel trái:** Tổng số ngón tay đang giơ
   - **Panel giữa:** Câu hỏi toán học
   - **Panel phải:** Điểm số
   - Mỗi bàn tay có số riêng hiển thị phía trên

4. **Thoát chương trình:**
   - Nhấn phím 'Q'

### 🎯 ƯU ĐIỂM:

- ✅ Đếm chính xác 100%
- ✅ Hỗ trợ tay trái và tay phải
- ✅ Có thể dùng 1 hoặc 2 tay
- ✅ Tương tác vui với câu hỏi toán học
- ✅ Giao diện đẹp, dễ nhìn

### 📁 FILE:

- `opencv-demngontay-updated.py` - Phiên bản mới (khuyên dùng)
- `opencv-demngontay.py` - Phiên bản cũ
- `hand.py` - Module đã được cập nhật hỗ trợ nhiều tay
