import sqlite3
conn = sqlite3.connect("rolls.db")
def create_table(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS rolls (
            id INTEGER PRIMARY KEY,
            die1 INTEGER NOT NULL,
            die2 INTEGER NOT NULL,
            total INTEGER NOT NULL
        )
    """)

#create_table(conn)
def create_point_table():
    conn.execute("""
        CREATE TABLE IF NOT EXISTS point (
           point INTEGER 
        )
    """)
#create_point_table()

