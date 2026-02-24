import cv2
import numpy as np
import mediapipe as mp
import math
import time

mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

def angle_between(v1, v2):
    dot = np.dot(v1, v2)
    mag1 = np.linalg.norm(v1)
    mag2 = np.linalg.norm(v2)
    if mag1 * mag2 == 0:
        return 0
    cos = np.clip(dot / (mag1 * mag2), -1.0, 1.0)
    return int(np.degrees(np.arccos(cos)))

cap = cv2.VideoCapture(0)
prev_time = time.time()

with mp_pose.Pose(
    static_image_mode=False,
    model_complexity=0,  # 0 = lite (fastest)
    enable_segmentation=False,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5,
) as pose:

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        h, w, _ = frame.shape
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = pose.process(rgb)

        if results.pose_landmarks:
            lm = results.pose_landmarks.landmark

            # Mediapipe landmark indices
            L_SHOULDER = 11
            L_WRIST    = 15
            R_SHOULDER = 12
            R_WRIST    = 16

            ls = np.array([lm[L_SHOULDER].x * w, lm[L_SHOULDER].y * h])
            lw = np.array([lm[L_WRIST].x * w,    lm[L_WRIST].y * h])
            rs = np.array([lm[R_SHOULDER].x * w, lm[R_SHOULDER].y * h])
            rw = np.array([lm[R_WRIST].x * w,    lm[R_WRIST].y * h])

            vL = lw - ls
            vR = rw - rs

            angle = angle_between(vL, vR)

            cv2.putText(frame, f"Arm Angle: {angle} deg",
                        (30, 50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1.2, (0,255,0), 3)

            mp_drawing.draw_landmarks(
                frame,
                results.pose_landmarks,
                mp_pose.POSE_CONNECTIONS
            )

        curr_time = time.time()
        fps = int(1 / (curr_time - prev_time))
        prev_time = curr_time

        cv2.putText(frame, f"FPS: {fps}",
                    (30, 90),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, (255,255,0), 2)

        cv2.imshow("Arm Angle Tracker", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()