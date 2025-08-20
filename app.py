import streamlit as st
import pandas as pd

st.title("📋 HR Management Agent")

st.write("Track performance, leave, and promotion readiness.")

# Manual Entry
name = st.text_input("Employee Name")
performance = st.slider("Performance Rating (1=Low, 5=High)", 1, 5, 3)
leave_days = st.number_input("Leave Days Taken This Year", min_value=0, step=1)
years = st.number_input("Years in Company", min_value=0, step=1)

if st.button("Analyze Employee"):
    st.subheader(f"HR Analysis for {name if name else 'Employee'}")

    if performance >= 4 and years >= 3:
        st.write("⭐ Promotion Candidate")
    elif performance <= 2:
        st.write("⚠️ Needs Training/Support")
    elif leave_days > 20:
        st.write("⚠️ Leave Usage High (Review needed)")
    else:
        st.write("✅ Stable Employee")

# Bulk Upload
st.subheader("Upload Employee Data (CSV)")
uploaded_file = st.file_uploader("Upload file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    def hr_analysis(row):
        if row["Performance"] >= 4 and row["Years"] >= 3:
            return "Promotion Candidate"
        elif row["Performance"] <= 2:
            return "Needs Training"
        elif row["LeaveDays"] > 20:
            return "Review Leave Usage"
        else:
            return "Stable"

    df["HR_Analysis"] = df.apply(hr_analysis, axis=1)
    st.dataframe(df)

    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("Download HR Report", data=csv, file_name="hr_report.csv")
