import joblib
import pandas as pd

# 1. Load trained model and fertilizer links
model = joblib.load("../model/fertilizer_model.pkl")
fertilizer_links = joblib.load("../model/fertilizer_links.pkl")

print("Model and fertilizer links loaded")

# 2. Sample input (TAKEN FROM DATASET FORMAT)
# IMPORTANT: These values must be NUMERIC (already encoded style)

sample_input = {
    "District_Name": 0,
    "Soil_color": 0,
    "Nitrogen": 90,
    "Phosphorus": 40,
    "Potassium": 40,
    "pH": 6.5,
    "Rainfall": 200,
    "Temperature": 30,
    "Crop": 0
}

input_df = pd.DataFrame([sample_input])

# 3. Predict fertilizer
predicted_fertilizer = model.predict(input_df)[0]

# 4. Get related video link
video_link = fertilizer_links.get(predicted_fertilizer, "No video available")

# 5. Output
print("\n--- Fertilizer Recommendation ---")
print("Recommended Fertilizer:", predicted_fertilizer)
print("Usage Video:", video_link)
