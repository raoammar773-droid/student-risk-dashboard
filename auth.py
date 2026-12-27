import streamlit as st
import bcrypt
from database import register_user, get_user
import ui

def show_auth():
    ui.login_style()
    st.title("🎓 Student Dropout Risk Prediction")
    st.subheader("User Authentication")

    tab1, tab2 = st.tabs(["Login", "Signup"])

    # LOGIN
    with tab1:
        st.subheader("Login to Your Account")

        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")

        if st.button("Login", key="login_btn"):

            if not username or not password:
                st.error("Please enter username and password.")

            elif len(password.encode()) > 72:
                st.error("Invalid username or password.")

            else:
                user = get_user(username)

                if user:
                    fullname, db_username, hashed_password = user

                    if bcrypt.checkpw(
                        password.encode(),
                        hashed_password.encode()
                    ):
                        st.session_state.logged_in = True
                        st.session_state.fullname = fullname
                        st.success("Login successful!")
                        st.rerun()

                    else:
                        st.error("Invalid username or password.")

                else:
                    st.error("Invalid username or password.")

    # SIGNUP
    with tab2:
        st.subheader("Create New Account")

        fullname = st.text_input("Full Name", key="signup_fullname")
        new_username = st.text_input("Choose Username", key="signup_username")
        new_password = st.text_input(
            "Choose Password", type="password", key="signup_password"
        )
        confirm_password = st.text_input(
            "Confirm Password", type="password", key="confirm_password"
        )

        if st.button("Signup", key="signup_btn"):

            if not fullname or not new_username or not new_password or not confirm_password:
                st.error("All fields are required.")

            elif len(new_password.encode()) > 72:
                st.error("Password is too long.")

            elif len(new_password) < 6:
                st.error("Password must be at least 6 characters.")

            elif new_password != confirm_password:
                st.error("Passwords do not match.")

            else:
                hashed = bcrypt.hashpw(
                    new_password.encode(),
                    bcrypt.gensalt()
                ).decode()

                success = register_user(
                    fullname,
                    new_username,
                    hashed
                )

                if success:
                    st.success("Account created successfully! Please login.")
                else:
                    st.error("Username already exists.")