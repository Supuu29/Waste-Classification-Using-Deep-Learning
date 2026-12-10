# Waste Classification Using Deep Learning

## Project Overview
Waste Classification Using Deep Learning is an AI-powered web application that classifies waste images into two categories: Organic and Recyclable. It uses deep learning and image classification to support waste segregation.

## Objectives
- Automatically classify waste images.
- Identify Organic and Recyclable waste.
- Display prediction results and confidence scores.
- Maintain a history of previous predictions.

## Technologies Used
- Python
- TensorFlow and Keras
- CNN (Convolutional Neural Network)
- MobileNetV2 Transfer Learning
- Flask REST API
- React.js, JavaScript and CSS
- NumPy and Pillow
- CSV for prediction history

## Deep Learning Models
Two models were developed and evaluated:

| Model | Test Accuracy |
|---|---:|
| CNN | 79.55% |
| MobileNetV2 | 90.65% |

MobileNetV2 was selected as the final model.

## How It Works
1. User uploads a waste image through the React frontend.
2. Flask backend receives the image.
3. Image is resized to 224 × 224 pixels and preprocessed.
4. MobileNetV2 predicts the waste category.
5. The application displays the prediction and confidence score.
6. Prediction details are stored in a CSV file.
7. Users can view previous predictions in Prediction History.

## Project Structure
```text
Waste-Classification-Using-Deep-Learning/
│
├── backend/
├── frontend/
├── data/
├── models/
├── notebooks/
├── outputs/
├── test_api.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Waste-Classification-Using-Deep-Learning
```

### 2. Create Virtual Environment
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 4. Start Flask Backend
```bash
python backend/app.py
```

Backend URL: `http://127.0.0.1:5000`

### 5. Start React Frontend

Open another terminal:
```bash
cd frontend
npm install
npm run dev
```

Open the frontend URL shown in the terminal, usually `http://localhost:5173`.

## Dataset
The project uses the Waste Classification Data dataset from Kaggle.

Dataset: https://www.kaggle.com/datasets/techsash/waste-classification-data

Place the extracted dataset inside the `data/raw/extracted/DATASET/` directory with TRAIN and TEST folders.

## Key Features
- Waste image upload
- Organic and Recyclable classification
- MobileNetV2-based prediction
- Confidence score display
- Prediction history tracking
- React and Flask integration

## Model Performance
MobileNetV2 achieved 90.65% test accuracy on the selected test dataset.

## Future Improvements
- Add more waste categories.
- Improve model performance.
- Deploy the application online.
- Add database-based prediction history.

## Project Note
This project classifies images into two dataset categories: Organic and Recyclable. It does not identify every individual material type.