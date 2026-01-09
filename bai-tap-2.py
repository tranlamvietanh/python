"""
Chương trình đếm ngón tay với bài tập toán học
- Đếm chính xác số ngón tay (0-10)
- Hỗ trợ cả 2 bàn tay
- Có câu hỏi toán học tương tác
"""

import cv2
import time
import random
import hand as htm

cap = cv2.VideoCapture(0)
cap.set(3, 1280)  # Độ rộng
cap.set(4, 720)   # Độ cao

detector = htm.handDetector(detectionCon=0.7, maxHands=2)

fingerid = [4, 8, 12, 16, 20]

# Biến cho câu hỏi toán học
current_question = None
answer = 0
question_text = ""
waiting_time = 0
correct_count = 0
show_result = False
result_text = ""
result_time = 0

def generate_question():
    """Tạo câu hỏi toán học ngẫu nhiên"""
    global current_question, answer, question_text
    
    num1 = random.randint(1, 5)
    num2 = random.randint(1, 5)
    operation = random.choice(['+', '-'])
    
    if operation == '+':
        answer = num1 + num2
        question_text = f"{num1} + {num2} = ?"
    else:
        # Đảm bảo kết quả không âm
        if num1 < num2:
            num1, num2 = num2, num1
        answer = num1 - num2
        question_text = f"{num1} - {num2} = ?"
    
    current_question = (num1, num2, operation)
    return question_text

def count_fingers(lmList, handedness):
    """
    Đếm số ngón tay đang giơ lên
    Hỗ trợ cả 2 hướng: lòng bàn tay hướng ra hoặc hướng vào camera
    lmList: danh sách landmarks
    handedness: 'Left' hoặc 'Right'
    
    Giải thích landmarks MediaPipe Hand:
    0: Cổ tay
    1-4: Ngón cái (1: khớp nối cổ tay, 2: khớp giữa, 3: khớp trên, 4: đầu ngón)
    5-8: Ngón trỏ (5: khớp dưới, 6: khớp giữa, 7: khớp trên, 8: đầu ngón)
    9-12: Ngón giữa
    13-16: Ngón áp út
    17-20: Ngón út
    """
    if len(lmList) == 0:
        return 0
    
    fingers = []
    
    # ===== XỬ LÝ NGÓN CÁI =====
    # Ngón cái so sánh theo trục X (nằm ngang)
    # Khoảng cách giữa đầu ngón cái (4) và cổ tay (0)
    thumb_tip = lmList[4]  # Đầu ngón cái
    thumb_mcp = lmList[2]  # Khớp giữa ngón cái
    wrist = lmList[0]      # Cổ tay
    
    # Tính khoảng cách X từ cổ tay đến đầu ngón và đến khớp giữa
    thumb_tip_distance = abs(thumb_tip[1] - wrist[1])
    thumb_mcp_distance = abs(thumb_mcp[1] - wrist[1])
    
    # Nếu đầu ngón cái xa cổ tay hơn khớp giữa => ngón cái giơ ra
    if thumb_tip_distance > thumb_mcp_distance:
        fingers.append(1)
    else:
        fingers.append(0)
    
    # ===== XỬ LÝ 4 NGÓN CÒN LẠI =====
    # So sánh theo trục Y (chiều dọc)
    # Ngón giơ lên khi đầu ngón (tip) cao hơn khớp giữa (pip)
    # Y nhỏ hơn = cao hơn trên màn hình
    
    for id in range(1, 5):
        tip_id = fingerid[id]      # Đầu ngón: 8, 12, 16, 20
        pip_id = fingerid[id] - 2  # Khớp giữa: 6, 10, 14, 18
        
        tip_y = lmList[tip_id][2]   # Tọa độ Y của đầu ngón
        pip_y = lmList[pip_id][2]   # Tọa độ Y của khớp giữa
        
        # Ngón giơ lên nếu đầu ngón cao hơn (y nhỏ hơn) khớp giữa
        # Thêm ngưỡng để tránh nhận dạng sai khi ngón hơi cong
        if tip_y < pip_y - 5:  # Trừ 5 pixel để chắc chắn ngón thẳng
            fingers.append(1)
        else:
            fingers.append(0)
    
    return fingers.count(1)

