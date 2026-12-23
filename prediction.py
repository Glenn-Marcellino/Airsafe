import pandas as pd
import joblib

model = joblib.load("airsafe_model.pkl")
calibrated_model = joblib.load("airsafe_calibrated_model.pkl")

def predict_air_quality(pm25, pm10, so2, co, o3, no2):
    input_data = pd.DataFrame([[
        pm25, pm10, so2, co, o3, no2
    ]], columns=[
        "pm_duakomalima",
        "pm_sepuluh",
        "sulfur_dioksida",
        "karbon_monoksida",
        "ozon",
        "nitrogen_dioksida"
    ])

    prediction = model.predict(input_data)

    probabilities = calibrated_model.predict_proba(input_data)[0]

    predicted_index = list(calibrated_model.classes_).index(prediction[0])
    confidence = probabilities[predicted_index] * 100

    return prediction[0], confidence