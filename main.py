import config
from data.database import maak_tabellen, voeg_drank_toe, haal_drank_op
from domain.drank import Drank

maak_tabellen()

for drank in haal_drank_op():
    print(drank)