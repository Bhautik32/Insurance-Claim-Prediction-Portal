import streamlit as st
import pandas as pd
import random
import joblib
import sqlite3
import os
import altair as alt

# File paths
CSV_FILE = "C:\\Insurance_Claim_Prediction_Portal\\vehicle_insurance_claims_dataset.csv"
MODEL_FILE = "C:\\Insurance_Claim_Prediction_Portal\\insurance_claim_model.pkl"
SCALER_FILE = "C:\\Insurance_Claim_Prediction_Portal\\insurance_claim_scaler.pkl"
PREDICTED_FILE = "C:\\Insurance_Claim_Prediction_Portal\\predicted_claims.csv"

# Vehicle hierarchy dictionary
vehicle_data = {
    "Bike": {
        "Honda": ["Shine", "Activa", "Hornet"],
        "Hero": ["Splendor", "HF Deluxe"],
        "Bajaj": ["Pulsar", "Platina"],
        "TVS": ["Apache", "Jupiter"]
    },
    "Car": {
        "Maruti": ["Swift", "Baleno", "Dzire"],
        "Hyundai": ["i20", "Creta", "Venue"],
        "Honda": ["City", "Amaze"],
        "Toyota": ["Glanza", "Innova"]
    },
    "SUV": {
        "Mahindra": ["Scorpio", "XUV700", "Thar"],
        "Tata": ["Harrier", "Safari"],
        "Hyundai": ["Creta", "Alcazar"],
        "Toyota": ["Fortuner"]
    },
    "Truck": {
        "Tata": ["Prima", "Signa"],
        "Ashok Leyland": ["Boss", "Dost"],
        "Eicher": ["Pro 3015"]
    }
}

