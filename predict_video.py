
import cv2
import joblib

from extract_features import extract_features

# Load the improved scaled SVM model
model = joblib.load("fight_detection_model_scaled.pkl")

print("CampusGuard AI - Fight Detection")

# Get video path
video_path = input("Enter video path: ")

# Extract motion features
features = extract_features(video_path)

if features is None:
    print("Error: Could not read video.")

else:
    print("\nExtracted features:", features)

    # Predict video activity
    prediction = model.predict([features])[0]

    # Display decision score
    score = model.decision_function([features])

    print("Decision score:", score)
    print("Prediction:", prediction)

    if prediction == 1:
        print("\nRESULT: FIGHT DETECTED")
    else:
        print("\nRESULT: NON-FIGHT")

print("\nVideo analysis completed.")
