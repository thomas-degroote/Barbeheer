import sqlite3
import config
from domain.drank import Drank
from domain.bestelling import Bestelling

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

def prijs_aanpassen(drank_id, nieuwe_prijs):
    db_conn = sqlite3.connect(config.DB_PATH)
    cursor = db_conn.cursor()

    cursor.execute(
        "UPDATE dranken SET prijs = ? WHERE id = ?",
        (nieuwe_prijs, drank_id)
    )

    db_conn.commit()
    db_conn.close()

def voeg_bestelling_toe(bestelling):
    db_conn = sqlite3.connect(config.DB_PATH)
    cursor = db_conn.cursor()
    
    cursor.execute(
        "INSERT INTO bestellingen (drank_id, aantal, tijdstip) VALUES (?, ?, ?)",
        (bestelling.drank_id, bestelling.aantal, bestelling.tijdstip)
    )

    cursor.execute(
        "UPDATE dranken SET voorraad = voorraad - ? WHERE id = ?",
        (bestelling.aantal, bestelling.drank_id)
    )

    db_conn.commit()
    db_conn.close()

def haal_bestellingen_op():
    db_conn = sqlite3.connect(config.DB_PATH)
    cursor = db_conn.cursor()

    cursor.execute("SELECT id, drank_id, aantal, tijdstip FROM bestellingen")
    rijen = cursor.fetchall()

    db_conn.close()

    bestellingen = []
    for rij in rijen:
        bestelling = Bestelling(rij[1], rij[2], rij[3], rij[0])
        bestellingen.append(bestelling)

    return bestellingen


#CSV

def haal_verkoop_per_drank_op():
    db_conn = sqlite3.connect(config.DB_PATH)
    cursor = db_conn.cursor()

    cursor.execute("""
        SELECT dranken.naam, SUM(bestellingen.aantal), SUM(bestellingen.aantal * dranken.prijs)
        FROM bestellingen
        JOIN dranken ON bestellingen.drank_id = dranken.id
        GROUP BY dranken.naam
    """)

    rijen = cursor.fetchall()

    db_conn.close()
    return rijen