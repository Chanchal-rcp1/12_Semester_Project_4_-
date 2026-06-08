import sqlite3
conn = sqlite3.connect('database.db')
cur = conn.cursor()

# Get actual URLs stored
cur.execute("SELECT title, content_type, content_link FROM content WHERE category='interview_skills' LIMIT 10")
print("Sample URLs stored in database:")
for row in cur.fetchall():
    print(f"\nTitle: {row[0]}")
    print(f"Type: {row[1]}")
    print(f"Link: {row[2][:100]}...")  # First 100 chars

conn.close()
