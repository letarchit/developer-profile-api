import sqlite3
class Developer:
    def __init__(self, dev_id, name, language):
        self.id = dev_id
        self.name = name
        self.language = language

# 1. Function to map Python types to SQlite types

def get_sqlite_type(value):
    if isinstance(value, int):
        return "INTEGER"
    elif isinstance(value, float):
        return 'REAL'
    elif isinstance(value, str):
        return 'TEXT'
    else:
        return 'BLOB'
    
def create_table_from_object(cursor, table_name, obj):
    columns_with_type = []

    for key, value in obj.__dict__.items():
        sql_type = get_sqlite_type(value)

        if key.lower() == 'id':
            columns_with_type.append(f"{key} {sql_type} PRIMARY KEY")
        else: 
            columns_with_type.append(f"{key} {sql_type}")
    
    columns_seq = ", ".join(columns_with_type)

    sql = f"CREATE TABLE IF NOT EXISTS {table_name} ({columns_seq})"

    cursor.execute(sql)

    print(f"Table {table_name} created successfully")

# execution

developer = Developer(1, 'archit', 'python')

conn = sqlite3.connect('company.db')
cursor = conn.cursor()

create_table_from_object(cursor, "developers", developer)

