from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd

app = Flask(__name__)
CORS(app)

# Load model and video links
encoders = joblib.load("../model/encoders.pkl")
model = joblib.load("../model/fertilizer_model.pkl")
fertilizer_links = joblib.load("../model/fertilizer_links.pkl")

@app.route("/")
def home():
    return "Fertilizer Recommendation API is running"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    data["Soil_color"] = data["Soil_color"].strip()

    data["District_Name"] = encoders["District_Name"].transform([data["District_Name"]])[0]
    data["Soil_color"] = encoders["Soil_color"].transform([data["Soil_color"]])[0]
    data["Crop"] = encoders["Crop"].transform([data["Crop"]])[0]

    input_data = {
        "District_Name": data["District_Name"],
        "Soil_color": data["Soil_color"],
        "Nitrogen": data["Nitrogen"],
        "Phosphorus": data["Phosphorus"],
        "Potassium": data["Potassium"],
        "pH": data["pH"],
        "Rainfall": data["Rainfall"],
        "Temperature": data["Temperature"],
        "Crop": data["Crop"]
    }

    input_df = pd.DataFrame([input_data])

    fertilizer = model.predict(input_df)[0]
    video = fertilizer_links.get(fertilizer, "No video available")

    return jsonify({
        "fertilizer": fertilizer,
        "video_link": video
    })

if __name__ == "__main__":
    app.run(debug=True)
