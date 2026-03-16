import sqlite3
conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [row[0] for row in cursor.fetchall()]
print("Tables:", tables)
cursor.execute("SELECT * FROM ai_memory")
rows = cursor.fetchall()
print("ai_memory rows:", len(rows))
if rows:
    print("first row:", rows[0])
cursor.execute("SELECT COUNT(*) FROM ai_memory WHERE user_id = 1")
print("user_id=1 count:", cursor.fetchone()[0])
conn.close()