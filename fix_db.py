import sqlite3

conn = sqlite3.connect("database.db")
cur = conn.cursor()

# Clean old aptitude data
cur.execute("DELETE FROM content WHERE category='aptitude'")

# Add fresh clean data
data = [
    # Percentages - Videos
    ("aptitude","percentages","YouTube","https://youtu.be/RWdNhJWwzSs"),
    ("aptitude","percentages","YouTube","https://www.youtube.com/watch?v=VEV_PLMQ9bU"),
    

    # Profit & Loss - Videos
    ("aptitude","profit & loss","YouTube","https://youtu.be/profit1"),
    ("aptitude","profit & loss","YouTube","https://youtu.be/profit2"),
]

for item in data:
    cur.execute(
        "INSERT INTO content (category,title,content_type,content_link) VALUES (?,?,?,?)",
        item
    )

conn.commit()
conn.close()

print("Fresh data inserted successfully")