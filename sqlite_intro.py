import os
import sqlite3

connection = sqlite3.connect("developer.db")
cursor = connection.cursor()

# 2. Setup a fresh table for this experiment
cursor.execute("DROP TABLE IF EXISTS profiles")
cursor.execute(
    "CREATE TABLE profiles (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT)"
)
connection.commit()

# 3. Insert 10,000 developers
print("Inserting 10,000 developers...")
for i in range(1, 10001):
    name = f"Developer {i}"
    cursor.execute("INSERT INTO profiles(name) VALUES(?)", (name,))
    if i % 1000 == 0:
        connection.commit()

print(f"Data ready. DB Size: {os.path.getsize('developer.db')} bytes\n")


# --- EXPERIMENT 1: Search by ID (Primary Key) ---

print("------  EXPERIMENT 1: Search by ID (primary key) -----")

plan1 = cursor.execute(
    "EXPLAIN QUERY PLAN SELECT * FROM profiles WHERE id = 5000"
).fetchall()

for row in plan1:
    print(row)
    print("-" * 50 + "\n")

print("--- 2. Query Plan for: WHERE name = 'Developer 5000' (Before Index) ---")
plan2 = cursor.execute(
    "EXPLAIN QUERY PLAN SELECT * FROM profiles WHERE name = 'Developer 5000'"
).fetchall()
for row in plan2:
    print(row)
print("-" * 50 + "\n")

# --- EXPERIMENT 3: Create the Index ---
print("Creating index: idx_name ON profiles(name)...")
cursor.execute("CREATE INDEX idx_name ON profiles(name)")
connection.commit()
print("Index created.\n")


# --- EXPERIMENT 4: Search by Name (After Index) ---
print("--- 3. Query Plan for: WHERE name = 'Developer 5000' (After Index) ---")
plan3 = cursor.execute(
    "EXPLAIN QUERY PLAN SELECT * FROM profiles WHERE name = 'Developer 5000'"
).fetchall()
for row in plan3:
    print(row[3])
print("-" * 50)

# Close connection
connection.close()

class Developer: 
    def __init__(self, name, language):
        self.name = name
        self.language = language


developer = Developer("archit", "python")
        

sql = f"""INSERT INTO developers (name, language) VALUES ('{developer.name}', '{developer.language}')"""