def apply_customer_style():

    st.markdown("""
    <style>

    /* =========================================
       CUSTOMER DASHBOARD
       TRUST & TECH PALETTE

       Light Blue 60%
       Deep Navy 30%
       Electric Cyan 10%
       ========================================= */


    :root {
        --background: #DCEBFA;
        --navy: #0F172A;
        --navy-light: #1E293B;

        --cyan: #0EA5E9;
        --cyan-hover: #0284C7;
        --cyan-light: #38BDF8;

        --white: #FFFFFF;

        --text: #0F172A;
        --muted: #64748B;

        --border: #E2E8F0;

        --success: #16A34A;
        --danger: #DC2626;
        --warning: #F59E0B;
    }


    /* =========================================
       MAIN APPLICATION
       ========================================= */

    .stApp,
    [data-testid="stAppViewContainer"] {

        background: var(--background) !important;

        color: var(--text) !important;
    }


    [data-testid="stMainBlockContainer"] {

        background: transparent !important;

        padding-top: 2rem !important;
        padding-bottom: 3rem !important;
    }


    /* =========================================
       TOP HEADER
       ========================================= */

    header[data-testid="stHeader"] {

        background: var(--background) !important;

        border-bottom:
            1px solid var(--border) !important;
    }


    [data-testid="stToolbar"] {

        background: transparent !important;
    }


    [data-testid="stToolbar"] button {

        color: var(--navy) !important;
    }


    /* =========================================
       SIDEBAR
       ========================================= */

    [data-testid="stSidebar"] {

        background: var(--navy) !important;

        border-right: none !important;
    }


    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label {

        color: #CBD5E1 !important;
    }


    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {

        color: var(--white) !important;
    }


    /* =========================================
       SIDEBAR SELECTBOX
       ========================================= */

    [data-testid="stSidebar"]
    [data-baseweb="select"] > div {

        background: var(--navy-light) !important;

        border:
            1px solid #334155 !important;

        border-radius: 10px !important;

        color: var(--white) !important;
    }


    [data-testid="stSidebar"]
    [data-baseweb="select"] * {

        color: var(--white) !important;
    }


    /* =========================================
       HEADINGS
       ========================================= */

    h1 {

        color: var(--navy) !important;

        font-weight: 800 !important;

        letter-spacing: -0.4px !important;
    }


    h2 {

        color: var(--navy) !important;

        font-weight: 750 !important;
    }


    h3 {

        color: var(--navy) !important;

        font-weight: 700 !important;
    }


    p {

        color: #334155;
    }


    /* =========================================
       METRIC CARDS
       ========================================= */

    [data-testid="stMetric"] {

        background: var(--white) !important;

        border:
            1px solid var(--border) !important;

        border-radius: 16px !important;

        padding: 20px !important;

        box-shadow:
            0 4px 14px
            rgba(15, 23, 42, 0.06) !important;

        transition: all 0.2s ease;
    }


    [data-testid="stMetric"]:hover {

        transform: translateY(-2px);

        box-shadow:
            0 7px 20px
            rgba(15, 23, 42, 0.10) !important;
    }


    [data-testid="stMetricLabel"] {

        color: var(--muted) !important;
    }


    [data-testid="stMetricValue"] {

        color: var(--navy) !important;

        font-weight: 800 !important;
    }


    /* =========================================
       BUTTONS
       ========================================= */

    .stButton > button {

        background: var(--cyan) !important;

        color: var(--white) !important;

        border: none !important;

        border-radius: 9px !important;

        font-weight: 700 !important;

        padding: 0.60rem 1rem !important;

        box-shadow:
            0 4px 10px
            rgba(14, 165, 233, 0.18) !important;

        transition: all 0.2s ease;
    }


    .stButton > button:hover {

        background: var(--cyan-hover) !important;

        color: var(--white) !important;

        transform: translateY(-1px);

        box-shadow:
            0 6px 16px
            rgba(14, 165, 233, 0.25) !important;
    }


    /* =========================================
       TEXT INPUT
       ========================================= */

    .stTextInput input,
    .stNumberInput input {

        background: var(--white) !important;

        color: var(--text) !important;

        border:
            1px solid #CBD5E1 !important;

        border-radius: 9px !important;
    }


    .stTextInput input::placeholder {

        color: #94A3B8 !important;
    }


    .stTextInput input:focus,
    .stNumberInput input:focus {

        border:
            1px solid var(--cyan) !important;

        box-shadow:
            0 0 0 1px var(--cyan) !important;
    }


    /* =========================================
       SELECT BOX
       ========================================= */

    [data-baseweb="select"] > div {

        background: var(--white) !important;

        border:
            1px solid #CBD5E1 !important;

        border-radius: 9px !important;
    }


    [data-baseweb="select"] * {

        color: var(--text) !important;
    }


    /* =========================================
       DATE INPUT
       ========================================= */

    [data-testid="stDateInput"] input {

        background: var(--white) !important;

        color: var(--text) !important;

        border:
            1px solid #CBD5E1 !important;

        border-radius: 9px !important;
    }


    /* =========================================
       NUMBER INPUT BUTTONS
       ========================================= */

    .stNumberInput button {

        color: var(--navy) !important;

        background: #F8FAFC !important;

        border-color: var(--border) !important;
    }


    /* =========================================
       DATAFRAME
       ========================================= */

    [data-testid="stDataFrame"] {

        background: var(--white) !important;

        border:
            1px solid var(--border) !important;

        border-radius: 12px !important;

        overflow: hidden !important;

        box-shadow:
            0 4px 14px
            rgba(15, 23, 42, 0.05) !important;
    }


    /* =========================================
       FORM
       ========================================= */

    [data-testid="stForm"] {

        background: var(--white) !important;

        border:
            1px solid var(--border) !important;

        border-radius: 16px !important;

        padding: 20px !important;

        box-shadow:
            0 4px 14px
            rgba(15, 23, 42, 0.05) !important;
    }


    /* =========================================
       ALERTS
       ========================================= */

    [data-testid="stAlert"] {

        border-radius: 10px !important;
    }


    /* =========================================
       CHECKBOX
       ========================================= */

    [data-testid="stCheckbox"] label {

        color: #334155 !important;
    }


    /* =========================================
       DIVIDERS
       ========================================= */

    hr {

        border-color: var(--border) !important;
    }


    /* =========================================
       CAPTION
       ========================================= */

    .stCaption {

        color: var(--muted) !important;
    }


    </style>
    """, unsafe_allow_html=True)

    
