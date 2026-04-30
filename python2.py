import streamlit as st
import plotly.express as px
import pandas as pd

# Age-based recommendation data
age_data = {
    "Ages": [14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30],
    "Recommended_mg": [100, 102, 105, 110, 120, 125, 130, 135, 140, 145, 150, 155, 180, 200, 220, 240, 280]
}
age_df = pd.DataFrame(age_data)

# Energy drink data
drink_data = {
    "Drink": ["Monster Energy", "Redbull", "Celsius", "Bang", "C4", "Ghost", "Fast Twitch", "Alani"],
    "Caffeine": [160, 80, 200, 30, 200, 200, 200, 200]
}
drink_df = pd.DataFrame(drink_data)

st.header("Energy Drink Tracker")

# Age slider
selected_age = st.slider("Select your age:", 14, 30, 22)

# Get recommended caffeine for age
rec_mg = int(age_df[age_df["Ages"] == selected_age]["Recommended_mg"].values[0])

st.subheader(f"Recommended caffeine for age {selected_age}: {rec_mg} mg")

# Sidebar dropdown
selected_drink = st.sidebar.selectbox(
    "Select Energy Drink",
    drink_df["Drink"]
)

# Get selected drink caffeine
drink_mg = int(drink_df[drink_df["Drink"] == selected_drink]["Caffeine"].values[0])

# Comparison logic
difference = drink_mg - rec_mg

col1, col2 = st.columns(2)
col1.metric("Drink Caffeine (mg)", drink_mg)
col2.metric("Recommended Limit (mg)", rec_mg)

# Warning / feedback
if drink_mg > rec_mg:
    st.error(f"⚠️ This exceeds your recommended limit by {difference} mg")
else:
    st.success("✅ This drink is within your recommended limit")
# Visualization
compare_df = pd.DataFrame({
    "Category": ["Recommended", selected_drink],
    "Caffeine": [rec_mg, drink_mg]
})

fig = px.bar(
    compare_df,
    x="Category",
    y="Caffeine",
    color="Category",
    title="Caffeine Comparison"
)

st.plotly_chart(fig)