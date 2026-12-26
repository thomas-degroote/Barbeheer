import csv
import os
from datetime import datetime
import config
from data.database import haal_verkoop_per_drank_op

def maak_verkooprapport():
    os.makedirs(config.RAPPORT_MAP, exist_ok=True)

    datum = datetime.now().strftime("%Y-%m-%d")
    bestandsnaam = os.path.join(config.RAPPORT_MAP, f"verkoop_{datum}.csv")

    rijen = haal_verkoop_per_drank_op()

    with open(bestandsnaam, "w", newline="", encoding="utf-8") as bestand:
        writer = csv.writer(bestand, delimiter=";")
        writer.writerow(["Drank", "Aantal verkocht", "Omzet (EUR)"])

        for rij in rijen:
            omzet = f"{rij[2]:.2f}".replace(".", ",") # omzetten zodat excel het ziet als getal
            writer.writerow([rij[0], rij[1], omzet])

    return bestandsnaam