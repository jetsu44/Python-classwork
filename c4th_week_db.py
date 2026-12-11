import sqlite3

#conn = sqlite3.connect("example1.db")
#cursor = conn.cursor()
#cursor.execute("""CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, Address TEXT, Email TEXT, Phone TEXT)""")
#users = [("Mia Chen", "Albany, Auckland", "mia@example.com", "0211234567"), 
#         ("Noah Mark", "Takapuna, Auckland", "noah@example.com", "0214567890"),
#         ("Ava Wilson", "Glenfield, Auckland", "ava@example.com", "0219876543"),
#         ("Leo Martin", "Browns Bay, Auckland", "leo@example.com", "0217654321"),
#         ]

#cursor.executemany("""INSERT INTO users (name, Address, Email, Phone) VALUES (?, ?, ?, ?)""", users)
#cursor.execute("""SELECT * FROM users""")
#for row in cursor.fetchall():
#    print(row)
#conn.commit()
#conn.close()


"""conn = sqlite3.connect("example1.db")
cursor = conn.cursor()
sql = "SELECT * FROM users WHERE name = 'Noah Mark'"
cursor.execute(sql)
result = cursor.fetchall()"""

#conn = sqlite3.connect("example1.db")
#cursor = conn.cursor()
#cursor.execute("""DELETE FROM users WHERE ID BETWEEN 5 AND 12""")
#conn.commit()  
#conn.close()

"""conn = sqlite3.connect("example1.db")
cursor = conn.cursor()
sql = "UPDATE users SET address = 'Silverdale, Auckland' WHERE name = 'Noah Mark'"
cursor.execute(sql)
conn.commit()
conn.close()"""

"""conn = sqlite3.connect("example1.db")
cursor = conn.cursor()
cursor.execute("SELECT * FROM users LIMIT 5 OFFSET 2")
result = cursor.fetchall()
conn.commit()
conn.close()"""

conn = sqlite3.connect("example1.db")
cursor = conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, users_id INTEGER NOT NULL REFERENCES users(id), total_cents INTEGER NOT NULL)""")
cursor.execute("""INSERT INTO orders (users_id, total_cents) SELECT id, 2450 FROM users WHERE name = ?""", ("Mia Chen",))
for row in cursor.fetchall():
    print(row)

conn.commit()
conn.close()

