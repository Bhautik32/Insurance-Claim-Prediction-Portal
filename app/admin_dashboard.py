import streamlit as st
import pandas as pd
import sqlite3
import os
import altair as alt

DB_NAME = "user_data.db"

# Claim Status       → "#0EA5E9"
# Incident Type      → "#38BDF8"
# Vehicle Type       → "#6366F1"
# Fraud Claims       → "#DC2626"
# Damage Severity    → "#F59E0B"
# Average Claim      → "#0F172A"

def apply_custom_style():

    st.markdown("""
    <style>

    /* =========================================
       TRUST & TECH PALETTE
       Light Blue 60% | Navy 30% | Cyan 10%
       ========================================= */

    :root {
        --background: #dcebfa;
        --navy: #0F172A;
        --navy-light: #1E293B;
        --cyan: #0EA5E9;
        --cyan-light: #38BDF8;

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

        background: #dcebfa !important;

        color: #0F172A !important;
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

        background: #dcebfa !important;

        border-bottom:
            1px solid #E2E8F0 !important;
    }

    [data-testid="stToolbar"] {

        background: transparent !important;
    }

    [data-testid="stToolbar"] button {

        color: #0F172A !important;
    }


    /* =========================================
       SIDEBAR
       ========================================= */

    [data-testid="stSidebar"] {

        background: #0F172A !important;

        border-right: none !important;
    }


    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label {

        color: #CBD5E1 !important;
    }


    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {

        color: #FFFFFF !important;
    }


    /* Sidebar select box */

    [data-testid="stSidebar"]
    [data-baseweb="select"] > div {

        background: #1E293B !important;

        border:
            1px solid #334155 !important;

        border-radius: 10px !important;

        color: #FFFFFF !important;
    }


    [data-testid="stSidebar"]
    [data-baseweb="select"] * {

        color: #FFFFFF !important;
    }


    /* =========================================
       HEADINGS
       ========================================= */

    h1 {

        color: #0F172A !important;

        font-weight: 800 !important;

        letter-spacing: -0.4px !important;
    }


    h2 {

        color: #0F172A !important;

        font-weight: 750 !important;
    }


    h3 {

        color: #0F172A !important;

        font-weight: 700 !important;
    }


    p {

        color: #334155;
    }


    /* =========================================
       METRIC CARDS
       ========================================= */

    [data-testid="stMetric"] {

        background: #FFFFFF !important;

        border:
            1px solid #E2E8F0 !important;

        border-radius: 16px !important;

        padding: 20px !important;

        box-shadow:
            0 4px 14px rgba(15, 23, 42, 0.06) !important;
    }


    [data-testid="stMetricLabel"] {

        color: #64748B !important;
    }


    [data-testid="stMetricValue"] {

        color: #0F172A !important;

        font-weight: 800 !important;
    }


    /* =========================================
       BUTTONS
       ========================================= */

    .stButton > button {

        background: #0EA5E9 !important;

        color: #FFFFFF !important;

        border: none !important;

        border-radius: 9px !important;

        font-weight: 700 !important;

        padding: 0.60rem 1rem !important;

        box-shadow:
            0 4px 10px rgba(14, 165, 233, 0.18) !important;

        transition: all 0.2s ease;
    }


    .stButton > button:hover {

        background: #0284C7 !important;

        color: #FFFFFF !important;

        transform: translateY(-1px);

        box-shadow:
            0 6px 16px rgba(14, 165, 233, 0.25) !important;
    }


    /* =========================================
       TEXT INPUT
       ========================================= */

    .stTextInput input,
    .stNumberInput input {

        background: #FFFFFF !important;

        color: #0F172A !important;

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
            1px solid #0EA5E9 !important;

        box-shadow:
            0 0 0 1px #0EA5E9 !important;
    }


    /* =========================================
       SELECT BOX
       ========================================= */

    [data-baseweb="select"] > div {

        background: #FFFFFF !important;

        border:
            1px solid #CBD5E1 !important;

        border-radius: 9px !important;
    }


    [data-baseweb="select"] * {

        color: #0F172A !important;
    }


    /* =========================================
       DATAFRAME
       ========================================= */

    [data-testid="stDataFrame"] {

        background: #FFFFFF !important;

        border:
            1px solid #E2E8F0 !important;

        border-radius: 12px !important;

        overflow: hidden !important;

        box-shadow:
            0 4px 14px rgba(15, 23, 42, 0.05) !important;
    }


    /* =========================================
       DIVIDERS
       ========================================= */

    hr {

        border-color: #E2E8F0 !important;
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

def get_user_by_id(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM user WHERE user_id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()
    return user

def get_all_users():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM user")
    users = cursor.fetchall()
    conn.close()
    return users

def add_user(username, email, password, role="customer"):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM user")
    count = cursor.fetchone()[0] + 1
    user_id = f"USR{count:06d}"
    cursor.execute("""
    INSERT INTO user (user_id, username, email, password, role)
    VALUES (?, ?, ?, ?, ?)
    """, (user_id, username, email, password, role))
    conn.commit()
    conn.close()
    return True

def update_user(user_id, username=None, email=None, password=None, role=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    if username:
        cursor.execute("UPDATE user SET username=? WHERE user_id=?", (username, user_id))
    if email:
        cursor.execute("UPDATE user SET email=? WHERE user_id=?", (email, user_id))
    if password:
        cursor.execute("UPDATE user SET password=? WHERE user_id=?", (password, user_id))
    if role:
        cursor.execute("UPDATE user SET role=? WHERE user_id=?", (role, user_id))
    conn.commit()
    conn.close()
    return True

def delete_user(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM user WHERE user_id=?", (user_id,))
    conn.commit()
    conn.close()
    return True

def show_dashboard():

    apply_custom_style()

    st.title("🛠️ Admin Dashboard")

    menu = st.sidebar.selectbox(
    "Navigation",
    [
        "View All Users",
        "Add User",
        "Update User",
        "Delete User",
        "📊 Analytics"
    ]
)

    if menu == "View All Users":

        # ==============================
        # Search User
        # ==============================

        st.title("👥 User Management")

        st.subheader("🔍 Search User by ID")

        search_id = st.text_input(
            "Enter User ID",
            key="search_id",
            placeholder="Example: USR000002"
        )

        if st.button("🔍 Search", key="search_user_button"):

            if search_id:

                user = get_user_by_id(search_id)

                if user:
                    st.success("✅ User found!")

                    st.write(
                        f"**User ID:** {user[0]}"
                    )
                    st.write(
                        f"**Username:** {user[1]}"
                    )
                    st.write(
                        f"**Email:** {user[2]}"
                    )
                    st.write(
                        f"**Role:** {user[4]}"
                    )

                else:
                    st.error("❌ User not found.")

            else:
                st.warning("⚠️ Please enter a User ID.")

        st.divider()

        # ==============================
        # View All Users
        # ==============================

        st.subheader("📋 All Users")

        users = get_all_users()

        if users:

            users_df = pd.DataFrame(
                users,
                columns=[
                    "id",
                    "User ID",
                    "Username",
                    "Email",
                    "Password",
                    "Role"
                ]
            )

            # Don't display password hashes
            users_df = users_df.drop(
                columns=["id", "Password"]
            )

            st.dataframe(
                users_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("ℹ️ No users found.")

    elif menu == "Add User":
        username = st.text_input("Username")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        if st.button("Add"):
            if username and email and password:
                add_user(username, email, password)
                st.success("User added successfully!")
            else:
                st.error("Please fill all fields")

    elif menu == "Update User":
        user_id = st.text_input("User ID to Update")
        new_username = st.text_input("New Username")
        new_email = st.text_input("New Email")
        new_password = st.text_input("New Password", type="password")
        new_role = st.selectbox("New Role", ["customer", "admin", None])
        if st.button("Update"):
            update_user(user_id, new_username, new_email, new_password, new_role)
            st.success("User updated successfully!")

    elif menu == "Delete User":
        del_id = st.text_input("Enter User ID to Delete")
        if st.button("Delete"):
            delete_user(del_id)
            st.success("User deleted successfully!")

    elif menu == "📊 Analytics":
        st.subheader("📊 Analytics Dashboard")
        st.caption("Insurance Claim Management & Analytics")

        # Load submitted claims
        if not os.path.exists("predicted_claims.csv"):
            st.info("ℹ️ No claims have been submitted yet.")

        else:
            claims_df = pd.read_csv("C:\\Insurance_Claim_Prediction_Portal\\vehicle_insurance_claims_dataset.csv")

            # ==============================
            # Dashboard Summary Cards
            # ==============================

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric(
                    "👥 Total Users",
                    len(get_all_users())
                )

            with col2:
                st.metric(
                    "📋 Total Claims",
                    len(claims_df)
                )

            with col3:
                fraud_count = len(
                    claims_df[claims_df["fraud_flag"] == 1]
                )

                st.metric(
                    "🚨 Fraud Claims",
                    fraud_count
                )

            with col4:
                st.metric(
                    "💰 Avg Claim",
                    f"₹{claims_df['claim_amount'].mean():,.0f}"
                )

            st.divider()

            # ---------------------------------
            # Chart 1 - Claim Status
            # ---------------------------------

            st.subheader("📊 Claim Status Distribution")

            status_data = (
                claims_df["claim_status"]
                .value_counts()
                .reset_index()
            )

            status_data.columns = [
                "claim_status",
                "count"
            ]

            status_chart = create_chart(
                status_data,
                "claim_status:N",
                "count:Q",
                "#0EA5E9"
            )

            st.altair_chart(
                status_chart,
                use_container_width=True
            )

            # ---------------------------------
            # Chart 2 - Incident Type
            # ---------------------------------

            st.subheader("🚗 Claims by Incident Type")

            incident_data = (
                claims_df["incident_type"]
                .value_counts()
                .reset_index()
            )

            incident_data.columns = [
                "incident_type",
                "count"
            ]

            incident_chart = create_chart(
                incident_data,
                "incident_type:N",
                "count:Q",
                "#38BDF8"
            )

            st.altair_chart(
                incident_chart,
                use_container_width=True
            )

            # ---------------------------------
            # Chart 3 - Vehicle Type
            # ---------------------------------

            st.subheader("🚘 Claims by Vehicle Type")
            vehicle_data = (
                claims_df["vehicle_type"]
                .value_counts()
                .reset_index()
            )

            vehicle_data.columns = [
                "vehicle_type",
                "count"
            ]

            vehicle_chart = create_chart(
                vehicle_data,
                "vehicle_type:N",
                "count:Q",
                "#6366F1"
            )

            st.altair_chart(
                vehicle_chart,
                use_container_width=True
            )
            # ---------------------------------
            # Chart 4 - Fraud Flag
            # ---------------------------------

            st.subheader("🚨 Fraud Distribution")

            fraud_data = (
                claims_df["fraud_flag"]
                .value_counts()
                .reset_index()
            )

            fraud_data.columns = [
                "fraud_flag",
                "count"
            ]

            fraud_data["fraud_flag"] = fraud_data[
                "fraud_flag"
            ].map({
                0: "Normal Claims",
                1: "Fraud Claims"
            })

            fraud_chart = create_chart(
                fraud_data,
                "fraud_flag:N",
                "count:Q",
                "#DC2626"
            )

            st.altair_chart(
                fraud_chart,
                use_container_width=True
            )

            # ---------------------------------
            # Chart 5 - Damage Severity
            # ---------------------------------

            st.subheader("💥 Damage Severity")

            damage_data = (
                claims_df["damage_severity"]
                .value_counts()
                .reset_index()
            )

            damage_data.columns = [
                "damage_severity",
                "count"
            ]

            damage_chart = create_chart(
                damage_data,
                "damage_severity:N",
                "count:Q",
                "#F59E0B"
            )

            st.altair_chart(
                damage_chart,
                use_container_width=True
            )

            # ---------------------------------
            # Chart 6 - Claim Amount
            # ---------------------------------

            st.subheader("💰 Claim Amount by Vehicle Type")

            amount_data = (
                claims_df
                .groupby("vehicle_type")["claim_amount"]
                .mean()
                .reset_index()
            )

            amount_data.columns = [
                "vehicle_type",
                "average_claim"
            ]

            amount_chart = create_chart(
                amount_data,
                "vehicle_type:N",
                "average_claim:Q",
                "#0F172A"
            )

            st.altair_chart(
                amount_chart,
                use_container_width=True
            )

    # 🔴 Logout button
    if st.sidebar.button("Logout"):
        st.session_state.authenticated = False
        st.session_state.role = None
        st.session_state.username = None
        st.session_state.email = None
        st.rerun()