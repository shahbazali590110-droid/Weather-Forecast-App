%%writefile app.py

import streamlit as st
import requests
import os

st.set_page_config(
    page_title="Weather Forecast App",
    page_icon="🌦️",
    layout="wide"
)

st.title("🌦️ Weather Forecast Application")
st.write("Check current weather and 5-day forecast of any city.")

try:
    API_KEY = st.secrets["OPENWEATHER_API_KEY"]
except Exception:
    API_KEY = os.getenv("OPENWEATHER_API_KEY", "")

city = st.text_input("Enter City Name", "Islamabad")

if st.button("Get Weather"):
    if not API_KEY:
        st.error("Please configure your OpenWeather API key.")
    else:
        url = "https://api.openweathermap.org/data/2.5/weather"

        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }

        response = requests.get(url, params=params)

        if response.status_code == 200:
            data = response.json()

            st.success(f"Weather in {data['name']}")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Temperature",
                    f"{data['main']['temp']} °C"
                )

            with col2:
                st.metric(
                    "Humidity",
                    f"{data['main']['humidity']}%"
                )

            with col3:
                st.metric(
                    "Wind Speed",
                    f"{data['wind']['speed']} m/s"
                )

            st.subheader("Current Weather Condition")
            st.write(data["weather"][0]["description"].title())

            icon = data["weather"][0]["icon"]
            st.image(
                f"https://openweathermap.org/img/wn/{icon}@2x.png",
                width=100
            )

            # Five-day forecast
            st.subheader("📅 5-Day Weather Forecast")

            forecast_url = "https://api.openweathermap.org/data/2.5/forecast"

            forecast_response = requests.get(
                forecast_url,
                params=params
            )

            if forecast_response.status_code == 200:
                forecast_data = forecast_response.json()

                daily_forecasts = [
                    item for item in forecast_data["list"]
                    if "12:00:00" in item["dt_txt"]
                ]

                if daily_forecasts:
                    cols = st.columns(len(daily_forecasts))

                    for col, day in zip(cols, daily_forecasts):
                        with col:
                            st.write(day["dt_txt"].split()[0])
                            st.metric(
                                "Temperature",
                                f"{day['main']['temp']} °C"
                            )
                            st.write(
                                day["weather"][0]["description"].title()
                            )
                else:
                    st.info("Forecast data is not available yet.")

            else:
                st.warning("Could not load forecast.")

        else:
            st.error("City not found! Please enter a valid city name.")

st.divider()
st.caption("Weather Forecast App | Developed using Python and Streamlit")
