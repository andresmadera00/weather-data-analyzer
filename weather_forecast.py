# Weather Data Analyzer V1 25/08/26


import numpy as np
import requests
import json
import pandas as pd


# ---------------------------------------------
# USER INPUT
# ---------------------------------------------

cities = []

while True:
    city = input("Enter a city or type 'exit' to finish: ")

    if city.lower() == "exit":
        break
    else:
        cities.append(city)


# ---------------------------------------------
# WEATHER DATA
# ---------------------------------------------

weather_results = []

for index, city_name in enumerate(cities, start=1):

    print(index, city_name)

    # Geocoding API
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}"

    response = requests.get(url)

    if response.status_code == 200:

        data = json.loads(response.text)

        results = data["results"]
        first_result = results[0]

        latitude = first_result["latitude"]
        longitude = first_result["longitude"]

        # Weather API
        weather_url = (
            f"https://api.open-meteo.com/v1/forecast"
            f"?latitude={latitude}"
            f"&longitude={longitude}"
            f"&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
        )

        api2_response = requests.get(weather_url)

        if api2_response.status_code == 200:

            weather_data = api2_response.json()

            temperature = weather_data["current"]["temperature_2m"]
            humidity = weather_data["current"]["relative_humidity_2m"]
            wind_speed = weather_data["current"]["wind_speed_10m"]

            weather_info = {
                "city": city_name,
                "Temperature": temperature,
                "Humidity": humidity,
                "Wind_speed": wind_speed
            }

            weather_results.append(weather_info)

        else:
            print(f"Weather API Error: {api2_response.status_code}")

    else:
        print(f"Geocoding API Error: {response.status_code}")


# ---------------------------------------------
# PANDAS ANALYSIS
# ---------------------------------------------

df_weather = pd.DataFrame(weather_results)

print("\nWeather Data:")
print(df_weather)

print(f"\nMean temperature: {df_weather['Temperature'].mean():.2f}")
print(f"Max temperature: {df_weather['Temperature'].max()}")
print(f"Min temperature: {df_weather['Temperature'].min()}")


# City with highest temperature
max_temp_city = df_weather[df_weather["Temperature"] == df_weather["Temperature"].max()]["city"].values[0]

#max_index = df_weather["Temperature"].idxmax()

#max_temp_city = df_weather.loc[max_index, "city"]

print(f"The city with the highest temperature is: {max_temp_city}")


# City with lowest temperature

min_temp_city = df_weather[df_weather["Temperature"] == df_weather["Temperature"].min()]["city"].values[0]
#min_index = df_weather["Temperature"].idxmin()

#min_temp_city = df_weather.loc[min_index, "city"]

print(f"The city with the lowest temperature is: {min_temp_city}")


#--------------------------------------------Numpy


temperature_array =np.array(df_weather['Temperature'])
#print(temperature_array)
#print(type(temperature_array))
print(f"the mean temperature is: {np.mean(temperature_array):.2f}")
print(f"the median of temperature is: {np.median(temperature_array)}")
print(f"the standard deviation of temperature is: {np.std(temperature_array):.2f}")
print(f"The Range of temperature is:{np.max(temperature_array)-np.min(temperature_array):.2f}")


