import math
from datetime import datetime
from data.database import voeg_drank_toe, haal_drank_op, prijs_aanpassen, voeg_bestelling_toe, haal_bestellingen_op
from domain.drank import Drank
from domain.bestelling import Bestelling
from data.rapport import maak_verkooprapport

# while lus zodat bij een exception er een nieuw getal wordt opgevraagd.
def vraag_getal(tekst, minimum=0):
    while True:
        try:
            getal = int(input(tekst))
        except ValueError:
            print("Geef een geldig getal in.")
            continue

        if getal >= minimum:
            return getal
        print(f"Het getal moet minstens {minimum} zijn.")


def vraag_prijs(tekst):
    while True:
        try:
            prijs = float(input(tekst).replace(",", ".")) # zodat ook komma's geaccepteerd worden
        except ValueError:
            print("Geef een geldige prijs op.")
            continue

        # isfinite houdt "nan" en "inf" tegen, want float() aanvaardt die
        if math.isfinite(prijs) and prijs >= 0:
            return prijs
        print("Geef een geldige prijs op.")

def vraag_naam(tekst):
    while True:
        naam = input(tekst).strip()
        if naam != "":
            return naam
        print("De naam mag niet leeg zijn.")

def toon_dranken():
    dranken = haal_drank_op()

    if len(dranken) == 0:
        print("Er zijn nog geen dranken in de database.")
    else:
        for drank in dranken:
            print(drank)


# aparte methodes gemaakt voor vraag_prijs en vraag_getal zodat daar eventuele fouten kunnen tegengegaan worden en dat deze methode niet te lang wordt.
def drank_toevoegen():

    naam = vraag_naam("Naam: ")
    prijs = vraag_prijs("Prijs: ")
    voorraad = vraag_getal("Huidige voorraad: ")

    nieuwe_drank = Drank(naam, prijs, voorraad)
    voeg_drank_toe(nieuwe_drank)

    print(f"{naam} is toegevoegd.")


def zoek_drank(drank_id):
    for drank in haal_drank_op():
        if drank.id == drank_id:
            return drank
    return None

def prijs_wijzigen():
    if len(haal_drank_op()) == 0:
        print("Er zijn nog geen dranken in de database.")
        return

    toon_dranken()

    while True:
        drank_id = vraag_getal("ID van drank: ")
        
        if zoek_drank(drank_id) != None:
            break
        else:
            print("Er bestaat geen drank met dit ID.")

    nieuwe_prijs = vraag_prijs("Nieuwe prijs van drank: ")
    prijs_aanpassen(drank_id, nieuwe_prijs)

    print("Prijs aangepast.")

def bestelling_ingeven():
    if len(haal_drank_op()) == 0:
        print("Er zijn nog geen dranken in de database.")
        return

    toon_dranken()

    while True:
        drank_id = vraag_getal("ID van drank: ")
    
        if zoek_drank(drank_id) != None:
            drank = zoek_drank(drank_id) 
            break  
        else:
            print("Er bestaat geen drank met dit ID.")

    aantal = vraag_getal("Aantal: ", 1)

    if aantal > drank.voorraad:
        print(f"Voorraad van {drank.naam} is slechts {drank.voorraad} stuks. ")
        return

    tijdstip = datetime.now().strftime("%Y-%m-%d %H:%M")
    voeg_bestelling_toe(Bestelling(drank_id, aantal, tijdstip))
    totaal = aantal * drank.prijs
    print(f"Bestelling ingegeven: {aantal}x {drank.naam} = € {totaal:.2f}")

def toon_bestellingen():
    bestellingen = haal_bestellingen_op()
    if len(bestellingen) == 0:
        print("Er zijn nog geen bestellingen.")
    for bestelling in bestellingen:
        drank = zoek_drank(bestelling.drank_id)
        print(f"{bestelling.id} | {bestelling.aantal} x {drank.naam} om {bestelling.tijdstip}")

def rapport_exporteren():
    bestandsnaam = maak_verkooprapport()
    print(f"Rapport opgeslagen op {bestandsnaam}")

def start_menu():
    while True:
        print()
        print("___ BARBEHEER ___")
        print("1. Drankkaart tonen")
        print("2. Drank toevoegen")
        print("3. Prijs aanpassen")
        print("4. Bestelling ingeven")
        print("5. Bestellingen tonen")
        print("6. Verkooprapport exporteren in CSV")
        print("0. Stoppen")

        keuze = input("Keuze: ")

        if keuze == "1":
            toon_dranken()
        elif keuze == "2":
            drank_toevoegen()
        elif keuze == "3":
            prijs_wijzigen()
        elif keuze == "4":
            bestelling_ingeven()
        elif keuze == "5":
            toon_bestellingen()
        elif keuze == "6":
            rapport_exporteren()
        elif keuze == "0":
            print("Tot ziens!")
            break
        else:
            print("Ongeldige keuze.")


