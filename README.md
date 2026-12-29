# Barbeheer
CLI-tool om dranken en bestellingen van een bar bij te houden.
De gegevens worden bewaard in een SQLite-database.

## Doel 

In een bar wil je snel kunnen zien welke dranken er zijn, wat ze kosten en hoeveel er nog op voorraad is.
Met deze tool kan je bestellingen ingeven (de voorraad wordt automatisch aangepast) en een verkooprapport wordt opgesteld in CSV-formaat.

## Functionaliteiten

1. Drankkaart tonen
2. Drank toevoegen
3. Prijs van een drank aanpassen
4. Bestelling ingeven (voorraad verminderd)
5. Bestellingen tonen
6. Verkooprapport exporteren naar CSV

## Installatie

1. Clone de repository
    ```bash
   git clone https://github.com/thomas-degroote/Barbeheer.git
   cd Barbeheer
    ```

2. Maak een virtuele omgeving en activeer ze:
    ```bash
   # Mac/Linux (de tool is gemaakt op een Mac-toestel)
   python3 -m venv .venv
   source .venv/bin/activate

   # Windows
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Installeer de packages:
    ```bash
   pip install -r requirements.txt
    ```

## Instellingenbestand

De instellingen staan in een `.env`-bestand. Dit bestand zit niet in deze repository omdat het persoonlijke info bevat.
Maak het aan door het voorbeeldbestand te kopiëren:

```bash
cp .env.example .env       # Mac/Linux of PowerShell (de tool is gemaakt op een Mac-toestel)
copy .env.example .env     # Windows cmd
```

Opbouw van `.env`:

```
DB_PATH=bar.db
RAPPORT_MAP=rapporten
```

| Instelling | Betekenis |
|---|---|
| `DB_PATH` | Pad naar het SQLite-databasebestand |
| `RAPPORT_MAP` | Map waarin de CSV-rapporten worden opgeslagen |

## Database

- Plaats de voorbeelddatabase (bar.db) op de locatie die in `DB_PATH` staat.
Met de standaardinstelling is dat de hoofdmap van het project, het is dus aangeraden om `bar.db` in de hoofdmap te plaatsen.

- Bestaat de database niet, dan worden de tabellen automatisch aangemaakt bij het starten.

De database bevat twee tabellen:

| Tabel | Kolommen |
|---|---|
| `dranken` | id, naam, prijs, voorraad |
| `bestellingen` | id, drank_id, aantal, tijdstip |

Elke bestelling verwijst via `drank_id` naar een drank.

## Starten

Activeer eerst de virtuele omgeving (zie Installatie) en start dan:

```bash
python main.py
```

## Projectstructuur

```
Barbeheer/
├── main.py            # startpunt van de applicatie
├── config.py          # leest de instellingen uit .env
├── .env.example       # voorbeeld van het instellingenbestand
├── requirements.txt
├── domain/            # domeinklassen Drank en Bestelling
├── data/              # databasetoegang (SQL) en CSV-rapport
└── ui/                # menu en invoer van de gebruiker
```

## Beperkingen

- De omzet in het rapport wordt berekend met de huidige prijs van een drank.
  Als een prijs wordt aangepast, verandert ook de omzet van oudere bestellingen.
- Dranken en bestellingen kunnen niet verwijderd worden.
- Een bestelling bevat één soort drank. Bestelt een klant meerdere dranken,
  dan wordt elke drank als een aparte bestelling ingegeven.
  Om dit te verbeteren zou een extra tabel `bestellijnen` nodig zijn.
- Het is niet mogelijk om in een menu terug te keren.
