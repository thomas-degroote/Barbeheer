class Drank:
    def __init__(self, naam, prijs, vooraad, id=None):
        self.id = id
        self.naam = naam
        self.prijs = prijs
        self.voorraad = vooraad

    def __str__(self):
        return f"ID: {self.id} | {self.naam} - € {self.prijs} (voorraad = {self.voorraad})"