
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import tensorflow as tf
import numpy as np
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
from PIL import Image
import os
import csv
import uuid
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

HISTORY_FIELDS = [
    "Prediction ID",
    "Image Name",
    "Prediction",
    "Confidence",
    "Date",
    "Time",
    "Actual Category",
    "Date Time"
]

model = tf.keras.models.load_model(MODEL_PATH)


def migrate_prediction_history():
    """Preserve old records and add the new history fields."""

    if not os.path.exists(HISTORY_PATH):
        return

    with open(HISTORY_PATH, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        old_records = list(reader)
        old_fields = reader.fieldnames or []

    if all(field in old_fields for field in HISTORY_FIELDS):
        return

    updated_records = []

    for record in old_records:
        date_time = record.get("Date Time", "")

        try:
            parsed_date = datetime.strptime(
                date_time, "%Y-%m-%d %H:%M:%S"
            )
            date = parsed_date.strftime("%Y-%m-%d")
            time = parsed_date.strftime("%H:%M:%S")
        except (ValueError, TypeError):
            date = record.get("Date", "")
            time = record.get("Time", "")

        updated_records.append({
            "Prediction ID": record.get("Prediction ID") or str(uuid.uuid4()),
            "Image Name": record.get("Image Name", ""),
            "Prediction": record.get("Prediction", ""),
            "Confidence": record.get("Confidence", ""),
            "Date": date,
            "Time": time,
            "Actual Category": record.get("Actual Category", ""),
            "Date Time": date_time or f"{date} {time}".strip()
        })

    with open(HISTORY_PATH, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=HISTORY_FIELDS)
        writer.writeheader()
        writer.writerows(updated_records)


migrate_prediction_history()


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
        prediction_datetime = datetime.now()

        record = {
            "Prediction ID": str(uuid.uuid4()),
            "Image Name": image_name,
            "Prediction": result,
            "Confidence": confidence,
            "Date": prediction_datetime.strftime("%Y-%m-%d"),
            "Time": prediction_datetime.strftime("%H:%M:%S"),
            "Actual Category": "",
            "Date Time": prediction_datetime.strftime("%Y-%m-%d %H:%M:%S")
        }

        file_exists = os.path.exists(HISTORY_PATH)

        with open(HISTORY_PATH, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=HISTORY_FIELDS)

            if not file_exists or os.path.getsize(HISTORY_PATH) == 0:
                writer.writeheader()

            writer.writerow(record)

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


@app.route("/analytics")
def analytics():

    records = []

    if os.path.exists(HISTORY_PATH):
        with open(HISTORY_PATH, "r", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            records = list(reader)

    valid_records = [
        row for row in records
        if row.get("Prediction", "").strip() in ["Organic", "Recyclable"]
    ]

    confidences = []

    for row in valid_records:
        try:
            value = float(row.get("Confidence", ""))
            if np.isfinite(value):
                confidences.append(value)
        except (ValueError, TypeError):
            pass

    organic = sum(
        1 for row in valid_records
        if row.get("Prediction", "").strip() == "Organic"
    )

    recyclable = sum(
        1 for row in valid_records
        if row.get("Prediction", "").strip() == "Recyclable"
    )

    daily_counts = {}

    for row in valid_records:
        date = row.get("Date", "").strip()

        if date:
            daily_counts[date] = daily_counts.get(date, 0) + 1

    return jsonify({
        "total_predictions": len(valid_records),
        "organic": organic,
        "recyclable": recyclable,
        "average_confidence": round(
            sum(confidences) / len(confidences), 2
        ) if confidences else 0,
        "highest_confidence": max(confidences) if confidences else 0,
        "lowest_confidence": min(confidences) if confidences else 0,
        "daily_predictions": dict(sorted(daily_counts.items()))
    })


@app.route("/export-csv")
def export_csv():

    if not os.path.exists(HISTORY_PATH):
        return jsonify({"error": "Prediction history not found"}), 404

    return send_file(
        HISTORY_PATH,
        mimetype="text/csv",
        as_attachment=True,
        download_name="waste_prediction_history.csv"
    )


if __name__ == "__main__":
    app.run(debug=True)
