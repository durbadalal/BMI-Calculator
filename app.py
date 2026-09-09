import streamlit as st
import pandas as pd

# পেজ কনফিগারেশন
st.set_page_config(page_title="Smart BMI Calculator", page_icon="⚖️", layout="centered")

# মূল শিরোনাম ও বিবরণ
st.title("⚖️ Smart BMI Calculator")
st.write("Please fill in the following information to ensure accurate tracking of your health")

st.divider()

# ১. ব্যবহারকারীর বেসিক তথ্য
col_name, col_age = st.columns([2, 1])

with col_name:
    user_name = st.text_input("Write Your Name:", placeholder="Like: Ram")

with col_age:
    age = st.number_input("Year:", min_value=1, max_value=120, value=25)

# ২. ওজন ও উচ্চতার ইনপুট (দুই কলামে সাজানো)
col1, col2 = st.columns(2)

with col1:
    weight = st.number_input("Weight (Kg):", min_value=1.0, max_value=300.0, value=65.0, step=0.5)

with col2:
    st.write("Height:")
    height_feet = st.number_input("Feet:", min_value=1, max_value=8, value=5)
    height_inches = st.number_input("Inch:", min_value=0, max_value=11, value=6)

# ৩. হিসাব করার বোতাম
if st.button("Calculate Your BMI", type="primary", use_container_width=True):
    name = user_name.strip() if user_name.strip() else "User"
    
    # উচ্চতাকে মিটারে রূপান্তর
    total_inches = (height_feet * 12) + height_inches
    height_meters = total_inches * 0.0254
    
    # BMI হিসাব
    bmi = weight / (height_meters ** 2)
    
    # আদর্শ ওজন (Ideal Weight Range) হিসাব: BMI 18.5 থেকে 24.9 এর মধ্যে
    min_ideal_weight = 18.5 * (height_meters ** 2)
    max_ideal_weight = 24.9 * (height_meters ** 2)
    
    st.divider()
    st.subheader(f"Hello **{name}** (Age: {age}), Your BMI Score: **{bmi:.2f}**")
    
    # ফলাফল, কালার হাইলাইট ও স্বাস্থ্য টিপস
    if bmi < 18.5:
        category = "Underweight"
        st.warning(f"**Category:** {category}")
        st.info("💡 **Health Tips:** Your weight is below the ideal range. Maintain a protein-rich diet and a nutritious meal plan.")
    elif 18.5 <= bmi < 25:
        category = "Ideal Weight (Normal)"
        st.success(f"**Category:** {category}")
        st.balloons()
        st.info("🎉 **Congratulation!** Your weight is within the ideal range. Maintain it by exercising regularly and following a balanced diet.")
    elif 25 <= bmi < 30:
        category = "Overweight"
        st.warning(f"**Category:** {category}")
        st.info("💡 **Health Tips:** Walk regularly or increase physical activity, and avoid excessive sweets and fried foods.")
    else:
        category = "Obese"
        st.error(f"**Category:** {category}")
        st.info("💡 **Health Tips:** Consult a Nutritionist or doctor to create a personalized diet and exercise plan.")

    # আদর্শ ওজনের মেট্রিকস
    st.markdown("---")
    st.markdown(f"🎯 **আপনার আদর্শ ওজনসীমা:** **{min_ideal_weight:.1f} কেজি** থেকে **{max_ideal_weight:.1f} কেজি**")

    # রিপোর্ট ডাউনলোড অপশন
    data = {
        "Name": [name],
        "Age": [age],
        "Weight (Kg)": [weight],
        "Height": [f"{height_feet}' {height_inches}\""],
        "BMI Score": [round(bmi, 2)],
        "Condition": [category]
    }
    df = pd.DataFrame(data)
    csv = df.to_csv(index=False).encode('utf-8')
    
    st.download_button(
        label="📥 Download the Results Report (CSV)",
        data=csv,
        file_name=f"{name}_BMI_Report.csv",
        mime="text/csv"
    )