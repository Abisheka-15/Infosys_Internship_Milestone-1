import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

class HandDetector:
    def __init__(self):
        self.hands = mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

    def detect_hands(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb)

        hand_status = "No Hand"

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS
                )

                lm = hand_landmarks.landmark

                fingers = []

                # Index, Middle, Ring, Pinky
                fingers.append(lm[8].y < lm[6].y)
                fingers.append(lm[12].y < lm[10].y)
                fingers.append(lm[16].y < lm[14].y)
                fingers.append(lm[20].y < lm[18].y)

                if fingers.count(True) >= 3:
                    hand_status = "OPEN"
                else:
                    hand_status = "CLOSED"

        return frame, hand_status
