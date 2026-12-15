# W pliku calculations.py:
# 1. Utwórz funkcję calculate_revenue(price, quantity).
# 2. Funkcja powinna zwracać iloczyn ceny i ilości.
# 3. Utwórz funkcję calculate_tax(price, tax_rate).
# 4. Funkcja powinna zwracać wartość podatku.

def calculate_revenue(price, quantity):
    return price * quantity

def calculate_tax(price, tax_rate):
    return price * tax_rate

# Zadanie 5 – if name == "main"
# W pliku calculations.py:
# 1. Utwórz funkcję calculate_revenue(price, quantity).
# 2. Dodaj blok if __name__ == "__main__":.
# 3. Wewnątrz bloku wywołaj funkcję dla ceny 100 i ilości 5.
# Następnie:
# 1. Uruchom bezpośrednio calculations.py.
# 2. Utwórz lub wykorzystaj main.py.
# 3. Zaimportuj moduł calculations.
# 4. Wywołaj funkcję z main.py.
# 5. Sprawdź, czy kod wewnątrz if __name__ == "__main__": wykonuje się podczas importowania.

if __name__ == "__main__":
    print(calculate_revenue(100, 5))

if __name__ == "__main__":
    print("Uruchomiono calculations.py bezpośrednio")
    print(calculate_revenue(100, 5))