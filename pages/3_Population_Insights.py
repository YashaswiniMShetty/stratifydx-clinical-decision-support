import streamlit as st
import pandas as pd
import plotly.express as px

def load_css():
    with open("assets/custom.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

st.set_page_config(
    page_title="Population Insights",
    layout="wide"
)

st.title("🌍 Population Insights")

st.markdown("""
Explore breast cancer patterns within the dataset.
""")

# Load dataset
df = pd.read_csv("data/breast_cancer.csv")

# Handle diagnosis labels
if "target" in df.columns:

    malignant_count = (df["target"] == 1).sum()
    benign_count = (df["target"] == 0).sum()

else:

    st.error("Target column not found.")
    st.stop()

# KPI Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Cases",
        len(df)
    )

with col2:
    st.metric(
        "Malignant Cases",
        malignant_count
    )

with col3:
    st.metric(
        "Benign Cases",
        benign_count
    )

st.divider()

# Diagnosis Distribution
st.subheader("Diagnosis Distribution")

pie_data = pd.DataFrame({
    "Diagnosis": ["Malignant", "Benign"],
    "Count": [malignant_count, benign_count]
})

fig = px.pie(
    pie_data,
    names="Diagnosis",
    values="Count",
    hole=0.4
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()


# Mean Radius Analysis
if "mean radius" in df.columns:

    st.subheader("Distribution of Mean Radius")

    fig2 = px.histogram(
        df,
        x="mean radius",
        nbins=30
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# Mean Area Analysis
if "mean area" in df.columns:

    st.subheader("Distribution of Mean Area")

    fig3 = px.histogram(
        df,
        x="mean area",
        nbins=30
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )


st.info("""
These visualizations help identify trends and patterns
within the breast cancer dataset used to train the model.
""")