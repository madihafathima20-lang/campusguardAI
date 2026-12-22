
from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolo11n.pt")

# Detect objects in fight video
results = model.predict(
    source="videos/fight.mp4",
    save=True,
    conf=0.40
    
)

print("Fight video processing completed!")
