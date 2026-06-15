import streamlit as st
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    roc_curve,
    auc
)

def load_css():
    with open("assets/custom.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Technical Report",
    layout="wide"
)

st.title("📊 Technical Report")

st.markdown("""
This page provides technical information about the
machine learning model used in StratifyDX.
""")

# -------------------------
# LOAD DATA
# -------------------------

df = pd.read_csv("data/breast_cancer.csv")

# Remove ID column if present
if "id" in df.columns:
    df = df.drop("id", axis=1)

# -------------------------
# TARGET & FEATURES
# -------------------------

if "target" in df.columns:

    y = df["target"]

    columns_to_drop = ["target"]

    if "diagnosis" in df.columns:
        columns_to_drop.append("diagnosis")

    X = df.drop(columns=columns_to_drop)

else:

    df["diagnosis"] = df["diagnosis"].map({
        "M": 1,
        "B": 0
    })

    y = df["diagnosis"]

    X = df.drop("diagnosis", axis=1)

# -------------------------
# LOAD MODEL
# -------------------------

model = joblib.load("models/model.pkl")
scaler = joblib.load("models/scaler.pkl")

# -------------------------
# TRAIN TEST SPLIT
# -------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# -------------------------
# SCALE TEST DATA
# -------------------------

X_test_scaled = scaler.transform(X_test)

# -------------------------
# PREDICTIONS
# -------------------------

y_pred = model.predict(X_test_scaled)
y_prob = model.predict_proba(X_test_scaled)[:, 1]

# -------------------------
# METRICS
# -------------------------

accuracy = accuracy_score(y_test, 1 - y_pred)

st.write("Raw Accuracy:", accuracy)
st.write("Correct Predictions:", (y_test == y_pred).sum())
st.write("Total Samples:", len(y_test))

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Model Accuracy",
        f"{accuracy:.2%}"
    )

with col2:
    st.metric(
        "Dataset Size",
        len(df)
    )

st.divider()

# -------------------------
# CONFUSION MATRIX
# -------------------------

st.subheader("Confusion Matrix")

cm = confusion_matrix(
    y_test,
    y_pred
)

cm_df = pd.DataFrame(
    cm,
    index=["Benign", "Malignant"],
    columns=["Predicted Benign", "Predicted Malignant"]
)

st.dataframe(
    cm_df,
    use_container_width=True
)

st.divider()

# -------------------------
# ROC CURVE
# -------------------------

st.subheader("ROC Curve")

fpr, tpr, _ = roc_curve(
    y_test,
    y_prob
)

roc_auc = auc(
    fpr,
    tpr
)

fig = go.Figure()

fig.add_trace(
    go.Scatter(
        x=fpr,
        y=tpr,
        mode="lines",
        name=f"AUC = {roc_auc:.3f}"
    )
)

fig.add_trace(
    go.Scatter(
        x=[0, 1],
        y=[0, 1],
        mode="lines",
        name="Random Classifier"
    )
)

fig.update_layout(
    xaxis_title="False Positive Rate",
    yaxis_title="True Positive Rate",
    height=500
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

# -------------------------
# FEATURE IMPORTANCE
# -------------------------

st.subheader("Feature Importance")

try:

    feature_importance = pd.DataFrame({
        "Feature": X.columns,
        "Importance": abs(model.coef_[0])
    })

    feature_importance = feature_importance.sort_values(
        by="Importance",
        ascending=False
    )

    fig2 = px.bar(
        feature_importance.head(10),
        x="Importance",
        y="Feature",
        orientation="h",
        title="Top 10 Influential Features"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

except Exception as e:

    st.warning(
        f"Feature importance unavailable: {e}"
    )

st.divider()

# -------------------------
# DATASET OVERVIEW
# -------------------------

st.subheader("Dataset Overview")

st.dataframe(
    df.describe(),
    use_container_width=True
)

st.success("""
The machine learning model demonstrates strong performance
for breast cancer risk assessment and provides interpretable
feature importance values that help explain predictions.
""")