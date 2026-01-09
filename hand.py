"""
Hand Module

"""

import cv2
import time
import os

# Try to use the new mediapipe.tasks API (v0.10+). If not available, fall back to a safe stub.
try:
    from mediapipe.tasks.python.vision import hand_landmarker as hl_mod
    from mediapipe.tasks.python.vision.core import image as mp_image
    from mediapipe.tasks.python.core.base_options import BaseOptions
    TASKS_AVAILABLE = True
except Exception:
    TASKS_AVAILABLE = False


MODEL_URL = 'https://storage.googleapis.com/mediapipe-assets/hand_landmarker.task'
MODEL_DIR = os.path.join(os.path.dirname(__file__), 'models')
MODEL_PATH = os.path.join(MODEL_DIR, 'hand_landmarker.task')


def _ensure_model():
    if not TASKS_AVAILABLE:
        return False, 'mediapipe.tasks not available'
    os.makedirs(MODEL_DIR, exist_ok=True)
    if os.path.exists(MODEL_PATH):
        return True, MODEL_PATH
    try:
        import urllib.request
        print(f'Downloading model to {MODEL_PATH} ...')
        urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
        return True, MODEL_PATH
    except Exception as e:
        return False, str(e)


if TASKS_AVAILABLE:
    class handDetector():
        def __init__(self, mode=False, maxHands=2, detectionCon=0.5, trackCon=0.5):
            self.mode = mode
            self.maxHands = maxHands
            self.detectionCon = detectionCon
            self.trackCon = trackCon

            ok, info = _ensure_model()
            if not ok:
                raise RuntimeError(f'Could not get hand_landmarker model: {info}')

            # Create HandLandmarker from model path
            # Use create_from_model_path for simple IMAGE mode (detect static images)
            try:
                from mediapipe.tasks.python.vision.hand_landmarker import HandLandmarkerOptions
                from mediapipe.tasks.python.vision.core.vision_task_running_mode import VisionTaskRunningMode
                
                base_options = BaseOptions(model_asset_path=info)
                options = HandLandmarkerOptions(
                    base_options=base_options,
                    running_mode=VisionTaskRunningMode.IMAGE,
                    num_hands=self.maxHands,
                    min_hand_detection_confidence=self.detectionCon
                )
                self.landmarker = hl_mod.HandLandmarker.create_from_options(options)
            except Exception as e:
                # Fallback: try simple create_from_model_path
                try:
                    self.landmarker = hl_mod.HandLandmarker.create_from_model_path(info)
                except Exception:
                    raise e

            self.mp_image = mp_image
            # Debug logging throttle (seconds)
            self._last_log_time = 0.0
            self._log_interval = 1.0

        def findHands(self, img, draw=True):
            # Convert BGR to RGB
            try:
                rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                mp_img = self.mp_image.Image(image_format=self.mp_image.ImageFormat.SRGB, data=rgb)
                # Always use detect() for IMAGE mode (no timestamp needed)
                self.result = self.landmarker.detect(mp_img)

                # Draw landmarks if requested
                if draw and getattr(self.result, 'hand_landmarks', None):
                    h, w, _ = img.shape
                    
                    for hand_idx, hand_landmarks in enumerate(self.result.hand_landmarks):
                        # Collect all landmark coordinates to compute bounding box
                        lms_pixels = []
                        for lm in hand_landmarks:
                            cx = int(lm.x * w)
                            cy = int(lm.y * h)
                            lms_pixels.append((cx, cy))
                        
                        if lms_pixels:
                            # Compute bounding box
                            xs = [p[0] for p in lms_pixels]
                            ys = [p[1] for p in lms_pixels]
                            x_min, x_max = min(xs), max(xs)
                            y_min, y_max = min(ys), max(ys)
                            
                            # Add padding to box
                            padding = 15
                            x_min = max(0, x_min - padding)
                            y_min = max(0, y_min - padding)
                            x_max = min(w, x_max + padding)
                            y_max = min(h, y_max + padding)
                            
                            # Draw bounding box (bright green rectangle)
                            cv2.rectangle(img, (x_min, y_min), (x_max, y_max), (0, 255, 0), 3)
                            
                            # Draw larger, brighter landmarks with labels
                            for id_lm, lm in enumerate(hand_landmarks):
                                cx, cy = lms_pixels[id_lm]
                                # Larger circle with bright cyan color
                                cv2.circle(img, (cx, cy), 7, (255, 255, 0), -1)
                                # Add white outline for contrast
                                cv2.circle(img, (cx, cy), 7, (255, 255, 255), 2)
                                # Draw landmark index with larger font
                                cv2.putText(img, str(id_lm), (cx + 10, cy - 8), 
                                          cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

            except Exception as e:
                # On any failure, set empty result and continue
                self.result = None
            return img

        def findPosition(self, img, handNo=-1, draw=True):
            if not getattr(self, 'result', None):
                return []

            # result.hand_landmarks is a sequence of hands; each is a sequence of Landmark objects
            hands = []
            if getattr(self.result, 'hand_landmarks', None):
                for handIdx, hand_landmarks in enumerate(self.result.hand_landmarks):
                    lmList = []
                    for id, lm in enumerate(hand_landmarks):
                        h, w, c = img.shape
                        cx, cy = int(lm.x * w), int(lm.y * h)
                        lmList.append([id, cx, cy])
                    
                    # Determine handedness if available
                    handedness = 'Right'
                    if getattr(self.result, 'handedness', None):
                        try:
                            handedness = self.result.handedness[handIdx].category_name
                        except Exception:
                            pass
                    hands.append({'lmList': lmList, 'handedness': handedness})

            return hands

else:
    class handDetector():
        def __init__(self, *args, **kwargs):
            print('Warning: mediapipe.tasks not available — hand detection disabled')

        def findHands(self, img, draw=True):
            return img

        def findPosition(self, img, handNo=-1, draw=True):
            return []


def main():
    pTime = 0
    cTime = 0
    cap = cv2.VideoCapture(1)
    detector = handDetector()
    while True:
        success, img = cap.read()
        img = detector.findHands(img)
        lmList = detector.findPosition(img)
        if len(lmList) != 0:
            print(lmList[4])

        cTime = time.time()
        fps = 1 / (cTime - pTime)
        pTime = cTime

        cv2.putText(img, str(int(fps)), (10, 70), cv2.FONT_HERSHEY_PLAIN, 3,
                    (255, 0, 255), 3)

        cv2.imshow("Image", img)
        cv2.waitKey(1)


if __name__ == "__main__":
    main()