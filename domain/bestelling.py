class Bestelling:
    def __init__(self, drank_id, aantal, tijdstip, id=None):
        self.id = id
        self.drank_id = drank_id
        self.aantal = aantal
        self.tijdstip = tijdstip

    def __str__(self):
        return f"{self.id} | {self.aantal} x drank {self.drank_id} om {self.tijdstip}"

    