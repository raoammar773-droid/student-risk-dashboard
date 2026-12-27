import streamlit as st
from database import create_database
from auth import show_auth
from views.dashboard import show_dashboard
from views.prediction import show_prediction
from views.about import show_about

st.set_page_config(
    page_title="Student Dropout Prediction",
    page_icon="🎓",
    layout="wide"
)

# Initialize database
create_database()

# Initialize session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "fullname" not in st.session_state:
    st.session_state.fullname = ""

# Authentication
if not st.session_state.logged_in:
    show_auth()

else:
    st.sidebar.title("🎓 Student Dropout Predictor")
    st.sidebar.write(f"Welcome, {st.session_state.fullname}")

    page = st.sidebar.radio(
        "Navigation",
        ["Dashboard", "Dropout Prediction", "About Project"]
    )

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.fullname = ""
        st.rerun()

    if page == "Dashboard":
        show_dashboard()

    elif page == "Dropout Prediction":
        show_prediction()

    elif page == "About Project":
        show_about()