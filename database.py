
import sqlite3
from pathlib import Path


# ==========================================
# 1. CREATE SAMPLE STUDENT DATABASE
# ==========================================

def create_database():

    conn = sqlite3.connect("sample.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT,
            department TEXT,
            marks INTEGER,
            year INTEGER
        )
    """)

    students = [
        ("Akash Patel", "Computer Engineering", 92, 4),
        ("Riya Shah", "Information Technology", 85, 3),
        ("Rahul Mehta", "Computer Engineering", 78, 4),
        ("Priya Desai", "Electronics", 96, 3),
        ("Vivek Joshi", "Computer Engineering", 67, 2),
        ("Neha Trivedi", "Information Technology", 88, 4),
        ("Karan Parmar", "Mechanical", 73, 3),
        ("Mira Solanki", "Computer Engineering", 91, 2),
        ("Dev Vyas", "Electronics", 82, 4),
        ("Sara Modi", "Information Technology", 59, 2)
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO students
        (name, department, marks, year)
        VALUES (?, ?, ?, ?)
    """, students)

    conn.commit()
    conn.close()

    print("Sample database created successfully!")


# ==========================================
# 2. GET DATABASE SCHEMA
# ==========================================

def get_schema(db_path="sample.db"):

    database_uri = (
        Path(db_path).resolve().as_uri()
        + "?mode=ro"
    )

    conn = sqlite3.connect(
        database_uri,
        uri=True
    )

    cursor = conn.cursor()

    cursor.execute("""
        SELECT name, sql
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
    """)

    tables = cursor.fetchall()

    schema = ""

    for table_name, table_sql in tables:

        schema += (
            f"\nTable: {table_name}\n"
            f"{table_sql}\n"
        )

    conn.close()

    return schema


# ==========================================
# 3. EXECUTE SQL QUERY
# ==========================================

def execute_query(sql, db_path="sample.db"):

    database_uri = (
        Path(db_path).resolve().as_uri()
        + "?mode=ro"
    )

    conn = sqlite3.connect(
        database_uri,
        uri=True
    )

    cursor = conn.cursor()

    cursor.execute(sql)

    results = cursor.fetchall()

    columns = [
        description[0]
        for description in cursor.description
    ]

    conn.close()

    return columns, results


# ==========================================
# 4. RUN DATABASE CREATION
# ==========================================

if __name__ == "__main__":

    create_database()
