import streamlit as st
import pandas as pd
import plotly.express as px
from apis import *
import os

st.title("Biscayne Bay Water Quality Dashboard")
st.write("Explore environmental data collected from Biscayne Bay, Florida. Use the filters below to interact with the data.")
st.divider()

df = pd.read_csv("biscayneBay_waterquality.csv")

tab1, tab2, tab3, tab4 = st.tabs(
    ["Overview",
     "2D Plots",
     "D Plots",
     "NASA Astronomy Picture of the Day"]
)

with tab1:
    st.header("Overview")
    st.write("This section shows the raw dataset and basic descriptive statistics for all recorded water quality measurements.")

    st.subheader("Raw Data")
    st.dataframe(df)

    st.divider()

    st.subheader("Descriptive Statistics")
    st.write("Summary of key numerical columns including count, mean, standard deviation, and range.")
    st.dataframe(df.describe())

with tab2:
    st.header("2D Plots")
    st.write("Use the dropdowns below to customize the charts and explore relationships between variables.")

    st.subheader("Temperature Over Time")
    fig1 = px.line(df,
                   x="Time",
                   y="Temperature (c)",
                   title="Water Temperature Over Time",
                   labels={"Time": "Time", "Temperature (c)": "Temperature (°C)"})
    st.plotly_chart(fig1)

    st.subheader("Oxygen vs Temperature")
    st.write("Select a color variable to highlight patterns across different water quality indicators.")
    color_option = st.selectbox(
        "Color points by:",
        options=["pH", "Salinity (ppt)", "Turbid+ NTU"],
        key="color_select"
    )
    fig2 = px.scatter(df,
                      x="ODO mg/L",
                      y="Temperature (c)",
                      color=color_option,
                      title=f"Dissolved Oxygen vs Temperature (colored by {color_option})",
                      labels={"ODO mg/L": "Dissolved Oxygen (mg/L)", "Temperature (c)": "Temperature (°C)"})
    st.plotly_chart(fig2)

with tab3:
    st.header("3D Plots")
    st.write("This 3D scatter plot maps sensor locations by longitude, latitude, and water column depth, colored by temperature.")

    st.subheader("Spatial Water Column Depth")
    depth_min, depth_max = st.slider(
        "Filter by Total Water Column (m):",
        min_value=float(df["Total Water Column (m)"].min()),
        max_value=float(df["Total Water Column (m)"].max()),
        value=(float(df["Total Water Column (m)"].min()), float(df["Total Water Column (m)"].max()))
    )

    filtered_df = df[(df["Total Water Column (m)"] >= depth_min) & (df["Total Water Column (m)"] <= depth_max)]

    fig3 = px.scatter_3d(filtered_df,
                         x="Longitude",
                         y="Latitude",
                         z="Total Water Column (m)",
                         color="Temperature (c)",
                         title="3D Map of Water Column Depth by Location",
                         labels={"Total Water Column (m)": "Water Column (m)", "Temperature (c)": "Temperature (°C)"})
    fig3.update_scenes(zaxis_autorange="reversed")
    st.plotly_chart(fig3)

with tab4:
    st.header("NASA Astronomy Picture of the Day")
    st.write("Fetched in real time from the NASA APOD API.")
    st.divider()

    url = "https://api.nasa.gov/planetary/apod?api_key="
    response = apod_generator(url, os.getenv("NASA_API_KEY"))

    col1, col2 = st.columns([7.5, 2.5])
    with col1:
        st.subheader(response["title"])
    with col2:
        st.subheader(response["date"])
    st.image(response["hdurl"])
    st.info(response["explanation"])