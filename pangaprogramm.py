# Vanemklass (Parent Class) kasutaja üldandmete jaoks
class User():
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def show_details(self):
        print("Kasutaja andmed:")
        print(f"Nimi: {self.name}")
        print(f"Vanus: {self.age}")
        print(f"Sugu: {self.gender}")


# Alamklass (Child Class) pangatoimingute jaoks, pärib User klassi
class Bank(User):
    def __init__(self, name, age, gender):
        # Super() funktsioon kutsub välja vanemklassi __init__ meetodi
        super().__init__(name, age, gender)
        self.balance = 0 # Algne saldo on 0

    # Meetod raha sissemaksmiseks
    def deposit(self, amount):
        self.amount = amount
        self.balance = self.balance + self.amount
        print(f"Konto jääki on uuendatud. Uus saldo: {self.balance}€")

    # Meetod raha väljavõtmiseks
    def withdraw(self, amount):
        self.amount = amount
        if self.amount > self.balance:
            print(f"Saldo on ebapiisav! Teie saldo on: {self.balance}€")
        else:
            self.balance = self.balance - self.amount
            print(f"Konto jääki on uuendatud. Uus saldo: {self.balance}€")

    # Meetod saldo kuvamiseks
    def view_balance(self):
        self.show_details() # Kutsub vanemklassi meetodi
        print(f"Konto jääk: {self.balance}€")

# --- NÄIDE KASUTAMISEST ---

# 1. Loome uue pangakasutaja objekti
kasutaja1 = Bank("Juhan", 25, "Mees")

# 2. Teeme sissemakse
kasutaja1.deposit(100)

# 3. Võtame raha välja
kasutaja1.withdraw(40)

# 4. Vaatame lõppseisu
kasutaja1.view_balance()