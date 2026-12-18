import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import plotly.graph_objects as go

def to_string(x):
    return x.astype(str)
# Load model
model = joblib.load("hotel_cancellation_model.pkl")
print(type(model))
print(model)

# Page settings
st.set_page_config(
    page_title="Hotel Cancellation Prediction",
    page_icon="🏨",
    layout="wide"
)


# CSS
st.markdown("""
<style>

.main {
    background-color:#F7F9FC;
}

.title {
    text-align:center;
    color:#0A3D62;
    font-size:45px;
    font-weight:bold;
}

.subtitle {
    text-align:center;
    color:#555;
    font-size:20px;
}

.card {
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 4px 15px rgba(0,0,0,0.1);
}

</style>
""", unsafe_allow_html=True)


# Sidebar

with st.sidebar:

    st.title("🏨 Hotel AI")

    st.write("---")

    st.info(
        """
        Machine Learning Project

        Hotel Booking Cancellation Prediction
        """
    )

    st.write("👩‍💻 Maryam Ahmed Youssef")


# Header
st.image(
    "Hotel.jpeg",
    use_container_width=True
)

st.markdown(
"""
<div class="title">
🏨 Hotel Booking Cancellation Prediction
</div>

<div class="subtitle">
AI system to predict reservation cancellation risk
</div>
""",
unsafe_allow_html=True
)

st.write("")
# ==========================
# Tabs
# ==========================

tab1, tab2, tab3 = st.tabs(
    [
        "📋 Booking Information",
        "🤖 Prediction",
        "📊 Analysis"
    ]
)

# ==========================
# Booking Form
# ==========================

with tab1:

    st.markdown("## 🏨 Reservation Details")

    col1, col2 = st.columns(2)


    with col1:

        hotel = st.selectbox(
            "Hotel",
            [
                "City Hotel",
                "Resort Hotel"
            ]
        )


        lead_time = st.number_input(
            "Lead Time",
            0,
            1000,
            50
        )


        adults = st.number_input(
            "Adults",
            1,
            10,
            2
        )


        children = st.number_input(
            "Children",
            0,
            10,
            0
        )


        previous_cancellations = st.number_input(
            "Previous Cancellations",
            0,
            100,
            0
        )


    with col2:


        adr = st.number_input(
            "ADR",
            0.0,
            1000.0,
            100.0
        )


        deposit_type = st.selectbox(
            "Deposit Type",
            [
                "No Deposit",
                "Refundable",
                "Non Refund"
            ]
        )


        is_repeated_guest = st.selectbox(
            "Repeated Guest",
            [
                0,
                1
            ]
        )


        total_special_requests = st.number_input(
            "Special Requests",
            0,
            10,
            0
        )


    st.info(
        "Enter booking information then move to Prediction tab."
    )
    # ==========================
# Analysis Tab
# ==========================
# ==========================
# Prediction Tab
# ==========================



with tab2:

    st.markdown("## 🤖 AI Cancellation Prediction")

    if st.button("🔍 Predict Cancellation"):

       input_data = pd.DataFrame(
    {
        "hotel": [hotel],
        "lead_time": [lead_time],

        "arrival_date_year": [2017],
        "arrival_date_month": ["July"],
        "arrival_date_week_number": [27],
        "arrival_date_day_of_month": [15],

        "stays_in_weekend_nights": [1],
        "stays_in_week_nights": [2],

        "adults": [adults],
        "children": [children],
        "babies": [0],

        "meal": ["BB"],
        "country": ["PRT"],

        "market_segment": ["Online TA"],
        "distribution_channel": ["TA/TO"],

        "is_repeated_guest": [is_repeated_guest],

        "previous_cancellations": [previous_cancellations],
        "previous_bookings_not_canceled": [0],

        "reserved_room_type": ["A"],
        "assigned_room_type": ["A"],

        "booking_changes": [0],

        "deposit_type": [deposit_type],

        "agent": [9],
        "company": [0],

        "days_in_waiting_list": [0],

        "customer_type": ["Transient"],

        "adr": [adr],

        "required_car_parking_spaces": [0],

        "total_of_special_requests": [
            total_special_requests

        ],
        "total_nights": [3]
    }
)

    try:

           prediction = model.predict(input_data)[0]

           probability = model.predict_proba(input_data)[0]
           
           if prediction == 1:
                st.error("⚠ High Cancellation Risk")
           else:
                st.success("✅ Booking Confirmed Risk is Low")

           st.metric(
                "Confidence",
                f"{max(probability)*100:.2f}%"
            )

    except Exception as e:

            st.error(f"Model Error: {e}")

with tab3:

    st.markdown("## 📊 Booking Analysis")

    st.write(
        "This section provides insights about the reservation."
    )


    analysis_data = pd.DataFrame(
        {
            "Factor":
            [
                "Lead Time",
                "Previous Cancellations",
                "ADR",
                "Special Requests"
            ],

            "Value":
            [
                lead_time,
                previous_cancellations,
                adr,
                total_special_requests
            ]
        }
    )


    fig = px.bar(
        analysis_data,
        x="Factor",
        y="Value",
        title="Booking Factors"
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )


    st.markdown("---")


    st.markdown("## 🤖 AI Explanation")


    reasons = []


    if lead_time > 100:
        reasons.append(
            "Long lead time may increase cancellation probability."
        )


    if previous_cancellations > 0:
        reasons.append(
            "Customer has previous cancellations."
        )


    if deposit_type == "Non Refund":
        reasons.append(
            "Non refundable deposit affects booking behavior."
        )


    if is_repeated_guest == 0:
        reasons.append(
            "Customer is a new guest."
        )


    if total_special_requests == 0:
        reasons.append(
            "No special requests detected."
        )


    if len(reasons) == 0:

        st.success(
            "No major risk factors detected."
        )

    else:

        for reason in reasons:

            st.write(
                "✔ " + reason
            )



# ==========================
# Footer
# ==========================

st.markdown("---")


st.markdown(
"""
<div style="
background:#0A3D62;
padding:20px;
border-radius:15px;
text-align:center;
color:white;
">

<h3>🏨 Hotel Booking Cancellation Prediction</h3>

<p>
Developed by Maryam Ahmed Youssef
</p>

<p>
Machine Learning Project - 2026
</p>

</div>
""",
unsafe_allow_html=True
)