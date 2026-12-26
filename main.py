import sqlite3
from data.database import maak_tabellen
from ui.menu import start_menu

def main():
    try:
        maak_tabellen()
        start_menu()
    except sqlite3.Error as fout:
        print(f"Databasefout: {fout}")

if __name__ == "__main__":
    main()