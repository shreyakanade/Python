import requests
import os

def heading():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("********************     Weather Forecast     ********************")
    print("******************************************************************")

api_key = '30d4741c779ba94c470ca1f63045390a'

while True:
    heading()
    user_input = input("\n\n                         Enter city: ")

    heading()

    print("\n\n                         Loading...")

    weather_data = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={user_input}&units=imperial&APPID={api_key}")

    if weather_data.json()['cod'] == '404':
        heading()
        print("\n\n                         ", weather_data.json()['message'])
    else:
        weather = weather_data.json()['weather'][0]['main']
        temp = round(weather_data.json()['main']['temp'])
        heading()
        print(f"\n\n-->The weather in {user_input} is: {weather}")
        print(f"\n-->The temperature in {user_input} is: {temp}ºF")

    choice = input("\n\n>>>Do you want to continue? (y/n): ")
    if choice.lower() == 'y' or choice.lower() == 'yes':
        continue
    else:
        break
