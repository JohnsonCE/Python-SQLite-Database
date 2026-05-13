# Python-SQLite-Database, Tables
# Carter Johnson
# 5/11/2026 

# Used this website as a reference: https://www.sqlitetutorial.net/sqlite-python/creating-tables/

import sqlite3

database = 'my_database.db'

# Triple quotes allow for multi-line strings

create_tables = [
    """CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY, 
        name TEXT NOT NULL, 
        state TEXT
    );""", 
                 
    """CREATE TABLE IF NOT EXISTS orders (
        order_id INTERGER, 
        order_date DATE, 
        amount DECIMAL, 
        foreign key (customer_id) references customers(customer_id)
    );"""
]

try:
    with sqlite3.connect(database) as conn: #Conn is connection
        # Create cursor, allows one to send statements to SQLite database
        cursor = conn.cursor() 

        # Execute statements to create tables
        for statement in create_tables:
            cursor.execute(statement)

        #Saves changes to the database
        conn.commit() 

        print("Tables created successfully.")


except sqlite3.OperationalError as e:
    print("Failed to run SQL statement: ", e)





