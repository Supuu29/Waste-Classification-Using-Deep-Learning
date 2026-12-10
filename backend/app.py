
from flask import Flask, request, jsonify
from flask_cors import CORS
import tensorflow as tf
import numpy as np
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
from PIL import Image
import os
import csv
from datetime import datetime

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR, "models", "waste_mobilenetv2_model.keras"
)

HISTORY_PATH = os.path.join(
    BASE_DIR, "outputs", "prediction_history.csv"
)

os.makedirs(os.path.dirname(HISTORY_PATH), exist_ok=True)

model = tf.keras.models.load_model(MODEL_PATH)


@app.route("/")
def home():
    return "Waste Classification API is Running!"


@app.route("/health")
def health():
    return jsonify({
        "status": "success",
        "model": "MobileNetV2 loaded"
    })


@app.route("/predict", methods=["POST"])
def predict():

    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    try:
        uploaded_file = request.files["image"]
        image_name = uploaded_file.filename

        image = Image.open(uploaded_file).convert("RGB")
        image = image.resize((224, 224))

        image_array = np.array(image, dtype=np.float32)
        image_array = preprocess_input(image_array)
        image_array = np.expand_dims(image_array, axis=0)

        score = float(model.predict(image_array, verbose=0)[0][0])

        if score >= 0.5:
            result = "Recyclable"
            confidence = score * 100
        else:
            result = "Organic"
            confidence = (1 - score) * 100

        confidence = round(confidence, 2)

        file_exists = os.path.exists(HISTORY_PATH)

        with open(HISTORY_PATH, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "Image Name",
                    "Prediction",
                    "Confidence",
                    "Date Time"
                ])

            writer.writerow([
                image_name,
                result,
                confidence,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ])

        return jsonify({
            "prediction": result,
            "confidence": confidence
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/history")
def history():

    records = []

    if os.path.exists(HISTORY_PATH):
        with open(HISTORY_PATH, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            records = list(reader)

    return jsonify({
        "total_predictions": len(records),
        "history": records
    })


if __name__ == "__main__":
    app.run(debug=True)
