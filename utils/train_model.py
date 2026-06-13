import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression


# Load dataset
df = pd.read_csv("data/breast_cancer.csv")
print(df.columns)
print(df["diagnosis"].unique())

# Remove unnecessary columns if present
if "id" in df.columns:
    df = df.drop("id", axis=1)

# Convert diagnosis
# M = 1, B = 0
df["diagnosis"] = df["diagnosis"].map({
    "Malignant": 1,
    "Benign": 0
})

# Features and target
# Remove columns that should not be used as features

columns_to_drop = ["diagnosis"]

if "target" in df.columns:
    columns_to_drop.append("target")

if "id" in df.columns:
    columns_to_drop.append("id")

X = df.drop(columns=columns_to_drop)
y = df["diagnosis"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Scaling
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)

# Model
model = LogisticRegression(
    max_iter=5000,
    random_state=42
)

model.fit(X_train_scaled, y_train)

# Save model
joblib.dump(model, "models/model.pkl")

# Save scaler
joblib.dump(scaler, "models/scaler.pkl")

print("Model trained successfully.")
