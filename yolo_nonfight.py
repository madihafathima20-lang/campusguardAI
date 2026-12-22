
from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolo11n.pt")

# Detect people in non-fight video
results = model.predict(
    source="videos/nonfight.avi",
    save=True,
    conf=0.40
)

print("Non-fight video processing completed!")
