
import os
import numpy as np
import joblib

from extract_features import extract_features
from sklearn.svm import SVC
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report

BASE = r"archive\Violence Fight Detection dataset\RWF-2000"

def load_videos(folder, label):
    X = []
    y = []

    files = [
        f for f in os.listdir(folder)
        if f.lower().endswith((".avi", ".mp4"))
    ]

    for i, filename in enumerate(files, 1):
        path = os.path.join(folder, filename)
        features = extract_features(path)

        if features is not None:
            X.append(features)
            y.append(label)

        if i % 100 == 0:
            print(f"Processed {i}/{len(files)} videos")

    print(f"Loaded {len(X)} videos from {folder}")
    return X, y


print("Loading training videos...")

X1, y1 = load_videos(os.path.join(BASE, "train", "Fight"), 1)
X2, y2 = load_videos(os.path.join(BASE, "train", "NonFight"), 0)

X_train = np.array(X1 + X2)
y_train = np.array(y1 + y2)

print("Training scaled SVM model...")

model = make_pipeline(
    StandardScaler(),
    SVC(kernel="rbf", class_weight="balanced")
)

model.fit(X_train, y_train)

print("Loading validation videos...")

X3, y3 = load_videos(os.path.join(BASE, "val", "Fight"), 1)
X4, y4 = load_videos(os.path.join(BASE, "val", "NonFight"), 0)

X_val = np.array(X3 + X4)
y_val = np.array(y3 + y4)

predictions = model.predict(X_val)

print("\nValidation Accuracy:",
      accuracy_score(y_val, predictions))

print("\nClassification Report:")
print(classification_report(
    y_val,
    predictions,
    target_names=["NonFight", "Fight"]
))

joblib.dump(model, "fight_detection_model_scaled.pkl")

print("\nImproved model saved successfully!")
