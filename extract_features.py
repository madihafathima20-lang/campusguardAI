
import cv2
import numpy as np

def extract_features(video_path):

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        return None

    previous_gray = None
    features = []

    frame_number = 0

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        frame_number += 1

        if frame_number % 5 != 0:
            continue

        frame = cv2.resize(frame, (96, 72))
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        if previous_gray is not None:

            flow = cv2.calcOpticalFlowFarneback(
                previous_gray, gray, None,
                0.5, 3, 15, 3, 5, 1.2, 0
            )

            magnitude, angle = cv2.cartToPolar(
                flow[..., 0], flow[..., 1]
            )

            features.append([
                np.mean(magnitude),
                np.std(magnitude),
                np.max(magnitude),
                np.mean(angle),
                np.std(angle),
                np.mean(magnitude > 2)
            ])

        previous_gray = gray

    cap.release()

    if not features:
        return None

    return np.mean(features, axis=0)
