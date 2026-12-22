
from ultralytics import YOLO
import cv2

# Load YOLO pose model
print("Loading YOLO Pose Model...")
model = YOLO("yolo11n-pose.pt")

# Get video path
video_path = input("Enter video path: ")

# Open video
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Cannot open video.")

else:
    print("Pose detection started...")

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        # Detect human body keypoints
        results = model(frame)

        # Draw skeleton and keypoints
        annotated_frame = results[0].plot()

        # Display video
        cv2.imshow(
            "CampusGuard AI - Pose Detection",
            annotated_frame
        )

        # Press Q to stop
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

    print("Pose detection completed.")
