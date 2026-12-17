import sqlite3
import config

def maak_tabellen():
    db_conn = sqlite3.connect(config.DB_PATH)
    cursor = db_conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS dranken (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            naam TEXT NOT NULL,
            prijs REAL NOT NULL,
            voorraad INTEGER NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bestellingen (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            drank_id INTEGER NOT NULL,
            aantal INTEGER NOT NULL,
            tijdstip TEXT NOT NULL,
            FOREIGN KEY (drank_id) REFERENCES dranken(id)
        )
    """)

    db_conn.commit()
    db_conn.close()