import sqlite3
import config
from domain.drank import Drank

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

def voeg_drank_toe(drank):
    db_conn = sqlite3.connect(config.DB_PATH)
    cursor = db_conn.cursor()

    cursor.execute(
        "INSERT INTO dranken (naam, prijs, voorraad) VALUES (?, ?, ?)",
        (drank.naam, drank.prijs, drank.voorraad)
    )

    db_conn.commit()
    db_conn.close()

def haal_drank_op():
    db_conn = sqlite3.connect(config.DB_PATH)
    cursor = db_conn.cursor()

    cursor.execute("SELECT id, naam, prijs, voorraad FROM dranken")
    rijen = cursor.fetchall()

    db_conn.close()

    dranken = []
    for rij in rijen:
        drank = Drank(rij[1], rij[2], rij[3], rij[0])
        dranken.append(drank)

    return dranken