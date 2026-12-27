import streamlit as st
import ui

def show_prediction():
    ui.predict_style()
    st.title("🎯 Student Dropout Risk Prediction")
    st.write("Enter student academic details to estimate dropout risk.")

    with st.form("prediction_form"):

        col1, col2 = st.columns(2)

        with col1:
            attendance = st.slider(
                "Attendance (%)",
                0, 100, 75
            )

            gpa = st.slider(
                "Previous GPA",
                0.0, 4.0, 2.5, 0.1
            )

            study_hours = st.slider(
                "Daily Study Hours",
                0, 12, 3
            )

        with col2:
            failed_courses = st.number_input(
                "Failed Courses",
                0, 20, 0
            )

            tuition_status = st.selectbox(
                "Tuition Fee Status",
                ["Paid", "Unpaid"]
            )

            semester = st.selectbox(
                "Current Semester",
                list(range(1, 9))
            )

        submit = st.form_submit_button("Predict Dropout Risk")

    if submit:

        # Demo rule-based prediction (not a trained ML model)
        score = 0

        if attendance < 60:
            score += 2
        elif attendance < 75:
            score += 1

        if gpa < 2.0:
            score += 2
        elif gpa < 2.5:
            score += 1

        if study_hours < 2:
            score += 1

        if failed_courses >= 3:
            score += 2
        elif failed_courses >= 1:
            score += 1

        if tuition_status == "Unpaid":
            score += 1

        if score >= 5:
            risk = "High Risk"
        elif score >= 3:
            risk = "Medium Risk"
        else:
            risk = "Low Risk"

        st.subheader("Prediction Result")

        if risk == "High Risk":
            st.error(f"⚠️ {risk}")

        elif risk == "Medium Risk":
            st.warning(f"⚠️ {risk}")

        else:
            st.success(f"✅ {risk}")

        st.write(f"**Risk Score:** {score}/8")
        st.info("This is a simulated prediction for Assignment 2. No machine learning model has been trained yet.")
