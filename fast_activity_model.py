
import os
import cv2
import numpy as np
import torch
import joblib

from PIL import Image
from torchvision.models import mobilenet_v3_small, MobileNet_V3_Small_Weights
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

# Settings
torch.set_num_threads(2)

device = torch.device("cpu")

DATASET_PATH = os.path.join(
    "archive",
    "Violence Fight Detection dataset",
    "RWF-2000"
)

FRAMES_PER_VIDEO = 4

print("Using device:", device)

# Load pretrained MobileNetV3
print("Loading MobileNetV3 model...")

weights = MobileNet_V3_Small_Weights.DEFAULT

model = mobilenet_v3_small(weights=weights)

model.classifier = torch.nn.Identity()

model = model.to(device)
model.eval()

transform = weights.transforms()


# Extract features from one video
def extract_video_features(video_path):

    cap = cv2.VideoCapture(video_path)

    total_frames = int(
        cap.get(cv2.CAP_PROP_FRAME_COUNT)
    )

    frames = []

    if total_frames > 0:

        positions = np.linspace(
            0,
            total_frames - 1,
            FRAMES_PER_VIDEO,
            dtype=int
        )

        for position in positions:

            cap.set(
                cv2.CAP_PROP_POS_FRAMES,
                int(position)
            )

            ret, frame = cap.read()

            if ret:

                frame = cv2.cvtColor(
                    frame,
                    cv2.COLOR_BGR2RGB
                )

                frames.append(frame)

    cap.release()

    if len(frames) == 0:
        return None

    features = []

    for frame in frames:

        # Convert NumPy image to PIL image
        image = Image.fromarray(frame)

        image = transform(image)

        image = image.unsqueeze(0).to(device)

        with torch.no_grad():

            output = model(image)

        features.append(
            output.squeeze().cpu().numpy()
        )

    return np.mean(features, axis=0)


# Load dataset
def load_dataset(folder):

    X = []
    y = []

    for label, category in enumerate(
        ["NonFight", "Fight"]
    ):

        category_path = os.path.join(
            folder,
            category
        )

        files = sorted(os.listdir(category_path))

        print("\nProcessing:", category)

        processed = 0

        for filename in files:

            if not filename.lower().endswith(
                (".avi", ".mp4")
            ):
                continue

            video_path = os.path.join(
                category_path,
                filename
            )

            features = extract_video_features(
                video_path
            )

            if features is not None:

                X.append(features)
                y.append(label)

            processed += 1

            if processed % 50 == 0:

                print(
                    "Processed:",
                    processed,
                    "videos"
                )

    return np.array(X), np.array(y)


# Training feature extraction
print("\nExtracting training features...")

X_train, y_train = load_dataset(
    os.path.join(DATASET_PATH, "train")
)

print("\nTraining samples:", len(X_train))


# Validation feature extraction
print("\nExtracting validation features...")

X_val, y_val = load_dataset(
    os.path.join(DATASET_PATH, "val")
)

print("\nValidation samples:", len(X_val))


# Train SVM
print("\nTraining SVM classifier...")

classifier = make_pipeline(
    StandardScaler(),
    SVC(
        kernel="rbf",
        class_weight="balanced"
    )
)

classifier.fit(
    X_train,
    y_train
)


# Evaluate model
predictions = classifier.predict(X_val)

accuracy = accuracy_score(
    y_val,
    predictions
)

print(
    "\nValidation Accuracy:",
    round(accuracy * 100, 2),
    "%"
)

print("\nClassification Report:")

print(
    classification_report(
        y_val,
        predictions,
        labels=[0, 1],
        target_names=["NonFight", "Fight"],
        zero_division=0
    )
)


# Save extracted features
np.savez(
    "activity_features.npz",
    X_train=X_train,
    y_train=y_train,
    X_val=X_val,
    y_val=y_val
)


# Save classifier
joblib.dump(
    classifier,
    "fast_activity_model.pkl"
)

print("\nFast activity recognition model saved successfully!")
