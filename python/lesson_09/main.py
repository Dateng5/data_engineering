# W pliku main.py:
# 1. Zaimportuj cały moduł calculations.
# 2. Oblicz przychód dla ceny 100 i ilości 5.
# 3. Oblicz podatek dla ceny 100 i stawki 0.23.
# 4. Wyświetl oba wyniki.

import calculations

revenue = calculations.calculate_revenue(100, 5)
tax = calculations.calculate_tax(100, 0.23)

print(revenue)
print(tax)

# Zadanie 3 – alias
# 1. Zaimportuj moduł calculations pod aliasem calc.
# 2. Wykorzystaj funkcję calculate_revenue.
# 3. Oblicz przychód dla ceny 150 i ilości 3.

import calculations as calc

revenue = calc.calculate_revenue(150, 3)
tax = calc.calculate_tax(100, 0.23)

print(revenue)
print(tax)

# Zadanie 4 – moduły wbudowane
# Utwórz plik main.py.

# Wykonaj:
# 1. Zaimportuj moduł math.
# 2. Oblicz pierwiastek z liczby 144 za pomocą math.sqrt().
# 3. Zaokrąglij 12.3 w górę za pomocą math.ceil().
# 4. Zaokrąglij 12.8 w dół za pomocą math.floor().

import math

square_root = math.sqrt(144)
rounded_up = math.ceil(12.3)
rounded_down = math.floor(12.8)

print(square_root)
print(rounded_up)
print(rounded_down)

if __name__ == "__main__":
    print(calculations.calculate_revenue(100, 5))


import calculations

print("Uruchomiono main.py")
print(calculations.calculate_revenue(100, 5))