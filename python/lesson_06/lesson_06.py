# Zadanie 1 – Pierwsza funkcja
# Utwórz funkcję greet(), która:
# 1. Przyjmuje parametr name.
# 2. Wyświetla komunikat: Hello [name].
# 3. Wywołaj ją dla trzech różnych osób.

def greet(name):
    print(f"Hello {name}")

greet("Adam")
greet("Kamil")
greet("Monika")


# Zadanie 2 – Obliczanie przychodu
# Utwórz funkcję calculate_revenue(), która:
# 1. Przyjmuje dwa parametry: price i quantity.
# 2. Oblicza przychód jako price * quantity.
# 3. Zwraca wynik za pomocą return.
# 4. Wywołaj funkcję dla:
#    - ceny 100 i ilości 5;
#    - ceny 250 i ilości 3.
# 5. Zapisz wyniki w zmiennych i wyświetl je.

def calculate_revenue(price, quantity):
    return price * quantity

total_price_one = calculate_revenue(100, 5)
total_price_two = calculate_revenue(250, 3)

print(total_price_one)
print(total_price_two)

# Zadanie 3 – Argument domyślny
# Utwórz funkcję calculate_price(), która:
# 1. Przyjmuje parametr price.
# 2. Przyjmuje parametr tax_rate z domyślną wartością 0.23.
# 3. Oblicza cenę brutto według wzoru:
# price * (1 + tax_rate)
# 4. Zwraca wynik.
# 5. Wywołaj funkcję:
#    - tylko z ceną 100;
#    - z ceną 100 i podatkiem 0.08.

def calculate_price(price, tax_rate = 0.23):
    return price * (1 + tax_rate)

price_one = calculate_price(100)
price_two = calculate_price(100, 0.08)

print(price_one)
print(price_two)

# Zadanie 4 – Zwracanie wielu wartości
# Utwórz funkcję calculate_order(), która:
# 1. Przyjmuje price i quantity.
# 2. Oblicza całkowitą wartość zamówienia.
# 3. Oblicza podatek 23%.
# 4. Zwraca obie wartości za pomocą return.
# 5. Odbierz wyniki do dwóch osobnych zmiennych i wyświetl je.

def calculate_order(price, quantity):
    total_price = price * quantity
    tax_price = total_price * 0.23
    return total_price, tax_price

total_price, tax_price = calculate_order(100, 5)
print(total_price)
print(tax_price)

# Zadanie 5 – Walidacja zamówienia
# Utwórz funkcję validate_order(), która:
# 1. Przyjmuje parametr amount.
# 2. Jeżeli kwota jest większa od zera, zwraca True.
# 3. W przeciwnym przypadku zwraca False.
# Przetestuj funkcję dla wartości:
# amounts = [100, 250, -50, 0, 400]
# Dodatkowo przejdź pętlą przez listę i wyświetl, czy każda kwota jest poprawna.
def validate_order(amount):
    return amount > 0
amounts = [100, 250, -50, 0, 400]

for amount in amounts:
    print(f"Amount: {amount}, valid: {validate_order(amount)}")

# Zadanie 6 – Data Engineering: transformacja danych
# Masz następujące dane:
# Wykonaj:
# 1. Utwórz funkcję clean_customer_name(name).
# 2. Funkcja powinna:
#    - usuwać zbędne spacje;
#    - zamieniać tekst na format z wielkimi pierwszymi literami;
#    - usuwać wielokrotne spacje pomiędzy wyrazami.
# 3. Funkcja ma zwracać oczyszczony tekst przez return.
# 4. Utwórz pustą listę cleaned_customers.
# 5. Za pomocą pętli for wywołaj funkcję dla każdego klienta.
# 6. Dodaj wyniki do nowej listy.
# 7. Wyświetl listę.

def clean_customer_name(name):
    return " ".join(name.split()).title()

customers = [
    "  ADAM KOWALSKI ",
    "anna nowak  ",
    " JAN KOWALSKI",
    "  EWA NOWAK  ",
    "PIOTR   NOWAK"
]

cleaned_customers = []

for customer in customers:
    cleaned_customers.append(clean_customer_name(customer))

print(cleaned_customers)