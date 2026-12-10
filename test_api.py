import requests

url = "http://127.0.0.1:5000/predict"

image_path = "data/raw/extracted/DATASET/TEST/R/R_10000.jpg"

with open(image_path, "rb") as image:
    response = requests.post(
        url,
        files={"image": image}
    )

print("Status Code:", response.status_code)
print("API Response:", response.json())