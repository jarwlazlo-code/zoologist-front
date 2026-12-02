import streamlit as st
import requests

"""
# 🐧 Zoologist front
"""

# Page configuration
st.set_page_config(
    page_title="Zoologist",
    page_icon="🐧",
    layout="centered"
)

st.subheader("Penguin species prediction")

st.markdown(
    """
    Enter the characteristics of a penguin below.
    The Zoologist API will predict its species.
    """
)

# API endpoint
API_URL = st.text_input(
    "API URL",
    value="http://localhost:8001/predict"
)

# Input form
with st.form("penguin_form"):

    st.subheader("Penguin characteristics")

    # Island
    island = st.selectbox(
        "Island",
        options=["Biscoe", "Dream", "Torgersen"]
    )

    # Numerical characteristics
    bill_length_mm = st.number_input(
        "Bill length (mm)",
        min_value=0.0,
        max_value=100.0,
        value=45.0,
        step=0.1
    )

    bill_depth_mm = st.number_input(
        "Bill depth (mm)",
        min_value=0.0,
        max_value=100.0,
        value=17.0,
        step=0.1
    )

    flipper_length_mm = st.number_input(
        "Flipper length (mm)",
        min_value=0,
        max_value=300,
        value=200
    )

    body_mass_g = st.number_input(
        "Body mass (g)",
        min_value=0,
        max_value=10000,
        value=4000
    )

    # Sex
    sex = st.selectbox(
        "Sex",
        options=["Male", "Female"]
    )

    # Submit button
    submitted = st.form_submit_button(
        "Predict penguin species"
    )


# API request
if submitted:

    payload = {
        "island": island,
        "bill_length_mm": bill_length_mm,
        "bill_depth_mm": bill_depth_mm,
        "flipper_length_mm": flipper_length_mm,
        "body_mass_g": body_mass_g,
        "sex": sex
    }

    try:
        with st.spinner("Predicting penguin species..."):
            response = requests.get(
                API_URL,
                params=payload,
                timeout=30
            )
            response_json = response.json()
            st.write("Response:")
            st.write(f"\tpredicted species: {response_json['species']}")
            st.write(f"Prediction proba: {response_json['probability']}")

    except requests.exceptions.RequestException as error:
        st.error(f"API request failed: {error}")
