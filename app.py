import streamlit as st

from prediction import predict_air_quality
from air_quality_api import JAKARTA_AREAS, get_air_quality

st.title("AirSafe")
st.write("An AI-based air quality prediction system.")

st.subheader("Choose Input Method")

method = st.radio(
    "Manual Input or Input using API from Open Meteo Air Quality API",
    ["Manual Input", "Select Jakarta Area"]
)

#Manual Input

if method == "Manual Input":

    st.subheader("Air Quality Measurements")

    pm25 = st.number_input(
        "PM2.5", min_value=0.0, value=0.0, step=0.1
    )

    pm10 = st.number_input(
        "PM10", min_value=0.0, value=0.0, step=0.1
    )

    so2 = st.number_input(
        "SO2", min_value=0.0, value=0.0, step=0.1
    )

    co = st.number_input(
        "CO", min_value=0.0, value=0.0, step=0.1
    )

    o3 = st.number_input(
        "O3", min_value=0.0, value=0.0, step=0.1
    )

    no2 = st.number_input(
        "NO2", min_value=0.0, value=0.0, step=0.1
    )

    ready_to_predict = True


#API Input

else:

    st.subheader("Select Your Jakarta Area")

    area = st.selectbox(
        "Choose an area:",
        list(JAKARTA_AREAS.keys())
    )

    if st.button("Get Air Quality Data"):

        try:
            measurements = get_air_quality(area)

            st.session_state.measurements = measurements
            st.session_state.selected_area = area

        except Exception as e:
            st.error(f"Unable to retrieve data: {e}")

    ready_to_predict = (
        "measurements" in st.session_state
        and st.session_state.get("selected_area") == area
    )

    if ready_to_predict:

        measurements = st.session_state.measurements

        st.subheader("Retrieved Air Quality Measurements")

        st.write(f"Area: {area}")
        st.write(f"Data time: {measurements['time']}")

        pm25 = measurements["pm25"]
        pm10 = measurements["pm10"]
        so2 = measurements["so2"]
        co = measurements["co"]
        o3 = measurements["o3"]
        no2 = measurements["no2"]

        st.write(f"PM2.5: {pm25:.2f}")
        st.write(f"PM10: {pm10:.2f}")
        st.write(f"SO2: {so2:.2f}")
        st.write(f"CO: {co:.2f}")
        st.write(f"O3: {o3:.2f}")
        st.write(f"NO2: {no2:.2f}")

    else:
        st.info("Click Get Air Quality Data to retrieve measurements.")



#Prediction

if ready_to_predict:

    if st.button("Predict Air Quality"):

        result, confidence = predict_air_quality(
            pm25, pm10, so2, co, o3, no2
        )

        if result == "BAIK":
            st.success(f"Predicted Air Quality: {result}")

        elif result == "SEDANG":
            st.warning(f"Predicted Air Quality: {result}")

        elif result == "TIDAK SEHAT":
            st.error(f"Predicted Air Quality: {result}")

        st.write(f"Model Confidence: {confidence:.2f}%")