def create_chart(data, x_column, y_column, color):

    chart = (
        alt.Chart(data)
        .mark_bar(
            cornerRadiusTopLeft=6,
            cornerRadiusTopRight=6
        )
        .encode(
            x=alt.X(
                x_column,
                title=None,
                axis=alt.Axis(
                    labelColor="#cbd5e1",
                    titleColor="#cbd5e1"
                )
            ),

            y=alt.Y(
                y_column,
                title=None,
                axis=alt.Axis(
                    labelColor="#cbd5e1",
                    titleColor="#cbd5e1"
                )
            ),

            color=alt.value(color),

            tooltip=[
                x_column,
                y_column
            ]
        )
        .properties(
            height=350,
            background="transparent"
        )
        .configure_view(
            strokeWidth=0
        )
        .configure_axis(
            gridColor="#24384d",
            domainColor="#40556b"
        )
    )

    return chart

# Load dataset (original dataset, read-only)
def load_data():
    return pd.read_csv(CSV_FILE)

# Save predictions into a separate CSV file
def save_prediction(new_claim):
    try:
        df_pred = pd.read_csv(PREDICTED_FILE)
        df_pred = pd.concat([df_pred, pd.DataFrame([new_claim])], ignore_index=True)
    except FileNotFoundError:
        df_pred = pd.DataFrame([new_claim])
    df_pred.to_csv(PREDICTED_FILE, index=False)


def get_next_id(prefix):
    try:
        df_pred = pd.read_csv(PREDICTED_FILE)
        next_number = len(df_pred) + 1
    except FileNotFoundError:
        next_number = 1
    return f"{prefix}{next_number:06d}"

# Load trained ML model and scaler
@st.cache_resource
def load_model():
    return joblib.load(MODEL_FILE)

@st.cache_resource
def load_scaler():
    return joblib.load(SCALER_FILE)

model = load_model()
scaler = load_scaler()

