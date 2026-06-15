import streamlit as st

from utils.predictor import predict_cancer
from utils.explanation_engine import generate_explanation
from utils.recommendations import get_recommendation

def load_css():
    with open("assets/custom.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

st.set_page_config(
    page_title="Risk Assessment",
    layout="wide"
)

st.title("🔍 Breast Cancer Risk Assessment")

st.markdown("""
Enter the breast tissue measurement values below and click
**Predict Risk** to generate an AI-assisted assessment.
""")

# --------------------------
# MEAN FEATURES
# --------------------------

with st.expander(
    "🧬 Cell Characteristics (Mean Features)",
    expanded=True
):

    col1, col2 = st.columns(2)

    with col1:
        mean_radius = st.number_input(
            "Mean Radius",
            value=14.0
        )

        mean_texture = st.number_input(
            "Mean Texture",
            value=20.0
        )

        mean_perimeter = st.number_input(
            "Mean Perimeter",
            value=90.0
        )

        mean_area = st.number_input(
            "Mean Area",
            value=600.0
        )

        mean_smoothness = st.number_input(
            "Mean Smoothness",
            value=0.10
        )

    with col2:
        mean_compactness = st.number_input(
            "Mean Compactness",
            value=0.10
        )

        mean_concavity = st.number_input(
            "Mean Concavity",
            value=0.10
        )

        mean_concave_points = st.number_input(
            "Mean Concave Points",
            value=0.05
        )

        mean_symmetry = st.number_input(
            "Mean Symmetry",
            value=0.20
        )

        mean_fractal_dimension = st.number_input(
            "Mean Fractal Dimension",
            value=0.06
        )

# --------------------------
# ERROR FEATURES
# --------------------------

default_error_values = [
    0.4,
    1.2,
    2.8,
    40.0,
    0.007,
    0.025,
    0.03,
    0.012,
    0.02,
    0.004
]

with st.expander("📏 Measurement Error Features"):

    error_values = []

    error_names = [
        "Radius Error",
        "Texture Error",
        "Perimeter Error",
        "Area Error",
        "Smoothness Error",
        "Compactness Error",
        "Concavity Error",
        "Concave Points Error",
        "Symmetry Error",
        "Fractal Dimension Error"
    ]

    for i, feature in enumerate(error_names):
        error_values.append(
            st.number_input(
                feature,
                value=float(default_error_values[i])
            )
        )

# --------------------------
# WORST FEATURES
# --------------------------

default_worst_values = [
    16.5,
    26.0,
    110.0,
    850.0,
    0.14,
    0.25,
    0.28,
    0.12,
    0.30,
    0.09
]

with st.expander("⚠️ Worst Case Features"):

    worst_values = []

    worst_names = [
        "Worst Radius",
        "Worst Texture",
        "Worst Perimeter",
        "Worst Area",
        "Worst Smoothness",
        "Worst Compactness",
        "Worst Concavity",
        "Worst Concave Points",
        "Worst Symmetry",
        "Worst Fractal Dimension"
    ]

    for i, feature in enumerate(worst_names):
        worst_values.append(
            st.number_input(
                feature,
                value=float(default_worst_values[i])
            )
        )

# --------------------------
# PREDICTION
# --------------------------

if st.button(
    "Predict Risk",
    use_container_width=True
):

    input_data = [
        mean_radius,
        mean_texture,
        mean_perimeter,
        mean_area,
        mean_smoothness,
        mean_compactness,
        mean_concavity,
        mean_concave_points,
        mean_symmetry,
        mean_fractal_dimension,
        *error_values,
        *worst_values
    ]

    result = predict_cancer(input_data)

    st.divider()

    if result["risk_level"] == "Low Risk":

        st.success(
            f"🟢 {result['risk_level']}"
        )

    elif result["risk_level"] == "Moderate Risk":

        st.warning(
            f"🟡 {result['risk_level']}"
        )

    else:

        st.error(
            f"🔴 {result['risk_level']}"
        )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Prediction",
            result["prediction"]
        )

    with col2:
        st.metric(
            "Malignant Risk",
            f"{result['probability']}%"
        )

    with col3:
        st.metric(
            "Risk Level",
            result["risk_level"]
        )

    st.subheader("Assessment Summary")

    st.info(
        generate_explanation(
            result["prediction"],
            result["probability"]
        )
    )

    st.subheader("Recommendation")

    st.write(
        get_recommendation(
            result["risk_level"]
        )
    )

    st.caption(
        "⚠️ This tool is for educational purposes only and should not replace professional medical advice."
    )