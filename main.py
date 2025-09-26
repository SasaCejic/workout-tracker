import os
import requests
import datetime as dt

NUTRITIONIX_APP_ID = os.environ.get("NUTRITIONIX_APP_ID")
NUTRITIONIX_API_KEY = os.environ.get("NUTRITIONIX_API_KEY")
SHEETY_TOKEN = os.environ.get("SHEETY_TOKEN")

GENDER = "male"
WEIGHT_KG = "60"
HEIGHT_CM = "175"
AGE = "27"

nutritionix_url = "https://trackapi.nutritionix.com/v2/natural/exercise"

nutritionix_headers = {
    "x-app-id": NUTRITIONIX_APP_ID,
    "x-app-key": NUTRITIONIX_API_KEY
}

query = input("What have you done today? ")

nutritionix_config = {
    "query": query,
    "gender": GENDER,
    "weight_kg": WEIGHT_KG,
    "height_cm": HEIGHT_CM,
    "age": AGE
}

nutritionix_response = requests.post(url=nutritionix_url, json=nutritionix_config, headers=nutritionix_headers)
result = nutritionix_response.json()

date = dt.datetime.now().strftime("%d/%m/%Y")
time = dt.datetime.now().strftime("%H:%M:%S")

result = [
    {
        "workout": {
            "date": date,
            "time": time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"],
        }
    }
    for exercise in result["exercises"]
]

sheety_url = "https://api.sheety.co/2b042b86b3141fb5eb68ec765b5f9d88/workoutTracking/workouts"

sheety_headers = {
    "Authorization": SHEETY_TOKEN
}

for i in range(0, len(result)):
    sheety_response = requests.post(url=sheety_url, json=result[i], headers=sheety_headers)
    print(sheety_response.text)