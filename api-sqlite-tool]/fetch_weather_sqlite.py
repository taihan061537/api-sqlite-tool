import requests
import sqlite3

url = "https://api.open-meteo.com/v1/forecast?latitude=35&longitude=139&hourly=temperature_2m,windspeed_10m"

response = requests.get(url)
data = response.json()

conn = sqlite3.connect("weather.db")
cursor = conn.cursor()#SQLを実行するための操作ツール

cursor.execute("""
CREATE TABLE IF NOT EXISTS weather (
    temperature REAL,
    windspeed REAL
)
""")

for i in range(5):
    temp = data["hourly"]["temperature_2m"][i]
    wind = data["hourly"]["windspeed_10m"][i]

    cursor.execute(
        "INSERT INTO weather (temperature, windspeed) VALUES (?, ?)",
        (temp, wind)
    )

conn.commit()
conn.close()

print("weather.db に保存しました")