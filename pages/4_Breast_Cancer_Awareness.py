import streamlit as st

def load_css():
    with open("assets/custom.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

st.set_page_config(
    page_title="Breast Cancer Awareness",
    layout="wide"
)

st.title("📚 Breast Cancer Awareness Center")

st.markdown("""
Learn about breast cancer, common warning signs,
risk factors, and the importance of early detection.
""")

st.divider()

# What is Breast Cancer
st.header("🩺 What is Breast Cancer?")

st.write("""
Breast cancer occurs when cells in the breast grow
abnormally and form a tumour. It is one of the most
common cancers affecting women worldwide, although men
can also develop breast cancer.

Early detection significantly improves treatment outcomes.
""")

# Symptoms
st.divider()

st.header("⚠️ Common Symptoms")

col1, col2 = st.columns(2)

with col1:
    st.success("""
    ✓ Lump in the breast or underarm

    ✓ Changes in breast size or shape

    ✓ Skin dimpling

    ✓ Nipple discharge

    ✓ Breast pain
    """)

with col2:
    st.success("""
    ✓ Redness or swelling

    ✓ Thickened breast tissue

    ✓ Changes in nipple appearance

    ✓ Persistent discomfort

    ✓ Unexplained breast changes
    """)

# Risk Factors
st.divider()

st.header("🎯 Risk Factors")

st.warning("""
Some factors may increase the risk of developing breast cancer:
""")

st.write("""
• Increasing age

• Family history of breast cancer

• Genetic mutations (BRCA1, BRCA2)

• Obesity

• Physical inactivity

• Hormonal factors

• Previous breast conditions

• Smoking and excessive alcohol consumption
""")

# Screening
st.divider()

st.header("🔍 Screening & Early Detection")

st.info("""
Regular screening helps identify abnormalities before symptoms appear.
""")

st.write("""
Recommended screening methods include:

• Mammography

• Clinical breast examination

• Breast ultrasound

• MRI (for high-risk individuals)

• Self-awareness of breast changes
""")

# Prevention
st.divider()

st.header("🛡 Prevention & Healthy Habits")

st.write("""
While not all cases can be prevented, healthy lifestyle choices can help reduce risk:

• Maintain a healthy weight

• Exercise regularly

• Avoid smoking

• Limit alcohol consumption

• Attend regular health screenings

• Seek medical advice when unusual symptoms occur
""")

st.divider()

st.success("""
Remember: Early detection saves lives.
Regular screening and awareness are essential components
of breast health management.
""")