# User story 1: Som en användare vill jag kunna lägga till produkter i kundvagnen, så att jag kan köpa dem senare.

# Acceptanskriterirer:
# - Det skall finnas en funktion för att lägga till en produkt i kudvagnen
# - add_item (name, price)
# (ett mer realistiskt exempel skulle använda "id" istället)

class ShoppingCart:
    def set_database(self, database):
        self.database = database

    def add_item(self, name, price):
        self.database.add_item_to_cart(name, price)


    #TODO: skapa funktionen def get_item_count()

    pass