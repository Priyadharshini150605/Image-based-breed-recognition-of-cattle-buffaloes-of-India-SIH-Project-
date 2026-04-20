import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'records.db')

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    
    # Farmers Table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS farmers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        village TEXT,
        phone TEXT
    )
    ''')

    # Cattle Records Table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS cattle_records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        farmer_id INTEGER,
        breed TEXT,
        confidence REAL,
        age INTEGER,
        health_status TEXT,
        image_path TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (farmer_id) REFERENCES farmers (id)
    )
    ''')
    
    conn.commit()
    conn.close()