# Tạo câu hỏi đầu tiên
generate_question()

pTime = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    frame = cv2.flip(frame, 1)  # Lật ngang để dễ nhìn
    frame = detector.findHands(frame)
    
    # Lấy thông tin của tất cả các bàn tay
    lmLists = detector.findPosition(frame, handNo=-1, draw=False)
    
    total_fingers = 0
    
    # Đếm ngón tay cho mỗi bàn tay
    if lmLists and isinstance(lmLists, list) and len(lmLists) > 0:
        # Kiểm tra nếu là dict list (nhiều bàn tay)
        if isinstance(lmLists[0], dict):
            for hand_info in lmLists:
                lmList = hand_info['lmList']
                handedness = hand_info['handedness']
                fingers_count = count_fingers(lmList, handedness)
                total_fingers += fingers_count
                
                # Hiển thị số ngón của từng tay
                if len(lmList) > 0:
                    x, y = lmList[0][1], lmList[0][2]
                    cv2.putText(frame, str(fingers_count), (x - 30, y - 30),
                              cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 0, 255), 3)
    
    # Vẽ panel hiển thị thông tin
    # Panel bên trái - Số ngón tay tổng
    cv2.rectangle(frame, (10, 10), (250, 150), (0, 200, 0), -1)
    cv2.rectangle(frame, (10, 10), (250, 150), (0, 0, 0), 3)
    cv2.putText(frame, "Tong ngon:", (20, 50),
               cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    cv2.putText(frame, str(total_fingers), (80, 120),
               cv2.FONT_HERSHEY_SIMPLEX, 2.5, (255, 255, 255), 4)
    
    # Panel câu hỏi
    cv2.rectangle(frame, (280, 10), (800, 150), (255, 150, 0), -1)
    cv2.rectangle(frame, (280, 10), (800, 150), (0, 0, 0), 3)
    cv2.putText(frame, "Cau hoi:", (300, 50),
               cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    cv2.putText(frame, question_text, (300, 110),
               cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 255, 255), 3)
    
    # Panel điểm số
    cv2.rectangle(frame, (820, 10), (1050, 150), (0, 150, 255), -1)
    cv2.rectangle(frame, (820, 10), (1050, 150), (0, 0, 0), 3)
    cv2.putText(frame, "Diem:", (840, 50),
               cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    cv2.putText(frame, str(correct_count), (900, 120),
               cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 3)
    
    # Hiển thị kết quả trả lời
    if show_result:
        current_time = time.time()
        if current_time - result_time < 2:  # Hiển thị kết quả trong 2 giây
            color = (0, 255, 0) if "DUNG" in result_text else (0, 0, 255)
            cv2.rectangle(frame, (340, 200), (940, 320), color, -1)
            cv2.rectangle(frame, (340, 200), (940, 320), (0, 0, 0), 3)
            cv2.putText(frame, result_text, (360, 275),
                       cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 4)
        else:
            show_result = False
            generate_question()  # Tạo câu hỏi mới
    else:
        # Kiểm tra câu trả lời
        if total_fingers > 0:
            current_time = time.time()
            if waiting_time == 0:
                waiting_time = current_time
            elif current_time - waiting_time > 2:  # Giữ ngón tay 2 giây để xác nhận
                if total_fingers == answer:
                    result_text = "DUNG ROI!"
                    correct_count += 1
                else:
                    result_text = f"SAI! Dap an: {answer}"
                
                show_result = True
                result_time = time.time()
                waiting_time = 0
        else:
            waiting_time = 0
    
    # Hiển thị hướng dẫn
    cv2.putText(frame, "Gio ngon tay 2s de tra loi!", (10, 680),
               cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    cv2.putText(frame, "Nhan 'Q' de thoat", (10, 710),
               cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    
    # Tính và hiển thị FPS
    cTime = time.time()
    fps = 1 / (cTime - pTime) if (cTime - pTime) > 0 else 0
    pTime = cTime
    cv2.putText(frame, f"FPS: {int(fps)}", (1100, 680),
               cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
    
    cv2.imshow("Dem Ngon Tay - Bai Tap Toan Hoc", frame)
    
    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
