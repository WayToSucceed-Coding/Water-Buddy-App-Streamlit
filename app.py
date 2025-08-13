import streamlit as st

st.set_page_config(page_title="Water Buddy", page_icon="💧")

st.title("Water Buddy")
st.markdown("""
**Stay hydrated!**  
Enter your details below to find out how much water you should drink in a day.
""")

age = st.number_input("Enter your age (years)", min_value=1, max_value=120)
weight = st.number_input("Enter your weight (kg)", min_value=1, max_value=200)

water_ml = weight * 35
water_liters = water_ml / 1000

st.subheader("Your Daily Water Need")
st.markdown(f"You should drink **{water_liters} liters** of water every day. 💧")


