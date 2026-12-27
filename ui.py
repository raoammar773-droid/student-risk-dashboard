import altair as alt
import streamlit as st

COLORS = {"Graduate": "#0F9D76", "Dropout": "#E5484D", "Enrolled": "#F5A524"}

CSS = """
<style>
.stApp { background: #F5F6FF; }
[data-testid="stSidebar"] { background: linear-gradient(180deg, #312E81, #6D28D9); }
[data-testid="stSidebar"] :is(h1, h2, h3, p, label, span) { color: #fff; }
[data-testid="stSidebar"] button { background: #E5484D; border: 0; }
.banner { background: linear-gradient(100deg, #4338CA, #7C3AED, #DB2777);
          padding: 28px 32px; border-radius: 18px; margin-bottom: 18px; }
.banner h1 { color: #fff; margin: 0; padding: 0; }
.banner p { color: #fff; margin: 6px 0 0; }
.card { padding: 18px 20px; border-radius: 14px; color: #fff; margin-bottom: 12px; }
.card b { display: block; font-size: 2.2rem; }
</style>
"""

def apply_style():
    st.markdown(CSS, unsafe_allow_html=True)

def banner():
    st.markdown('<div class="banner"><h1>📊 Student Dropout Dashboard</h1>'
                '<p>University student dropout risk analytics</p></div>',
                unsafe_allow_html=True)

def cards(df):
    items = [
        ("Total students", len(df), "#4338CA"),
        ("Graduated", int((df["Status"] == "Graduate").sum()), "#0B7A5C"),
        ("Dropouts", int((df["Status"] == "Dropout").sum()), "#C62A2F"),
        ("Average GPA", f"{df['GPA'].mean():.2f}" if len(df) else "-", "#B45309"),
    ]
    for col, (label, value, color) in zip(st.columns(4), items):
        col.markdown(f'<div class="card" style="background:{color}">{label}<b>{value}</b></div>',
                     unsafe_allow_html=True)

def charts(df):
    color = alt.Color("Status:N", scale=alt.Scale(domain=list(COLORS), range=list(COLORS.values())))
    left, right = st.columns(2)
    left.subheader("Students by status")
    left.altair_chart(alt.Chart(df).mark_arc(innerRadius=70).encode(
        theta="count()", color=color, tooltip=["Status", "count()"]),
        )
    right.subheader("Attendance vs GPA")
    right.altair_chart(alt.Chart(df).mark_circle(size=80, opacity=0.7).encode(
        x="Attendance:Q", y="GPA:Q", color=color,
        tooltip=["Student", "Attendance", "GPA", "Status"]),
        )

def table(df):
    def paint(status):
        return f"background-color: {COLORS.get(status, '#ffffff')}33; font-weight: 600"
    st.subheader("Student records")
    st.dataframe(df.style.map(paint, subset=["Status"]).format({"GPA": "{:.1f}"}),
hide_index=True)
LOGIN_CSS = """
<style>
.stApp { background: linear-gradient(135deg, #4338CA, #7C3AED, #DB2777); }
[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 620px; background: #fff; border-radius: 24px;
                   padding: 40px; margin-top: 50px; }
.block-container :is(h1, h2, h3) { color: #312E81; text-align: center; }
.block-container label p { color: #312E81; font-weight: 600; }
[data-baseweb="input"], [data-baseweb="base-input"] { background: #EEF0FF; }
[data-baseweb="input"] input { color: #1E1B4B; }
.stButton button { width: 100%; border: 0; border-radius: 12px;
                   background: linear-gradient(90deg, #6D28D9, #DB2777); }
.stButton button p { color: #fff; font-weight: 700; }
</style>
"""

def login_style():
    st.markdown(LOGIN_CSS, unsafe_allow_html=True)
    
PREDICT_CSS = """
<style>
.stApp h1 { background: linear-gradient(100deg, #4338CA, #7C3AED, #DB2777);
            color: #fff; padding: 24px 30px; border-radius: 18px; }
[data-testid="stForm"] { background: #fff; border: 0; border-top: 8px solid #7C3AED;
            border-radius: 18px; padding: 26px;
            box-shadow: 0 8px 24px rgba(79, 70, 229, 0.18); }
[data-testid="stForm"] label p { color: #312E81; font-weight: 700; }
[data-testid="stForm"] button { width: 100%; border: 0; border-radius: 12px;
            background: linear-gradient(90deg, #6D28D9, #DB2777); }
[data-testid="stForm"] button p { color: #fff; font-weight: 700; }
</style>
"""

def predict_style():
    apply_style()
    st.markdown(PREDICT_CSS, unsafe_allow_html=True)