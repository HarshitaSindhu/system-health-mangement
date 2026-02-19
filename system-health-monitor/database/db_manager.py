# database/db_manager.py

import sqlite3
from config import DB_PATH

def create_table():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            cpu REAL,
            ram REAL,
            disk REAL
        )
    """)
    conn.commit()
    conn.close()

def insert_metrics(timestamp, cpu, ram, disk):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO metrics (timestamp, cpu, ram, disk)
        VALUES (?, ?, ?, ?)
    """, (timestamp, cpu, ram, disk))
    conn.commit()
    conn.close()

# Test
if __name__ == "__main__":
    create_table()
    insert_metrics("2026-02-19 12:00:00", 70, 65, 80)
    print("DB Table ready & sample inserted!")
