import streamlit as st
import plotly.express as px
import pandas as pd

data = {
    "Ages": [14, 15, 16, 17, 18, 19],
    "Milligrams": [100, 105, 110, 115, 120, 125],
    "Caloric Intake": [1800, 2000, 2200, 2600, 3000, 3200],
    "Steps per Day": [10000, 11000, 12000, 13000, 14000, 15000]
}

df = pd.DataFrame(data)

st.header("Wellness App")

# Slider
selected_age = st.slider("Select your age:", 14, 19, 16)

# Filter
filtered_df = df[df["Ages"] == selected_age]

# Extract values
mg = int(filtered_df["Milligrams"].values[0])
cal = int(filtered_df["Caloric Intake"].values[0])
steps = int(filtered_df["Steps per Day"].values[0])

st.subheader(f"Recommended for age {selected_age}")

# Display recommendations
col1, col2, col3 = st.columns(3)

col1.metric("Caffeine (mg)", mg)
col2.metric("Calories", cal)
col3.metric("Steps/day", steps)

st.divider()

# Charts (highlight selected age)
df["Selected"] = df["Ages"] == selected_age

fig1 = px.bar(df, x="Ages", y="Milligrams", color="Selected",
              title="Caffeine (mg)",
              color_discrete_map={True: "pink", False: "lightblue"})
st.plotly_chart(fig1)

fig2 = px.bar(df, x="Ages", y="Caloric Intake", color="Selected",
              title="Calories",
              color_discrete_map={True: "#7DB1D7", False: "#CFF8F8"})
st.plotly_chart(fig2)

fig3 = px.bar(df, x="Ages", y="Steps per Day", color="Selected",
              title="Steps",
              color_discrete_map={True: "#6F87C4", False: "#A082A5"})
st.plotly_chart(fig3)