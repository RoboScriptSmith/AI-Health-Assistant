"""Streamlit web application for AI-Health-Assistant."""

import streamlit as st
from streamlit_option_menu import option_menu

from src.health_assistant.config import DIABETES_FEATURES, HEART_FEATURES, PARKINSONS_FEATURES, get_config
from src.health_assistant.service import HealthAssistantService


@st.cache_resource
def get_service() -> HealthAssistantService:
    return HealthAssistantService(cfg=get_config())


def render_result(res: dict) -> None:
    label_txt = "Elevated Risk Detected" if res["positive"] else "Lower Risk Profile"
    st.success(
        f"{label_txt} | Probability: {res['probability']*100:.1f}% | Tier: {res['risk_tier'].upper()}"
    )
    if res["risk_factors"]:
        st.info("Key Signals: " + "; ".join(res["risk_factors"]))
    st.caption(res["disclaimer"])


def main() -> None:
    st.set_page_config(page_title="Health Assistant", layout="wide", page_icon="🧑‍⚕️")
    service = get_service()

    with st.sidebar:
        selected = option_menu(
            "Multiple Disease Prediction System",
            ["Home", "Diabetes Prediction", "Heart Disease Prediction", "Parkinsons Prediction"],
            menu_icon="hospital-fill",
            icons=["house", "activity", "heart", "person"],
            default_index=0,
        )

    if selected == "Home":
        st.title("Welcome to AI Health Assistant")
        st.write(
            "Multi-disease predictive health screening across Diabetes, Heart Disease, "
            "and Parkinson's Disease backed by calibrated ML models and input validation."
        )
        st.markdown("- [Diabetes Info (ADA)](https://www.diabetes.org/)")
        st.markdown("- [Heart Health (AHA)](https://www.heart.org/)")
        st.markdown("- [Parkinson's Foundation](https://www.parkinson.org/)")

    elif selected == "Diabetes Prediction":
        st.title("Diabetes Risk Screening")
        cols = st.columns(3)
        defaults = {
            "Pregnancies": (0, 20, 0),
            "Glucose": (0, 200, 100),
            "BloodPressure": (0, 150, 80),
            "SkinThickness": (0, 100, 20),
            "Insulin": (0, 300, 100),
            "BMI": (0, 50, 25),
            "DiabetesPedigreeFunction": (0.0, 2.0, 0.5),
            "Age": (1, 120, 30),
        }
        payload = {}
        for idx, feat in enumerate(DIABETES_FEATURES):
            lo, hi, val = defaults[feat]
            with cols[idx % 3]:
                payload[feat] = st.slider(feat, min_value=lo, max_value=hi, value=val)
        if st.button("Diabetes Test Result"):
            render_result(service.predict("diabetes", payload))

    elif selected == "Heart Disease Prediction":
        st.title("Heart Disease Risk Screening")
        cols = st.columns(3)
        payload = {}
        defaults = {
            "age": (20, 100, 45), "sex": (0, 1, 1), "cp": (0, 3, 1),
            "trestbps": (80, 200, 120), "chol": (100, 600, 200), "fbs": (0, 1, 0),
            "restecg": (0, 2, 0), "thalach": (50, 220, 150), "exang": (0, 1, 0),
            "oldpeak": (0.0, 10.0, 0.5), "slope": (0, 2, 1), "ca": (0, 4, 0), "thal": (0, 2, 1),
        }
        for idx, feat in enumerate(HEART_FEATURES):
            lo, hi, val = defaults[feat]
            with cols[idx % 3]:
                payload[feat] = st.slider(feat, min_value=lo, max_value=hi, value=val)
        if st.button("Heart Disease Test Result"):
            render_result(service.predict("heart", payload))

    elif selected == "Parkinsons Prediction":
        st.title("Parkinson's Voice Screening")
        cols = st.columns(4)
        payload = {}
        for idx, feat in enumerate(PARKINSONS_FEATURES):
            with cols[idx % 4]:
                payload[feat] = st.number_input(feat, value=0.1)
        if st.button("Parkinson's Test Result"):
            render_result(service.predict("parkinsons", payload))


if __name__ == "__main__":
    main()

# End of Streamlit application
