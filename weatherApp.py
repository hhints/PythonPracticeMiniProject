# Get the temperature, weather condition of a city.


# --------------------
import requests

import os
import requests

apiKey = os.getenv("OPENWEATHER_API_KEY")

if not apiKey:
    raise ValueError("Missing OPENWEATHER_API_KEY environment variable")


def weatherApp():
    userInput = input("Enter City: ")

    # request
    weatherData = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={
                               userInput}&units=imperial&APPID={apiKey}")
    # check if request is succesfull must return 200
    # print(weatherData.status_code)
    # print(weatherData.json())

    # check if user input is correct
    if weatherData.json()["cod"] == "404":
        print("WRONG CITY")
    else:
        weather = weatherData.json()["weather"][0]["main"]  # weeather datas
        temp = weatherData.json()["main"]["temp"]
        feelsLike = weatherData.json()["main"]["feels_like"]
        humidty = weatherData.json()["main"]["humidity"]

        # print
        print(f"The Weather in {userInput} is: {weather}")
        print(f"The Temperature in {userInput} is: {temp} F")
        print(f"It feels like {feelsLike}")
        print(f"The Humidty in {userInput} is: {humidty}")


def main():
    weatherApp()


main()
