import pandas as pd
import joblib

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# 1. Load Dataset
df = pd.read_csv("../dataset/fertilizer.csv")
print("Dataset loaded successfully")

# 2. Save Fertilizer -> Video Link mapping
fertilizer_link_map = (
    df[['Fertilizer', 'Link']]
    .drop_duplicates()
    .set_index('Fertilizer')['Link']
    .to_dict()
)

joblib.dump(fertilizer_link_map, "fertilizer_links.pkl")
print("Fertilizer links saved")

# 3. DROP Link column (VERY IMPORTANT)
df = df.drop(columns=['Link'])

# 4. Encode categorical columns
encoders = {}

for col in ['District_Name', 'Soil_color', 'Crop']:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

joblib.dump(encoders, "encoders.pkl")
print("Encoders saved")

# 5. Split input and output
X = df.drop(columns=['Fertilizer'])
y = df['Fertilizer']

# 6. Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Data split into training and testing")

# 7. Train Decision Tree model
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

print("Model trained successfully")

# 8. Evaluate
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {accuracy * 100:.2f}%")

# 9. Save model
joblib.dump(model, "fertilizer_model.pkl")
print("Model saved successfully")
