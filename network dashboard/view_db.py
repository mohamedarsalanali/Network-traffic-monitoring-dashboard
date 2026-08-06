import sqlite3

conn = sqlite3.connect("network.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM traffic")
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()