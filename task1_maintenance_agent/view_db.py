
import sqlite3

# Connect to the database
conn = sqlite3.connect("maintenance.db")

# Create cursor
cursor = conn.cursor()

# Fetch all complaints
cursor.execute("SELECT * FROM complaints")

rows = cursor.fetchall()

print("Saved Maintenance Complaints:")

for row in rows:
    print(row)

# Close connection
conn.close()
