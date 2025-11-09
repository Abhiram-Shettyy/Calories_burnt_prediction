import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import pickle
import os

# -------------------------------
# 1. Create Example Dataset
# -------------------------------
data = pd.DataFrame({
    "Age": np.random.randint(18, 60, 500),
    "Gender": np.random.choice(["male", "female"], 500),
    "Weight": np.random.randint(50, 100, 500),   # in kg
    "Height": np.random.randint(150, 190, 500),  # in cm
    "Activity": np.random.randint(1, 11, 500),   # scale 1-10
})

# Calories burnt (dummy formula + noise)
data["Calories"] = (
    (data["Weight"] * 0.4) +
    (data["Height"] * 0.2) +
    (data["Activity"] * 15) +
    (data["Age"] * 0.3) +
    np.where(data["Gender"] == "male", 50, 30) +
    np.random.randint(-20, 20, 500)  # randomness
)

# -------------------------------
# 2. Preprocess Data
# -------------------------------
data['Gender'] = data['Gender'].map({'male': 0, 'female': 1})

X = data[['Age', 'Gender', 'Weight', 'Height', 'Activity']]
y = data['Calories']

# -------------------------------
# 3. Train-Test Split
# -------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -------------------------------
# 4. Train Model
# -------------------------------
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# -------------------------------
# 5. Save Model as .pkl
# -------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "calories_model.pkl")

with open(model_path, "wb") as f:
    pickle.dump(model, f)

print(f"✅ Model trained and saved at: {model_path}")
