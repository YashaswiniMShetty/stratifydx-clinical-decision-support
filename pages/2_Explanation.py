import streamlit as st
import pandas as pd
import joblib

def load_css():
    with open("assets/custom.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

st.set_page_config(
    page_title="Prediction Explanation",
    layout="wide"
)

st.title("💡 Prediction Explanation")

st.markdown("""
This page helps users understand the factors that influence
the AI model's predictions.
""")

try:
    # Load dataset
    df = pd.read_csv("data/breast_cancer.csv")

    # Load trained model
    model = joblib.load("models/model.pkl")

    # Get feature names automatically
    feature_names = [
        col for col in df.columns
        if col not in ["diagnosis", "target", "id"]
    ]

    coefficients = model.coef_[0]

    # Debug info
    st.write(f"Features detected: {len(feature_names)}")
    st.write(f"Model coefficients: {len(coefficients)}")

    # Safety check
    if len(feature_names) != len(coefficients):
        st.error(
            f"Feature count mismatch! "
            f"Dataset has {len(feature_names)} features "
            f"but model has {len(coefficients)} coefficients."
        )
        st.stop()

    # Create importance dataframe
    importance_df = pd.DataFrame({
        "Feature": feature_names,
        "Impact": coefficients
    })

    importance_df["Absolute Impact"] = (
        importance_df["Impact"].abs()
    )

    importance_df = importance_df.sort_values(
        by="Absolute Impact",
        ascending=False
    )

    st.subheader("Top 10 Influential Features")

    st.bar_chart(
        importance_df.head(10)
        .set_index("Feature")["Impact"]
    )

    st.subheader("Most Important Factors")

    top_features = (
        importance_df.head(5)["Feature"]
        .tolist()
    )

    for feature in top_features:
        st.write(f"• {feature}")

    st.info("""
    Features with larger absolute impact values
    have a stronger influence on the model's prediction.
    Positive values increase the likelihood of a malignant prediction,
    while negative values increase the likelihood of a benign prediction.
    """)

    # Full feature table
    st.subheader("Complete Feature Impact Table")

    st.dataframe(
        importance_df,
        use_container_width=True
    )

except Exception as e:
    st.error(
        f"Unable to generate explanations: {e}"
    )