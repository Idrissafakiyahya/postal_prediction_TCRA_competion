# ==========================================
# STREAMLIT APP: Delivery Time Prediction
# ==========================================

import streamlit as st
import pandas as pd
import pickle

st.set_page_config(
    page_title="Delivery Time Prediction",
    page_icon="🚚",
    layout="centered"
)

# -------------------------
# 🔥 ADVANCED MODERN STYLING
# -------------------------

st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(to bottom, #eef2ff, #f8fafc);
}

/* Main Card */
.main-card {
    background: white;
    padding: 30px;
    border-radius: 20px;
    box-shadow: 0px 5px 20px rgba(0,0,0,0.08);
}

/* Main Title */
h1 {
    text-align: center;
    font-weight: 800;
    background: linear-gradient(45deg, #00b09b, #96c93d);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Subheaders */
h3 {
    color: #00b09b;
    font-weight: 600;
}

/* Labels */
label {
    color: #065f46 !important;
    font-weight: 500;
}

/* Button */
.stButton > button {
    background: linear-gradient(45deg, #00b09b, #96c93d);
    color: white;
    font-size: 18px;
    font-weight: bold;
    padding: 12px 25px;
    border-radius: 30px;
    border: none;
    transition: 0.3s ease-in-out;
}

.stButton > button:hover {
    transform: scale(1.05);
    box-shadow: 0px 5px 15px rgba(0,0,0,0.2);
}

/* Result Card */
.result-card {
    background: linear-gradient(45deg, #00b09b, #96c93d);
    padding: 30px;
    border-radius: 20px;
    text-align: center;
    color: white;
    margin-top: 25px;
    box-shadow: 0px 10px 25px rgba(0,0,0,0.15);
}

.result-title {
    font-size: 18px;
    opacity: 0.9;
}

.result-value {
    font-size: 42px;
    font-weight: bold;
    margin-top: 10px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #00b09b, #96c93d);
    padding: 25px;
}

/* Sidebar custom title */
.sidebar-title {
    font-size: 22px;
    font-weight: bold;
    margin-bottom: 15px;
    color: white;
}

/* Sidebar text */
.sidebar-text {
    font-size: 15px;
    line-height: 1.6;
    margin-bottom: 20px;
    color: white;
}

.sidebar-section-title {
    font-size: 16px;
    font-weight: bold;
    margin-top: 20px;
    margin-bottom: 8px;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# -------------------------
# Header
# -------------------------
st.title("🚚 Parcel Delivery Time Prediction")
st.markdown("<br>", unsafe_allow_html=True)

# -------------------------
# Sidebar (UPDATED)
# -------------------------
st.sidebar.markdown(
    """
    <div class="sidebar-title">📦 Application Information</div>

    <div class="sidebar-text">
    This AI-powered system predicts the estimated parcel delivery time 
    between five major regions in Tanzania:
    <br><br>
    • Dar es Salaam<br>
    • Arusha<br>
    • Dodoma<br>
    • Mwanza<br>
    • Mbeya
    <br><br>
    The prediction is calculated using:
    <br>
    - Distance (km)<br>
    - Traffic Level<br>
    - Weather Condition<br>
    - Delivery Type<br>
    - Time of Day<br>
    - Average Speed
    </div>

    <div class="sidebar-section-title">🤖 Model Details</div>
    <div class="sidebar-text">
    Machine Learning Regression Model<br>
    Built with Streamlit & Python
    </div>

    <div class="sidebar-section-title">👩‍💻 Developer</div>
    <div class="sidebar-text">
    Developed by group number 15 for project presentation.
    </div>
    """,
    unsafe_allow_html=True
)

# -------------------------
# Load Model
# -------------------------
with open("delivery_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("training_columns.pkl", "rb") as f:
    training_columns = pickle.load(f)

# -------------------------
# Main Card Container
# -------------------------
with st.container():
    st.markdown('<div class="main-card">', unsafe_allow_html=True)

    st.subheader("Enter Delivery Details")

    col1, col2 = st.columns(2)

    with col1:
        from_city = st.selectbox(
            "From City",
            ["Dar es Salaam", "Arusha", "Dodoma", "Mwanza", "Mbeya"]
        )

        distance_km = st.number_input("Distance (km)", min_value=1.0, value=100.0)

        traffic_level = st.selectbox(
            "Traffic Level",
            ["Low", "Medium", "High"]
        )

        delivery_type = st.selectbox(
            "Delivery Type",
            ["Normal", "Express"]
        )

    with col2:
        to_city = st.selectbox(
            "To City",
            ["Dar es Salaam", "Arusha", "Dodoma", "Mwanza", "Mbeya"]
        )

        hour = st.slider("Hour of Day", 0, 23, 12)

        weather_condition = st.selectbox(
            "Weather Condition",
            ["Clear", "Rainy"]
        )

        avg_speed_kmh = st.number_input("Average Speed (km/h)", min_value=10.0, value=50.0)

    is_peak_hour = 1 if (7 <= hour <= 9 or 16 <= hour <= 19) else 0

    st.markdown("<br>", unsafe_allow_html=True)

    # -------------------------
    # Prediction
    # -------------------------
    if st.button("🚀 Predict Delivery Time"):

        input_df = pd.DataFrame({
            "distance_km": [distance_km],
            "hour": [hour],
            "is_peak_hour": [is_peak_hour],
            "avg_speed_kmh": [avg_speed_kmh],
            "from_city": [from_city],
            "to_city": [to_city],
            "traffic_level": [traffic_level],
            "weather_condition": [weather_condition],
            "delivery_type": [delivery_type]
        })

        categorical_cols = [
            "from_city",
            "to_city",
            "traffic_level",
            "weather_condition",
            "delivery_type"
        ]

        input_df = pd.get_dummies(input_df, columns=categorical_cols, drop_first=True)

        for col in training_columns:
            if col not in input_df.columns:
                input_df[col] = 0

        input_df = input_df[training_columns]

        prediction = model.predict(input_df)

        st.markdown(f"""
        <div class="result-card">
            <div class="result-title">⏱ Estimated Delivery Time</div>
            <div class="result-value">{prediction[0]:.2f} Hours</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
