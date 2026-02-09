## 🌾 Smart Fertilizer Recommendation System

```
📌 Project Overview

The Smart Fertilizer Recommendation System is a machine learning–based web application designed to assist farmers in selecting the most suitable fertilizer based on soil properties, crop type, and environmental conditions.
The system provides fertilizer recommendations along with a usage guidance video to improve crop yield and promote efficient fertilizer usage.
```

## 🎯 Objectives

- To analyze soil and environmental parameters 

- To recommend the most appropriate fertilizer for a given crop

- To provide farmer-friendly guidance through a web dashboard

- To demonstrate the practical application of machine learning in agriculture

## 🧠 Technologies Used

    🔹 Programming & Tools

            - Python

            - HTML, CSS, JavaScript

            - Flask (Backend API)

            - Pandas, NumPy

            - Scikit-learn

            - Joblib

    🔹 Machine Learning

            - Classification model (Decision Tree–based)

            - Label Encoding for categorical data

            - Accuracy achieved: ~97%

## 📊 Input Parameters

    The system takes the following inputs:

        - District Name

        - Soil Color

        - Crop Name

        - Nitrogen (N)

        - Phosphorus (P)

        - Potassium (K)

        - Soil pH

        - Rainfall (mm)

        - Temperature (°C)

All categorical inputs are provided using dropdown menus to ensure data consistency and user-friendliness.

## 📤 Output

Recommended Fertilizer

YouTube video link explainingfertilizer usage and application method

## 🏗️ Project Architecture

Project Structure:

1. backend
   - app.py (Flask backend)

2. model
   - train_model.py (model training)
   - fertilizer_model.pkl (trained model)
   - encoders.pkl (label encoders)
   - fertilizer_links.pkl (video links)

3. frontend
   - index.html (UI)
   - style.css (styling)
   - script.js (logic)

4. dataset
   - fertilizer.csv

5. README.md


## ⚙️ Working Methodology

    1. Dataset is preprocessed and categorical values are encoded.

    2. A machine learning classification model is trained on soil and crop data.

    3. Encoders and model are saved using Joblib.

    4. User inputs are collected through a web dashboard.

    5. Backend encodes user-friendly inputs into numerical form.

    6. The model predicts the fertilizer.

    7. A relevant usage video link is displayed to the user.

## 🖥️ User Interface

- Clean, agriculture-themed dashboard

- Farmer-friendly design

- Card-based layout

- Responsive and easy to use

- Dropdowns prevent invalid inputs

## 🚀 How to Run the Project
1️⃣ Start Backend

    cd backend
    python app.py


Backend runs at:

    http://127.0.0.1:5000

2️⃣ Open Frontend

- Open index.html in a browser

- Fill in details and click Get Recommendation

## 📈 Future Enhancements

- Predict crop yield

- Mobile application support

- Support for more regions and crops

- Integration with live weather data

- Multilingual support for farmers

##  ✅ Conclusion

    This project demonstrates how machine learning can be effectively used in agriculture to assist farmers in decision-making. The system is designed to be practical, user-friendly, and scalable, making it suitable for real-world applications.