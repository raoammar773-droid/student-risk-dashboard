import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import ui


def bar_chart(df, column, ylabel, top):
    avg = df.groupby("Status")[column].mean()
    fig, ax = plt.subplots()
    ax.bar(avg.index, avg.values, color=[ui.COLORS.get(s, "#6D28D9") for s in avg.index])
    ax.set_ylabel(ylabel)
    ax.set_ylim(0, top)
    ax.spines[["top", "right"]].set_visible(False)
    st.pyplot(fig)
    plt.close(fig)


def show_dashboard():

    ui.apply_style()
    ui.banner()

    # Data CSV file se load hota hai
    df = pd.read_csv("data/students.csv")

    # Filters
    selected_status = st.selectbox(
        "Filter by Student Status",
        ["All", "Graduate", "Dropout", "Enrolled"]
    )

    filtered_df = df.copy()

    if selected_status != "All":
        filtered_df = df[df["Status"] == selected_status]

    # Cards, charts aur table
    ui.cards(filtered_df)
    ui.charts(filtered_df)
    ui.table(filtered_df)

    # GPA aur Attendance charts
    left, right = st.columns(2)

    with left:
        st.subheader("GPA Analysis")
        bar_chart(filtered_df, "GPA", "Average GPA", 4)

    with right:
        st.subheader("Attendance Analysis")
        bar_chart(filtered_df, "Attendance", "Average Attendance (%)", 100)
