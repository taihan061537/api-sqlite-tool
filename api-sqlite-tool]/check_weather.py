import sqlite3

conn = sqlite3.connect("weather.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM weather")

rows = cursor.fetchall()#sqlの命令のSELECT * FROM weatherを取り出す

for row in rows:
    print(row)

conn.close()