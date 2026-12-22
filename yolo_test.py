
from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolo11n.pt")

# Detect objects in an image
results = model.predict(
    source="https://ultralytics.com/images/bus.jpg",
    save=True
)

print("Detection completed!")