def get_user_id(username, email):
    conn = sqlite3.connect("user_data.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT user_id
        FROM user
        WHERE username = ? AND email = ?
        """,
        (username, email)
    )

    result = cursor.fetchone()
    conn.close()

    if result:
        return result[0]

    return None

# Dashboard function
def show_dashboard(username, email):

    apply_customer_style()

    st.title("🛡️ Insurance Claim Portal")
    st.caption("Vehicle Insurance Claim Prediction System")
    st.write(f"Welcome, **{username}** 👋")

    # Get logged-in user's actual User ID
    logged_in_user_id = get_user_id(username, email)

    if logged_in_user_id is None:
        st.error("User ID not found.")
        return

    if os.path.exists(PREDICTED_FILE):
        df = pd.read_csv(PREDICTED_FILE)
        df.columns = df.columns.str.strip()
    else:
        df = pd.DataFrame()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "👤 User ID",
            logged_in_user_id
        )

    with col2:
        if not df.empty and "user_id" in df.columns:
            total_claims = len(
                df[df["user_id"] == logged_in_user_id]
            )
        else:
            total_claims = 0

        st.metric(
            "📋 My Claims",
            total_claims
        )

    with col3:
        st.metric(
            "📝 Portal",
            "Active"
        )

    menu = st.sidebar.radio(
        "Navigation",
        [
            "View My Claims",
            "📊 Claim Analysis",
            "📝 Submit New Claim"
        ]
    )
    # View My Claims
    if menu == "View My Claims":

        st.header("📋 My Claims")
        st.caption("View all insurance claims submitted from your account.")

        if df.empty:
            st.info("ℹ️ No claims submitted yet.")

        elif "user_id" not in df.columns:
            st.error("Claim data does not contain User ID.")

        else:
            claims = df[df["user_id"] == logged_in_user_id]

            if claims.empty:
                st.info("ℹ️ You have not submitted any claims yet.")
            else:

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Total Claims",
                        len(claims)
                    )

                with col2:
                    st.metric(
                        "Latest Claim",
                        claims.iloc[-1]["claim_id"]
                    )

                st.divider()

                st.dataframe(
                    claims,
                    use_container_width=True,
                    hide_index=True
                )

    # Claim Analysis
    elif menu == "📊 Claim Analysis":

        st.header("📊 Claim Analysis")
        st.caption(
            "Enter your Claim ID to view details and graphical analysis."
        )

        claim_id = st.text_input(
            "🔎 Enter Claim ID",
            placeholder="Example: CLM000001"
        )

        if st.button("Analyze Claim", type="primary"):

            if df.empty:
                st.info("No claims have been submitted yet.")

            else:

                claim = df[
                    (df["claim_id"] == claim_id) &
                    (df["user_id"] == logged_in_user_id)
                ]

                if claim.empty:

                    st.error(
                        "❌ Claim not found or this claim does not belong to your account."
                    )

                else:

                    claim_data = claim.iloc[0]

                    st.success("✅ Claim found successfully!")

                    st.divider()

                    # Claim summary
                    st.subheader("📌 Claim Summary")

                    col1, col2, col3, col4 = st.columns(4)

                    with col1:
                        st.metric(
                            "Claim ID",
                            claim_data["claim_id"]
                        )

                    with col2:
                        st.metric(
                            "Claim Amount",
                            f"₹{claim_data['claim_amount']:,.0f}"
                        )

                    with col3:
                        st.metric(
                            "Fraud Score",
                            claim_data["fraud_score"]
                        )

                    with col4:
                        st.metric(
                            "Status",
                            claim_data["claim_status"]
                        )

                    st.divider()

                    # Claim information
                    st.subheader("🚗 Claim Information")

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.write(
                            "**Vehicle Type:**",
                            claim_data["vehicle_type"]
                        )

                        st.write(
                            "**Vehicle Make:**",
                            claim_data["vehicle_make"]
                        )

                    with col2:
                        st.write(
                            "**Vehicle Model:**",
                            claim_data["vehicle_model"]
                        )

                        st.write(
                            "**Vehicle Age:**",
                            claim_data["vehicle_age"]
                        )

                    with col3:
                        st.write(
                            "**Incident Type:**",
                            claim_data["incident_type"]
                        )

                        st.write(
                            "**Damage Severity:**",
                            claim_data["damage_severity"]
                        )

                    st.divider()

                    # Charts
                    st.subheader("📈 Claim Charts")

                    col1, col2 = st.columns(2)

                    with col1:

                        st.write("💰 Premium vs Claim Amount")

                        amount_data = pd.DataFrame({
                            "amount_type": [
                                "Premium",
                                "Claim"
                            ],
                            "amount": [
                                claim_data["premium_amount"],
                                claim_data["claim_amount"]
                            ]
                        })

                        amount_chart = create_chart(
                            amount_data,
                            "amount_type:N",
                            "amount:Q",
                            "#0EA5E9"
                        )

                        st.altair_chart(
                            amount_chart,
                            use_container_width=True
                        )
                    with col2:

                        st.write("🚨 Fraud Score")

                        fraud_data = pd.DataFrame({
                            "score_type": [
                                "Fraud Score"
                            ],
                            "score": [
                                claim_data["fraud_score"]
                            ]
                        })

                        fraud_chart = create_chart(
                            fraud_data,
                            "score_type:N",
                            "score:Q",
                            "#0EA5E9"
                        )

                        st.altair_chart(
                            fraud_chart,
                            use_container_width=True
                        )
                    st.write("📋 Previous Claims")

                    previous_data = pd.DataFrame({
                        "claim_type": [
                            "Previous Claims"
                        ],
                        "count": [
                            claim_data["previous_claims"]
                        ]
                    })

                    previous_chart = create_chart(
                        previous_data,
                        "claim_type:N",
                        "count:Q",
                        "#0EA5E9"
                    )

                    st.altair_chart(
                        previous_chart,
                        use_container_width=True
                    )

    # Submit New Claim (saved only in predicted_claims.csv)

    elif menu == "📝 Submit New Claim":

        st.header("📝 Submit New Insurance Claim")
        st.caption(
            "Enter the details below to submit your vehicle insurance claim."
        )

        st.subheader("👤 Customer Information")

        col1, col2 = st.columns(2)

        with col1:
            # your existing age input
            pass

        with col2:
            # your existing gender input
            pass

        st.divider()
        st.subheader("📄 Policy Information")
        customer_age = st.number_input("Customer Age", min_value=18, max_value=100, placeholder="Enter customer's age")
        gender = st.selectbox("Gender", ["Female", "Male", "Other"])
        occupation = st.selectbox("Occupation", ["Business", "Farmer", "Government Employee", "Intern", "Retired", "Salaried", "Self-Employed", "Student"])
        annual_income = st.number_input("Annual Income", min_value=10000)
        policy_type = st.selectbox("Policy Type", ["Basic", "Premium", "Standard"])
        policy_duration = st.number_input("Policy Duration (years)", min_value=1)
        premium_amount = st.number_input("Premium Amount", min_value=1000)

        st.divider()
        st.subheader("🚗 Vehicle Information")
        # Cascading dropdowns for vehicle
        vehicle_type = st.selectbox("Vehicle Type", list(vehicle_data.keys()))
        vehicle_make = st.selectbox("Vehicle Make", list(vehicle_data[vehicle_type].keys()))
        vehicle_model = st.selectbox("Vehicle Model", vehicle_data[vehicle_type][vehicle_make])

        st.divider()
        st.subheader("💥 Incident Information")
        incident_date = st.date_input("Incident Date")
        incident_type = st.selectbox("Incident Type", ["Animal Collision", "Flood Damage", "Road Accident", "Storm Damage", "Vandalism", "Vehicle Fire", "Vehicle Theft"])
        vehicle_age = st.number_input("Vehicle Age", min_value=0)
        damage_severity = st.selectbox("Damage Severity", ["High", "Low", "Medium"])
        police_report = st.selectbox("Police Report Filed?", ["Yes", "No"])
        previous_claims = st.number_input("Previous Claims", min_value=0)
        claim_amount = st.number_input("Claim Amount", min_value=1000)
        st.divider()

        if st.button("🚀 Submit Claim", type="primary", use_container_width=True):
            # Fraud score logic
            fraud_score = random.randint(5, 20)
            fraud_score += previous_claims * 8
            if police_report == "No":
                fraud_score += 20
            fraud_flag = 1 if fraud_score > 80 else 0

            # Prepare input for ML model
            input_data = pd.DataFrame([{
                "customer_age": customer_age,
                "gender": gender,
                "occupation": occupation,
                "annual_income": annual_income,
                "policy_type": policy_type,
                "policy_duration": policy_duration,
                "premium_amount": premium_amount,
                "incident_type": incident_type,
                "vehicle_type": vehicle_type,
                "vehicle_make": vehicle_make,
                "vehicle_model": vehicle_model,
                "vehicle_age": vehicle_age,
                "damage_severity": damage_severity,
                "police_report": police_report,
                "previous_claims": previous_claims,
                "claim_amount": claim_amount,
                "fraud_score": fraud_score,
                "fraud_flag": fraud_flag,
                "claim_processing_days": random.randint(5, 30)
            }])

            # --- Manual Encoding (Option 2) ---
            input_data["gender"] = input_data["gender"].map({"Female": 0, "Male": 1, "Other": 2})
            input_data["police_report"] = input_data["police_report"].map({"No": 0, "Yes": 1})
            input_data["damage_severity"] = input_data["damage_severity"].map({"High": 0, "Low": 1, "Medium": 2})
            input_data["incident_type"] = input_data["incident_type"].map({
                "Animal Collision": 0,
                "Flood Damage": 1,
                "Road Accident": 2,
                "Storm Damage": 3,
                "Vandalism": 4,
                "Vehicle Fire": 5,
                "Vehicle Theft": 6
            })
            input_data["policy_type"] = input_data["policy_type"].map({"Basic": 0, "Premium": 1, "Standard": 2})
            input_data["occupation"] = input_data["occupation"].map({
                "Business": 0,
                "Farmer": 1,
                "Government Employee": 2,
                "Intern": 3,
                "Retired": 4,
                "Salaried": 5,
                "Self-Employed": 6,
                "Student": 7
            })
            input_data["vehicle_type"] = input_data["vehicle_type"].map({"Bike": 0, "Car": 1, "SUV": 2, "Truck": 3})
            input_data["vehicle_make"] = input_data["vehicle_make"].map({
                "Ashok Leyland": 0,
                "Bajaj": 1,
                "Eicher": 2,
                "Hero": 3,
                "Honda": 4,
                "Hyundai": 5,
                "Mahindra": 6,
                "Maruti": 7,
                "TVS": 8,
                "Tata": 9,
                "Toyota": 10
            })
            input_data["vehicle_model"] = input_data["vehicle_model"].map({
                "Activa": 0,
                "Alcazar": 1,
                "Amaze": 2,
                "Apache": 3,
                "Baleno": 4,
                "Boss": 5,
                "City": 6,
                "Creta": 7,
                "Dost": 8,
                "Dzire": 9,
                "Fortuner": 10,
                "Glanza": 11,
                "HF Deluxe": 12,
                "Harrier": 13,
                "Hornet": 14,
                "Innova": 15,
                "Jupiter": 16,
                "Platina": 17,
                "Prima": 18,
                "Pro 3015": 19,
                "Pulsar": 20,
                "Safari": 21,
                "Scorpio": 22,
                "Shine": 23,
                "Signa": 24,
                "Splendor": 25,
                "Swift": 26,
                "Thar": 27,
                "Venue": 28,
                "XUV700": 29,
                "i20": 30
            })

            # Prediction
            scaled_input = scaler.transform(input_data)
            prediction = model.predict(scaled_input)[0]

            if prediction == 0:
                prediction_label = "Approved"
            elif prediction == 1:
                prediction_label = "Pending"
            elif prediction == 2:
                prediction_label = "Rejected"
            else:
                prediction_label = "Unknown"

            # New claim record (saved only in predicted_claims.csv)
            new_claim = {
                "claim_id": get_next_id("CLM"),
                "user_id": logged_in_user_id,
                "policy_id": get_next_id("POL"),
                "customer_age": customer_age,
                "gender": gender,
                "occupation": occupation,
                "annual_income": annual_income,
                "policy_type": policy_type,
                "policy_duration": policy_duration,
                "premium_amount": premium_amount,
                "incident_date": str(incident_date),
                "incident_type": incident_type,
                "vehicle_type": vehicle_type,
                "vehicle_make": vehicle_make,
                "vehicle_model": vehicle_model,
                "vehicle_age": vehicle_age,
                "damage_severity": damage_severity,
                "police_report": police_report,
                "previous_claims": previous_claims,
                "claim_amount": claim_amount,
                "fraud_score": fraud_score,
                "fraud_flag": fraud_flag,
                "claim_processing_days": input_data["claim_processing_days"][0],
                "claim_status": prediction_label
            }

            save_prediction(new_claim)
            st.success(f"Claim submitted! Prediction: {prediction_label}")

    # Logout button
    if st.sidebar.button("🚪 Logout"):
        st.session_state.authenticated = False
        st.session_state.role = None
        st.session_state.username = None
        st.session_state.email = None
        st.rerun()
