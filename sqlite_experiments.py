class Developer:
    def __init__(self, name, language):
        self.name = name
        self.language = language

developer = Developer('archit', 'python')
#print(developer.__dict__)

def generate_insert_sql(obj):
    columns = ", ".join(obj.__dict__.keys()) # ["name", "language"] => "name, language"
    placeholders = ", ".join(["?"] * len(obj.__dict__))
    sql = f"INSERT INTO developers ({columns}) VALUES ({placeholders})"
    return sql

sql_string = generate_insert_sql(developer)

print("SQL string:", sql_string)