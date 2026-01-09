import cv2
import hand as htm

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

detector = htm.handDetector(detectionCon=0.3, maxHands=2)

print("Testing 2-hand detection. Raise both hands in front of camera...")
print("Press Q to exit\n")

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    frame = cv2.flip(frame, 1)
    frame = detector.findHands(frame)
    
    hands = detector.findPosition(frame, handNo=-1, draw=False)
    
    print(f"Hands detected: {len(hands)}")
    if len(hands) > 0:
        for i, hand in enumerate(hands):
            print(f"  Hand {i}: {hand['handedness']} - {len(hand['lmList'])} landmarks")
    
    # Draw number on screen
    cv2.putText(frame, f"Hands: {len(hands)}", (50, 100), 
                cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 3)
    
    cv2.imshow("2-Hand Test", frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
