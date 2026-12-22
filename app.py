import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# Page Configuration
st.set_page_config(page_title="Smart BMI & Health Calculator", page_icon="⚖️", layout="centered")

# Hide default Streamlit menu and footer for a cleaner app look
hide_st_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
"""
st.markdown(hide_st_style, unsafe_allow_html=True)

# Title & Description
st.title("⚖️ Smart BMI & Calorie Calculator")
st.write("Track your Body Mass Index, ideal weight range, and daily calorie needs.")
st.divider()

# 1. User Basic Info
col_name, col_age, col_gender = st.columns([2, 1, 1])

with col_name:
    user_name = st.text_input("Your Name:", placeholder="e.g., Ram")

with col_age:
    age = st.number_input("Age (Years):", min_value=1, max_value=120, value=25)

with col_gender:
    gender = st.selectbox("Gender:", ["Male", "Female"])

# 2. Height Unit Toggle & Inputs
unit = st.radio("Select Height Unit:", ["Feet & Inches", "Centimeters (cm)"], horizontal=True)

col1, col2 = st.columns(2)

with col1:
    weight = st.number_input("Weight (kg):", min_value=1.0, max_value=300.0, value=65.0, step=0.5)
    activity_level = st.selectbox(
        "Activity Level:",
        [
            "Sedentary (little or no exercise)",
            "Lightly active (1-3 days/week)",
            "Moderately active (3-5 days/week)",
            "Very active (6-7 days/week)",
            "Extra active (physical job / intense training)",
        ],
    )

with col2:
    if unit == "Feet & Inches":
        st.write("Height:")
        h_col1, h_col2 = st.columns(2)
        with h_col1:
            height_feet = st.number_input("Feet:", min_value=1, max_value=8, value=5)
        with h_col2:
            height_inches = st.number_input("Inches:", min_value=0, max_value=11, value=6)
        height_meters = ((height_feet * 12) + height_inches) * 0.0254
        height_cm = height_meters * 100
        height_display = f"{height_feet}' {height_inches}\""
    else:
        height_cm = st.number_input("Height (cm):", min_value=50.0, max_value=250.0, value=168.0, step=0.5)
        height_meters = height_cm / 100
        height_display = f"{height_cm:.1f} cm"

# Activity multipliers for TDEE
activity_multipliers = {
    "Sedentary (little or no exercise)": 1.2,
    "Lightly active (1-3 days/week)": 1.375,
    "Moderately active (3-5 days/week)": 1.55,
    "Very active (6-7 days/week)": 1.725,
    "Extra active (physical job / intense training)": 1.9,
}

# 3. Calculate Button
if st.button("Calculate My Health Metrics", type="primary", use_container_width=True):
    name = user_name.strip() if user_name.strip() else "User"

    # BMI Calculation
    bmi = weight / (height_meters ** 2)
    min_ideal_weight = 18.5 * (height_meters ** 2)
    max_ideal_weight = 24.9 * (height_meters ** 2)

    # BMR Calculation (Mifflin-St Jeor Equation)
    if gender == "Male":
        bmr = (10 * weight) + (6.25 * height_cm) - (5 * age) + 5
    else:
        bmr = (10 * weight) + (6.25 * height_cm) - (5 * age) - 161

    tdee = bmr * activity_multipliers[activity_level]

    # Determine Category & Tips
    if bmi < 18.5:
        category = "Underweight"
        bar_color = "#3498db"
        tip = "💡 **Health Tips:** Your weight is below the ideal range. Focus on a protein-rich, nutrient-dense diet and strength training."
    elif 18.5 <= bmi < 25:
        category = "Normal (Ideal Weight)"
        bar_color = "#2ecc71"
        tip = "🎉 **Congratulations!** Your weight is within the ideal range. Maintain it with regular exercise and a balanced diet."
    elif 25 <= bmi < 30:
        category = "Overweight"
        bar_color = "#f39c12"
        tip = "💡 **Health Tips:** Increase daily physical activity (like brisk walking) and cut back on sugary drinks and fried foods."
    else:
        category = "Obese"
        bar_color = "#e74c3c"
        tip = "💡 **Health Tips:** Consider consulting a doctor or nutritionist to build a safe, personalized diet and exercise plan."

    st.divider()
    st.subheader(f"Results for **{name}** ({age} yrs, {gender})")

    # Top Summary Metrics
    m1, m2, m3 = st.columns(3)
    m1.metric("BMI Score", f"{bmi:.2f}", category)
    m2.metric("Ideal Weight Range", f"{min_ideal_weight:.1f} - {max_ideal_weight:.1f} kg")
    m3.metric("Daily Maintenance", f"{tdee:,.0f} kcal")

    # Plotly BMI Gauge Chart
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=bmi,
            title={"text": f"BMI Gauge — {category}", "font": {"size": 20}},
            number={"suffix": " BMI", "valueformat": ".2f"},
            gauge={
                "axis": {"range": [10, 40], "tickwidth": 1},
                "bar": {"color": bar_color, "thickness": 0.25},
                "bgcolor": "white",
                "steps": [
                    {"range": [10, 18.5], "color": "#d6eaf8"},   # Underweight
                    {"range": [18.5, 25], "color": "#d5f5e3"},   # Normal
                    {"range": [25, 30], "color": "#fdebd0"},     # Overweight
                    {"range": [30, 40], "color": "#fadbd8"},     # Obese
                ],
                "threshold": {
                    "line": {"color": "black", "width": 3},
                    "thickness": 0.8,
                    "value": bmi,
                },
            },
        )
    )
    fig.update_layout(height=300, margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig, use_container_width=True)

    # Category Banner & Tips
    if bmi < 18.5 or (25 <= bmi < 30):
        st.warning(f"**Category:** {category}")
    elif 18.5 <= bmi < 25:
        st.success(f"**Category:** {category}")
        st.balloons()
    else:
        st.error(f"**Category:** {category}")
    st.info(tip)

    # BMR & Calorie Breakdown
    st.subheader("🔥 Daily Calorie Breakdown (TDEE)")
    c1, c2, c3 = st.columns(3)
    c1.metric("BMR (At Rest)", f"{bmr:,.0f} kcal/day")
    c2.metric("Mild Weight Loss (-0.5 kg/wk)", f"{max(1200, tdee - 500):,.0f} kcal/day")
    c3.metric("Mild Weight Gain (+0.5 kg/wk)", f"{tdee + 500:,.0f} kcal/day")

    # Downloadable CSV Report
    data = {
        "Name": [name],
        "Age": [age],
        "Gender": [gender],
        "Weight (kg)": [weight],
        "Height": [height_display],
        "BMI Score": [round(bmi, 2)],
        "Category": [category],
        "Ideal Weight Min (kg)": [round(min_ideal_weight, 1)],
        "Ideal Weight Max (kg)": [round(max_ideal_weight, 1)],
        "BMR (kcal/day)": [round(bmr)],
        "Daily Maintenance Calories (kcal/day)": [round(tdee)],
        "Weight Loss Target (kcal/day)": [round(max(1200, tdee - 500))],
        "Weight Gain Target (kcal/day)": [round(tdee + 500)],
    }
    df = pd.DataFrame(data)
    csv = df.to_csv(index=False).encode("utf-8")

    st.markdown("---")
    st.download_button(
        label="📥 Download Complete Health Report (CSV)",
        data=csv,
        file_name=f"{name}_Health_Report.csv",
        mime="text/csv",
        use_container_width=True,
    )