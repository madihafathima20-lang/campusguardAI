
from pathlib import Path
import cv2
import torch
import numpy as np
import joblib

from PIL import Image
from torchvision.models import mobilenet_v3_small, MobileNet_V3_Small_Weights


# Configuration
torch.set_num_threads(2)

device = torch.device("cpu")
FRAMES_PER_VIDEO = 4

print("Loading CampusGuard AI model...")

# Load trained SVM classifier
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "fast_activity_model.pkl"

classifier = joblib.load(MODEL_PATH)

# Load pretrained MobileNetV3 feature extractor
weights = MobileNet_V3_Small_Weights.DEFAULT

model = mobilenet_v3_small(weights=weights)
model.classifier = torch.nn.Identity()

model = model.to(device)
model.eval()

transform = weights.transforms()


# Extract features from video
def extract_video_features(video_path):

    cap = cv2.VideoCapture(str(video_path))

    if not cap.isOpened():
        print("Error: Cannot open video.")
        return None

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    if total_frames <= 0:
        cap.release()
        print("Error: No readable frames.")
        return None

    positions = np.linspace(
        0,
        total_frames - 1,
        FRAMES_PER_VIDEO,
        dtype=int
    )

    # Debug information
    print("\n--- VIDEO DEBUG INFORMATION ---")
    print("Video:", video_path)
    print("Total frames:", total_frames)
    print("Sampled frame positions:", positions)

    features = []

    for position in positions:

        cap.set(cv2.CAP_PROP_POS_FRAMES, int(position))

        ret, frame = cap.read()

        if ret:

            frame = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2RGB
            )

            image = Image.fromarray(frame)
            image = transform(image)
            image = image.unsqueeze(0).to(device)

            with torch.no_grad():
                output = model(image)

            features.append(
                output.squeeze().cpu().numpy()
            )

    cap.release()

    if len(features) == 0:
        print("Error: Could not extract frames.")
        return None

    print("Successfully extracted frames:", len(features))

    return np.mean(features, axis=0).reshape(1, -1)


# Main prediction function for Django
def predict_activity(video_path):

    features = extract_video_features(video_path)

    if features is None:
        return None, None

    prediction = classifier.predict(features)[0]

    decision_score = classifier.decision_function(features)[0]

    if prediction == 1:
        result = "FIGHT DETECTED"
    else:
        result = "NON-FIGHT DETECTED"

    return result, float(decision_score)


# Allow standalone testing
if __name__ == "__main__":

    print("\nCampusGuard AI - Fight Detection")

    video_path = input("Enter video path: ").strip().strip('"')

    result, score = predict_activity(video_path)

    if result is not None:

        print("\nPrediction Results:")
        print("Decision score:", round(score, 4))
        print(result)
        print("\nAnalysis completed.")

    else:
        print("Video analysis failed.")
