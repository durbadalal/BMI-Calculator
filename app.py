import streamlit as st

st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚖️",
    layout="centered"
)

# Custom CSS for UI styling
st.markdown("""
    <style>
    .main-title {
        text-align: center;
        color: #1E88E5;
        font-weight: 700;
        margin-bottom: 10px;
    }
    .sub-title {
        text-align: center;
        color: #555555;
        font-size: 1.1rem;
        margin-bottom: 25px;
    }
    .result-card {
        padding: 20px;
        border-radius: 12px;
        background-color: #f8f9fa;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

def calculate_bmi(weight_kg, height_m):
    """Calculate BMI given weight in kg and height in meters."""
    if height_m <= 0:
        return 0
    return round(weight_kg / (height_m ** 2), 2)

def get_bmi_category(bmi):
    """Return BMI category, color, description, and advice."""
    if bmi < 18.5:
        return (
            "Underweight (কম ওজন)",
            "#FFC107",
            "⚠️ আপনার ওজন স্বাভাবিকের চেয়ে কম। পুষ্টিকর খাবার গ্রহণ করুন ও পর্যাপ্ত বিশ্রাম নিন।"
        )
    elif 18.5 <= bmi < 25.0:
        return (
            "Normal Weight (স্বাভাবিক ওজন)",
            "#2ECC71",
            "🎉 অভিনন্দন! আপনার ওজন একদম সঠিক এবং আদর্শ সীমার মধ্যে রয়েছে।"
        )
    elif 25.0 <= bmi < 30.0:
        return (
            "Overweight (অতিরিক্ত ওজন)",
            "#E67E22",
            "⚠️ আপনার ওজন স্বাভাবিকের চেয়ে বেশি। নিয়মিত ব্যায়াম ও সুষম খাদ্যাভ্যাস গড়ে তুলুন।"
        )
    else:
        return (
            "Obesity (স্থূলতা)",
            "#E74C3C",
            "🚨 অত্যন্ত সতর্ক হোন! আপনার স্থূলতার মাত্রা বেশি। ডাক্তারের পরামর্শ নিন এবং ওজন নিয়ন্ত্রণে মনোযোগ দিন।"
        )

st.markdown("<h1 class='main-title'>⚖️ BMI Calculator</h1>", unsafe_allow_html=True)
st.markdown("<p class='sub-title'>আপনার উচ্চতা ও ওজন দিয়ে স্বাস্থ্যগত অবস্থা পরীক্ষা করুন</p>", unsafe_allow_html=True)

st.divider()

# Input layout with tabs or columns
col1, col2 = st.columns(2)

with col1:
    gender = st.selectbox("লিঙ্গ নির্বাচন করুন (Gender)", ["পুরুষ (Male)", "নারী (Female)", "অন্যান্য (Other)"])
    age = st.number_input("বয়স (Age)", min_value=1, max_value=120, value=25)

with col2:
    weight = st.number_input("ওজন (Weight in kg)", min_value=1.0, max_value=300.0, value=65.0, step=0.5)

# Height Unit Selection
height_unit = st.radio("উচ্চতার একক নির্বাচন করুন:", ["সেন্টিমিটার (cm)", "ফুট ও ইঞ্চি (feet/inches)"], horizontal=True)

height_m = 0.0

if height_unit == "সেন্টিমিটার (cm)":
    height_cm = st.number_input("উচ্চতা (Height in cm)", min_value=50.0, max_value=250.0, value=170.0, step=0.5)
    height_m = height_cm / 100.0
else:
    col_feet, col_inch = st.columns(2)
    with col_feet:
        feet = st.number_input("ফুট (Feet)", min_value=1, max_value=8, value=5)
    with col_inch:
        inches = st.number_input("ইঞ্চি (Inches)", min_value=0.0, max_value=11.9, value=7.0, step=0.5)
    
    total_inches = (feet * 12) + inches
    height_m = total_inches * 0.0254

st.markdown("<br>", unsafe_allow_html=True)

if st.button("⚖️ BMI হিসাব করুন", use_container_width=True, type="primary"):
    if height_m > 0:
        bmi = calculate_bmi(weight, height_m)
        category, color, advice = get_bmi_category(bmi)
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f"""
            <div style="text-align: center; border: 2px solid {color}; border-radius: 12px; padding: 20px; background-color: #FAFAFA;">
                <h3 style="margin: 0; color: #333;">আপনার BMI স্কোর:</h3>
                <h1 style="font-size: 3rem; color: {color}; margin: 10px 0;">{bmi} kg/m²</h1>
                <h3 style="color: {color}; margin: 0;">বিভাগ: {category}</h3>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Display Message Box
        if bmi < 18.5:
            st.warning(advice)
        elif 18.5 <= bmi < 25.0:
            st.success(advice)
        elif 25.0 <= bmi < 30.0:
            st.warning(advice)
        else:
            st.error(advice)

        st.markdown("### 📊 BMI এর মানসমূহ:")
        st.markdown("""
        - **১৮.৫ এর কম**: কম ওজন (Underweight)
        - **১৮.৫ - ২৪.৯**: স্বাভাবিক ওজন (Normal)
        - **২৫.০ - ২৯.৯**: অতিরিক্ত ওজন (Overweight)
        - **৩০.০ বা তার বেশি**: স্থূলতা (Obese)
        """)