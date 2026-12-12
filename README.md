# ♻️ Waste Classification Using Deep Learning

An end-to-end Deep Learning and Data Analytics project that classifies waste images into **Organic** and **Recyclable** categories using CNN and MobileNetV2 models.

The project combines image classification, dataset exploration, data preprocessing, model performance evaluation, prediction history tracking, and an interactive analytics dashboard in one web application.

## 🚀 Live Demo

- **Frontend:** https://waste-classification-frontend.onrender.com/
- **Backend:** https://waste-classification-api-mx2i.onrender.com/
- **GitHub Repository:** https://github.com/Supuu29/Waste-Classification-Using-Deep-Learning

## 📌 Project Overview

Waste management and proper waste segregation are important for environmental sustainability.

This project uses Deep Learning and Computer Vision to automate waste classification through image uploads.

Users can upload an image of waste and receive:
- Predicted waste category.
- Prediction confidence score.
- Prediction history.
- Analytics and visual insights through an interactive dashboard.

The project also includes a complete data analysis workflow to understand dataset quality, image distribution, preprocessing, and model performance.

## ✨ Key Features

### 1. Waste Image Classification
- Upload waste images through a web interface.
- Classify images into Organic and Recyclable categories.
- Display prediction results and confidence scores.
- Image preview and file validation.
- Maximum image upload size: 5 MB.

### 2. Dataset Exploration and Analysis
- Dataset size and class distribution analysis.
- Training and testing dataset comparison.
- Image dimensions and image format analysis.
- Corrupted image detection.
- Duplicate image identification.
- Data quality assessment.

### 3. Data Preprocessing
- Image resizing to 224 × 224 pixels.
- RGB image conversion.
- Pixel normalization.
- MobileNetV2 preprocessing.
- Duplicate image analysis.

### 4. Deep Learning Model Comparison

Two Deep Learning models were evaluated:

| Model | Test Accuracy |
|---|---:|
| Custom CNN | 79.55% |
| MobileNetV2 | 90.65% |

MobileNetV2 achieved higher test accuracy and was selected for the deployed prediction application.

### 5. Prediction History
- Automatically stores prediction records.
- Tracks image name, predicted category, confidence, date, and time.
- Displays previous predictions in a table.
- Supports CSV export.

### 6. Interactive Data Analytics Dashboard

The project includes an interactive analytics dashboard built using React and Plotly.

**Dashboard KPIs:**
- Total Predictions
- Organic Predictions
- Recyclable Predictions
- Average Confidence
- Highest Confidence
- Lowest Confidence

**Visualizations:**
- Organic vs Recyclable prediction distribution.
- Daily prediction trend.
- Prediction activity analysis.

The dashboard retrieves analytics data from the Flask backend.

## 📊 Dataset Information

The project uses a waste classification image dataset containing two categories:

- Organic (O)
- Recyclable (R)

| Dataset | Organic | Recyclable | Total |
|---|---:|---:|---:|
| Training | 12,565 | 9,999 | 22,564 |
| Testing | 1,401 | 1,112 | 2,513 |
| **Total** | **13,966** | **11,111** | **25,077** |

### Dataset Quality Analysis

The dataset exploration identified:

- 25,077 total images.
- 25,077 valid images.
- 0 corrupted images.
- 326 duplicate images identified through image hashing.
- 836 different image dimensions.
- 285 duplicate groups identified across training and testing splits.

Duplicate records were analyzed and reported; the original dataset images were not deleted.

## 🧠 Model Performance

The project compares a Custom Convolutional Neural Network (CNN) with MobileNetV2 transfer learning.

| Evaluation Metric | Custom CNN | MobileNetV2 |
|---|---:|---:|
| Test Accuracy | 79.55% | 90.65% |
| Test Loss | 0.4742 | 0.2193 |

MobileNetV2 achieved better test performance in the recorded evaluation and is used for live image classification.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python, JavaScript |
| Deep Learning | TensorFlow, CNN, MobileNetV2 |
| Data Analysis | NumPy, Pandas |
| Data Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn |
| Image Processing | Pillow |
| Backend | Flask, Flask-CORS |
| Frontend | React.js, CSS |
| HTTP Requests | Axios |
| Deployment | Render |
| Version Control | Git, GitHub |
| Development Environment | Jupyter Notebook, VS Code |

## 📁 Project Structure

```text
Waste-Classification-Using-Deep-Learning/
│
├── backend/
│   └── app.py
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── Analytics.jsx
│   │   └── api.js
│   ├── package.json
│   └── package-lock.json
│
├── data/
│   └── raw/
│       └── extracted/
│           └── DATASET/
│
├── models/
│   ├── waste_cnn_model.keras
│   └── waste_mobilenetv2_model.keras
│
├── notebooks/
│   └── 01_dataset_exploration.ipynb
│
├── outputs/
│   ├── prediction_history.csv
│   ├── model_comparison.csv
│   └── train_test_duplicates.csv
│
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Supuu29/Waste-Classification-Using-Deep-Learning.git
```

### 2. Navigate to Project Folder

```bash
cd Waste-Classification-Using-Deep-Learning
```

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run Backend

From the project root directory:

```bash
python backend/app.py
```

Backend runs at:

```text
http://127.0.0.1:5000
```

### 6. Run Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Configure `frontend/src/api.js` to use the local backend URL:

```javascript
baseURL: "http://127.0.0.1:5000"
```

Open the local frontend URL displayed by Vite.

**Note:** The trained model files and dataset must be available in their expected project directories.

## 🔗 Backend API Endpoints

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Backend status |
| `/health` | GET | Model health check |
| `/predict` | POST | Predict waste category |
| `/history` | GET | Retrieve prediction history |
| `/analytics` | GET | Retrieve analytics data |
| `/export-csv` | GET | Download prediction history |

## ☁️ Deployment

The application is deployed using Render.

- React frontend is deployed as a Static Site.
- Flask backend is deployed as a Web Service.
- The backend loads the trained MobileNetV2 model for image prediction.
- The frontend communicates with the backend for predictions, history, and analytics.

## 🎯 Project Objectives

- Apply Deep Learning to real-world waste classification.
- Explore and analyze image datasets.
- Perform image preprocessing and data quality analysis.
- Compare CNN and transfer learning models.
- Build an interactive data analytics dashboard.
- Integrate Machine Learning, Data Analytics, and Web Development.
- Deploy a complete working application.

## 🔮 Future Enhancements

- Add more waste categories.
- Improve prediction performance.
- Add advanced prediction analytics.
- Integrate Power BI reporting.
- Explore real-time waste classification.

## 👩‍💻 Author

**Supriya Ashok Mahajan**

GitHub: https://github.com/Supuu29

LinkedIn: https://linkedin.com/in/mahajansupriya07

---

⭐ If you find this project interesting, consider giving the repository a star!
