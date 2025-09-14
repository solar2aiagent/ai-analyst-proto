import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Analyst for Startup Evaluation", layout="centered")

st.title("📊 AI Analyst for Startup Evaluation")
st.markdown("Upload a startup PDF (simulated) → AI analysis → scorecard & recommendation.")

uploaded_file = st.file_uploader("Upload Startup PDF (any PDF)", type=["pdf"])

startup_choice = st.selectbox(
    "Select a startup:",
    ["-- Select --", "Datastride", "Naario", "Kredily"]
)

if uploaded_file is not None and startup_choice != "-- Select --":
    if startup_choice == "Datastride":
        data = {
            "Criteria": ["Market Potential", "Business Model & Revenue", "Team & Founders",
                         "Financial Health", "Competitive Landscape", "Scalability & Growth", "Risks",
                         "Final Recommendation"],
            "Score (/10)": [9, 8, 8, 5, 7, 8, 6, "7.3 – Moderate–High Potential"]
        }
    elif startup_choice == "Naario":
        data = {
            "Criteria": ["Market Potential", "Business Model & Revenue", "Team & Founders",
                         "Financial Health", "Competitive Landscape", "Scalability & Growth", "Risks",
                         "Final Recommendation"],
            "Score (/10)": [9, 8, 9, 8, 7, 8, 7, "8.0 – High Potential"]
        }
    elif startup_choice == "Kredily":
        data = {
            "Criteria": ["Market Potential", "Business Model & Revenue", "Team & Founders",
                         "Financial Health", "Competitive Landscape", "Scalability & Growth", "Risks",
                         "Final Recommendation"],
            "Score (/10)": [9, 9, 9, 9, 8, 8, 7, "8.6 – Very High Potential"]
        }

    df = pd.DataFrame(data)
    st.subheader(f"📊 Evaluation Scorecard for {startup_choice}")
    st.table(df)
    st.success(f"✅ {startup_choice} shows strong investment potential.")

