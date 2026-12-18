import streamlit as st
import requests
import os
from datetime import date

st.set_page_config(
    page_title="Weather Forecast App",
    page_icon="🌦️",
    layout="wide"
)

# =================================
# BACKGROUND AND STYLE
# =================================

st.markdown(
    """
    <style>
    /* Sky gradient background */
    .stApp {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 50%, #6dd5fa 100%);
        background-attachment: fixed;
    }

    /* Transparent top bar so the gradient shows through */
    [data-testid="stHeader"] {
        background: transparent;
    }

    /* White text on the gradient */
    .stApp h1,
    .stApp h2,
    .stApp h3,
    .stApp .stMarkdown p,
    .stApp label p,
    .stApp [data-testid="stMetricLabel"] *,
    .stApp [data-testid="stMetricValue"],
    .stApp [data-testid="stCaptionContainer"],
    .stApp .stTabs [data-baseweb="tab"] p {
        color: #ffffff;
    }

    /* Alert boxes keep a light background with dark text */
    .stApp [data-testid="stAlert"] {
        background: rgba(255, 255, 255, 0.92);
    }
    .stApp [data-testid="stAlert"] * {
        color: #0b1f3a !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🌦️ Weather Forecast Application")
st.write("Check current weather and 5-day forecast of any city.")

# API KEY
try:
    API_KEY = st.secrets["OPENWEATHER_API_KEY"]
except Exception:
    API_KEY = os.getenv("OPENWEATHER_API_KEY", "")

# Tabs
tab1, tab2 = st.tabs(["🌤️ Live Weather", "📝 Input Data"])

# =================================
# TAB 1: LIVE WEATHER
# =================================

with tab1:

    st.subheader("Check Live Weather")

    city = st.text_input(
        "Enter City Name",
        "Islamabad",
        key="live_city"
    )

    if st.button("Get Weather"):

        if not API_KEY:
            st.error("Please configure your OpenWeather API key.")

        else:
            try:
                url = "https://api.openweathermap.org/data/2.5/weather"

                params = {
                    "q": city,
                    "appid": API_KEY,
                    "units": "metric"
                }

                response = requests.get(
                    url,
                    params=params,
                    timeout=15
                )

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

                    st.write(
                        data["weather"][0]["description"].title()
                    )

                    icon = data["weather"][0]["icon"]

                    st.image(
                        f"https://openweathermap.org/img/wn/{icon}@2x.png",
                        width=100
                    )

                    # Five-day forecast
                    st.subheader("📅 5-Day Weather Forecast")

                    forecast_url = (
                        "https://api.openweathermap.org/data/2.5/forecast"
                    )

                    forecast_response = requests.get(
                        forecast_url,
                        params=params,
                        timeout=15
                    )

                    if forecast_response.status_code == 200:

                        forecast_data = forecast_response.json()

                        daily_forecasts = [
                            item for item in forecast_data["list"]
                            if "12:00:00" in item["dt_txt"]
                        ]

                        if daily_forecasts:

                            cols = st.columns(len(daily_forecasts))

                            for col, day in zip(
                                cols, daily_forecasts
                            ):

                                with col:

                                    st.write(
                                        day["dt_txt"].split()[0]
                                    )

                                    st.metric(
                                        "Temperature",
                                        f"{day['main']['temp']} °C"
                                    )

                                    st.write(
                                        day["weather"][0]["description"].title()
                                    )

                        else:
                            st.info(
                                "Forecast data is not available yet."
                            )

                    else:
                        st.warning("Could not load forecast.")

                else:
                    st.error(
                        "City not found! Please enter a valid city name."
                    )

            except requests.RequestException as e:
                st.error(f"Connection error: {e}")


# =================================
# TAB 2: MANUAL INPUT DATA
# =================================

with tab2:

    st.subheader("📝 Enter Your Own Weather Data")

    st.write(
        "Enter weather information manually and submit it."
    )

    with st.form("weather_input_form"):

        input_city = st.text_input(
            "City Name",
            placeholder="Enter city name"
        )

        col1, col2 = st.columns(2)

        with col1:

            temperature = st.number_input(
                "Temperature (°C)",
                min_value=-100.0,
                max_value=100.0,
                value=25.0
            )

            humidity = st.number_input(
                "Humidity (%)",
                min_value=0,
                max_value=100,
                value=50
            )

        with col2:

            wind_speed = st.number_input(
                "Wind Speed (m/s)",
                min_value=0.0,
                max_value=200.0,
                value=5.0
            )

            weather_condition = st.selectbox(
                "Weather Condition",
                [
                    "Sunny",
                    "Cloudy",
                    "Rainy",
                    "Stormy",
                    "Snowy",
                    "Foggy",
                    "Windy"
                ]
            )

        selected_date = st.date_input(
            "Select Date",
            value=date.today()
        )

        submitted = st.form_submit_button(
            "Submit Input Data",
            use_container_width=True
        )

    if submitted:

        if not input_city.strip():

            st.error("Please enter a city name.")

        else:

            st.success("Weather Data Submitted Successfully!")

            st.subheader("📊 Your Entered Weather Data")

            st.write(f"**City:** {input_city}")

            st.write(f"**Date:** {selected_date}")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Temperature",
                    f"{temperature} °C"
                )

            with col2:
                st.metric(
                    "Humidity",
                    f"{humidity}%"
                )

            with col3:
                st.metric(
                    "Wind Speed",
                    f"{wind_speed} m/s"
                )

            st.info(
                f"Weather Condition: {weather_condition}"
            )

            # Data summary
            st.subheader("Weather Data Summary")

            st.json({
                "City": input_city,
                "Date": str(selected_date),
                "Temperature": temperature,
                "Humidity": humidity,
                "Wind Speed": wind_speed,
                "Weather Condition": weather_condition
            })


# =================================
# FOOTER
# =================================

st.divider()

st.caption(
    "Weather Forecast App | Developed using Python and Streamlit"
)
