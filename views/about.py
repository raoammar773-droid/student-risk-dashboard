import streamlit as st
import ui

PAGE = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');
.about, .about * { font-family: 'Poppins', sans-serif; }
.about { color: #1E1B4B; line-height: 1.7; }
.hero { background: linear-gradient(110deg, #4338CA, #7C3AED, #DB2777);
        padding: 34px; border-radius: 22px; }
.hero h1, .hero p { color: #fff !important; margin: 0; padding: 0; }
.grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 16px; margin-top: 18px; }
.box { background: #fff; padding: 20px 24px; border-radius: 16px;
       border-top: 6px solid var(--c); box-shadow: 0 8px 22px #4338ca22; }
.box h3 { color: var(--c) !important; margin: 0 0 8px; padding: 0; }
.note { background: #FEF3C7; color: #78350F; padding: 14px 20px;
        border-radius: 12px; margin-top: 18px; }
</style>
<div class="about">
<div class="hero"><h1>🎓 Student Dropout Risk Prediction System</h1>
<p>Helping universities notice struggling students early and support them in time.</p></div>
<div class="grid">
<div class="box" style="--c:#4338CA"><h3>💡 Overview</h3>
This project studies student data such as attendance, GPA, study hours, failed courses and tuition status to estimate the risk of dropping out.</div>
<div class="box" style="--c:#DB2777"><h3>🎯 Objectives</h3>
Analyze academic performance, find risk factors, show data through charts and build a base for a future machine learning model.</div>
<div class="box" style="--c:#0F9D76"><h3>✨ Features</h3>
Secure signup and login, an interactive dashboard, status filters, charts and a dropout risk prediction form.</div>
<div class="box" style="--c:#B45309"><h3>🛠️ Technology</h3>
Python, Streamlit, Pandas, Matplotlib, Altair, SQLite and bcrypt.</div>
<div class="box" style="--c:#7C3AED"><h3>🤖 Machine learning plan</h3>
This is a classification problem. Next steps are data preprocessing, exploratory analysis, model training and evaluation.</div>
<div class="box" style="--c:#0369A1"><h3>📚 Dataset</h3>
The proposed dataset is the UCI Student Dropout and Academic Success dataset, for future analysis and model training.</div>
</div>
<div class="note">Assignment 2 version: the dashboard and predictions use sample data and simulated results.</div>
</div>
"""

def show_about():
    ui.apply_style()
    st.html(PAGE)
