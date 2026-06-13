import streamlit as st

st.set_page_config(
    page_title="StratifyDX",
    page_icon="🩺",
    layout="wide"
)

# Load CSS
def load_css():
    with open("assets/custom.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

st.markdown("""
<div class='hero-card'>
    <h1>🩺 StratifyDX</h1>
    <h3>Explainable Breast Cancer Risk Assessment</h3>
    <p>
        AI-Powered Clinical Decision Support System
    </p>
</div>
""", unsafe_allow_html=True)

st.write("")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class='metric-card'>
        <h3>🔍 Risk Assessment</h3>
        <p>Predict cancer risk from cell measurements.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='metric-card'>
        <h3>💡 Explainable AI</h3>
        <p>Understand why predictions were made.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='metric-card'>
        <h3>🌍 Population Insights</h3>
        <p>Explore regional risk patterns.</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.markdown("""
### About StratifyDX

StratifyDX is an AI-powered clinical decision support platform
designed to assist in breast cancer risk assessment.

The system combines:

- Machine Learning Prediction
- Explainable AI
- Population Risk Analysis
- Patient-Friendly Reporting

to provide understandable and actionable healthcare insights.
""")