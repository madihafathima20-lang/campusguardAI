# campusguardAI
AI-Based Campus Security and Surveillance System
# CampusGuard AI

## Intelligent Campus Security and Surveillance System

**Developed by:** Noor Fathima  
**Register Number:** 25MCA137  
**Course:** MCA – Artificial Intelligence and Machine Learning

## 1. Project Overview

CampusGuard AI is an AI-powered web application designed to improve campus security by identifying potential fights and physical violence in uploaded surveillance videos.

The system uses deep learning and machine learning techniques to classify videos as Fight or Non-Fight. When a potential fight is detected, security notifications are generated for authorised staff members.

## 2. Objectives

- Automatically identify potential fights in surveillance videos.
- Reduce manual surveillance monitoring effort.
- Provide secure access to authorised staff.
- Generate security alerts and incident reports.
- Support human verification of AI predictions.

## 3. Implemented Features

- CampusGuard AI homepage.
- Staff access request and registration.
- Administrator login.
- Staff approval and rejection.
- Authorised staff login.
- Staff dashboard.
- Surveillance video upload.
- AI-based Fight/Non-Fight classification.
- Camera, building and floor identification.
- Security alerts and notifications.
- Human verification of incidents.
- Uploaded video review.
- Incident history.
- CSV report generation.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| HTML and CSS | User interface |
| SQLite | Database management |
| OpenCV | Video processing and frame extraction |
| PyTorch | Deep learning framework |
| MobileNetV3-Small | Feature extraction |
| Support Vector Machine | Binary classification |
| Scikit-learn | Machine learning |
| Joblib | Trained classifier storage |
| NumPy | Numerical operations |

## 5. AI Model Implementation

The implemented classification model combines MobileNetV3-Small and Support Vector Machine (SVM).

### MobileNetV3-Small

MobileNetV3-Small is a lightweight Convolutional Neural Network used to extract meaningful visual features from video frames. It provides efficient feature extraction suitable for CPU-based systems.

### Support Vector Machine (SVM)

SVM is a supervised machine learning algorithm used to classify the extracted features into two categories:

- Fight
- Non-Fight

### Model Workflow

1. The staff member uploads a surveillance video.
2. OpenCV reads the uploaded video.
3. Four frames are sampled from the video.
4. MobileNetV3-Small extracts visual features.
5. The extracted features are averaged.
6. The combined feature vector is passed to the trained SVM classifier.
7. The classifier predicts Fight or Non-Fight.
8. The result is stored in the database.
9. If a fight is detected, security notifications are generated.
10. Authorised staff review and verify the incident.

## 6. Dataset

The project uses the RWF-2000 violence detection dataset.

| Category | Training | Validation | Total |
|---|---:|---:|---:|
| Fight | 800 | 200 | 1000 |
| Non-Fight | 800 | 200 | 1000 |
| Total | 1600 | 400 | 2000 |

The dataset contains surveillance video clips representing violent and non-violent activities.

## 7. Model Performance

**Validation Accuracy: 73.75%**

| Class | Precision | Recall | F1-Score |
|---|---:|---:|---:|
| Fight | 81% | 61% | 70% |
| Non-Fight | 69% | 86% | 77% |

The model provides automated incident classification. Human verification is included to address false positives and incorrect predictions.

## 8. System Architecture

Surveillance Video Upload  
↓  
OpenCV Video Processing  
↓  
Frame Extraction  
↓  
MobileNetV3-Small Feature Extraction  
↓  
SVM Classification  
↓  
Fight / Non-Fight Prediction  
↓  
Database Storage  
↓  
Security Notifications  
↓  
Human Verification  
↓  
Incident Report Generation

## 9. Main Implementation Files

| File | Description |
|---|---|
| predict_activity.py | AI video classification implementation |
| fast_activity_model.pkl | Trained SVM classifier |
| campusguard/manage.py | Django application management |
| campusguard/core/views.py | Application logic and AI integration |
| campusguard/core/models.py | Database models |
| campusguard/core/forms.py | Staff registration and video upload forms |
| campusguard/core/admin.py | Administrator and staff approval management |
| campusguard/core/urls.py | Application URL routing |
| campusguard/core/templates/core/ | Application HTML templates |
| campusguard/config/settings.py | Django configuration |

## 10. Installation and Execution

### Prerequisites

- Python 3.12
- Python virtual environment
- Required Python libraries

### Create a Virtual Environment

```powershell
python -m venv venv
```

### Activate the Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Install Dependencies

```powershell
pip install -r requirements.txt
```

### Apply Database Migrations

```powershell
python .\campusguard\manage.py migrate
```

### Create Administrator Account

```powershell
python .\campusguard\manage.py createsuperuser
```

### Start the Django Server

```powershell
python .\campusguard\manage.py runserver
```

### Open the Application

http://127.0.0.1:8000/

## 11. Application Modules

### Administrator Module

- Administrator authentication.
- Staff access approval and rejection.
- Incident management.
- Notification management.

### Staff Module

- Staff access request.
- Secure login.
- Surveillance video upload.
- AI prediction results.
- Security notifications.
- Human verification.
- Incident report download.

## 12. Limitations

- The current system analyses uploaded surveillance videos.
- Live CCTV integration is not implemented.
- Model predictions may be affected by lighting, camera angles and video quality.
- Sampling a limited number of frames may miss some fight activities.
- AI predictions require human verification.

## 13. Future Enhancements

- Real-time CCTV integration.
- Improved fight detection accuracy.
- Person detection and tracking.
- Pose-based activity recognition.
- Advanced temporal video classification.
- Email and mobile security notifications.
- Multiple camera monitoring.
- Cloud deployment.

## 14. Conclusion

CampusGuard AI demonstrates the integration of artificial intelligence, machine learning and web development for campus security. The system assists authorised staff in identifying potential fights, reviewing incidents and generating security reports through a centralised web application.

---

**Academic Major Project – MCA (AI & ML)**
