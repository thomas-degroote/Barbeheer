class Drank:
    def __init__(self, naam, prijs, voorraad, id=None):
        self.id = id
        self.naam = naam
        self.prijs = prijs
        self.voorraad = voorraad

    def __str__(self):
        return f"ID: {self.id} | {self.naam} - € {self.prijs:.2f} (voorraad = {self.voorraad})"