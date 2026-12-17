import config
from data.database import maak_tabellen

maak_tabellen()

print(f'Database staat op: {config.DB_PATH}')


