import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Load dataset
file_path = "D:\\Downloads\\The_Cancer_data_1500_V2.csv"  # Update with correct path
data = pd.read_csv(file_path)

# Data Preprocessing
X = data.drop(columns=["Diagnosis"])  # Features
y = data["Diagnosis"]  # Target variable

# Split data (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Normalize numerical features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Train Random Forest Model
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

# Save the trained model
with open("Crush.pkl", "wb") as f:
    pickle.dump(rf_model, f)

print("✅ Model trained and saved as Crush.pkl")
