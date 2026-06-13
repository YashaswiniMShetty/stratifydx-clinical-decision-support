import joblib
import numpy as np


# Load trained artifacts
model = joblib.load("models/model.pkl")
scaler = joblib.load("models/scaler.pkl")


def predict_cancer(input_data):
    """
    Predict breast cancer risk from user input.

    Parameters:
        input_data (list): 30 feature values

    Returns:
        dict
    """

    # Convert to numpy array
    input_array = np.array(input_data).reshape(1, -1)

    # Scale input
    input_scaled = scaler.transform(input_array)

    # Prediction
    prediction = model.predict(input_scaled)[0]

    # Probability
    probability = model.predict_proba(input_scaled)[0][1]

    # Risk category
    if probability < 0.30:
        risk_level = "Low Risk"
    elif probability < 0.70:
        risk_level = "Moderate Risk"
    else:
        risk_level = "High Risk"

    result = {
        "prediction": "Malignant" if prediction == 1 else "Benign",
        "probability": round(probability * 100, 2),
        "risk_level": risk_level
    }

    return result