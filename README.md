# 🌾 Smart Fertilizer Recommendation System

## Project Overview
The **Smart Fertilizer Recommendation System** is a machine learning–based web application designed to assist farmers in selecting the most suitable fertilizer based on soil properties, crop type, and environmental conditions.

The system also provides a fertilizer usage guidance video to help farmers apply fertilizers effectively and improve crop yield.

---

## Objectives
- Analyze soil and environmental parameters  
- Recommend the most appropriate fertilizer for a given crop  
- Provide farmer-friendly guidance through a web dashboard  
- Demonstrate the practical application of machine learning in agriculture  

---

## Technologies Used

### Programming & Tools
- Python  
- HTML, CSS, JavaScript  
- Flask (Backend API)  
- Pandas, NumPy  
- Scikit-learn  
- Joblib  

### Machine Learning
- Classification model (Decision Tree–based)  
- Label Encoding for categorical data  
- Model accuracy: ~97%  

---

## Input Parameters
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

All categorical inputs are provided using **dropdown menus** to ensure data consistency and user-friendliness.

---

## Output
- Recommended fertilizer name  
- YouTube video link explaining fertilizer usage and application method  

---

## Project Architecture

### Project Structure
- **backend/**
  - `app.py` – Flask backend API  

- **model/**
  - `train_model.py` – Model training script  
  - `fertilizer_model.pkl` – Trained ML model  
  - `encoders.pkl` – Label encoders  
  - `fertilizer_links.pkl` – Fertilizer video links  

- **frontend/**
  - `index.html` – User interface  
  - `style.css` – Styling  
  - `script.js` – Frontend logic  

- **dataset/**
  - `fertilizer.csv` – Dataset  

- `README.md`

---

## Working Methodology
1. Dataset is preprocessed and categorical values are encoded.  
2. A machine learning classification model is trained using soil and crop data.  
3. The trained model and encoders are saved using Joblib.  
4. User inputs are collected through a web-based dashboard.  
5. Backend converts user-friendly inputs into numerical format.  
6. The model predicts the recommended fertilizer.  
7. A relevant fertilizer usage video is displayed to the user.  

---

## User Interface
- Clean, agriculture-themed dashboard  
- Farmer-friendly and simple design  
- Card-based layout  
- Responsive across devices  
- Dropdowns prevent invalid inputs  

---

## How to Run the Project

### Start Backend
```bash
cd backend
python app.py
```

### Backend runs at
```
http://127.0.0.1:5000
```

### Open Frontend
- Open `index.html` in browser
- Enter the required details
- Click **Get Recommendation**

## Future Recommendation

- Crop yield prediction

- Mobile application support

- Support for more regions and crops

- Integration with live weather data

- Multilingual support for farmers

## Conclusion

This project demonstrates how **machine learning** can be effectively applied in agriculture to assist farmers in decision-making. The system is designed to be practical, user-friendly, and scalable, making it suitable for **real-world agricultural applications.**