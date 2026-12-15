# Wykonaj:
# 1. Otwórz plik przy użyciu with open().
# 2. Odczytaj całą zawartość za pomocą .read().
# 3. Wyświetl zawartość.
# 4. Sprawdź typ zmiennej przechowującej odczytaną zawartość.

with open("customers.txt", "r") as file:
    content = file.read()
    print(content)
    print(type(content))

# Zadanie 2 – Odczyt linii
# Wykorzystaj ten sam plik customers.txt.

# Wykonaj:
# 1. Otwórz plik.
# 2. Odczytaj wszystkie linie za pomocą .readlines().
# 3. Wyświetl listę.
# 4. Sprawdź liczbę klientów za pomocą len().
# 5. Wyświetl każdego klienta osobno, wykorzystując pętlę for.

with open("customers.txt", "r") as file:
    content = file.readlines()
    print(content)
    print(len(content))
    for client in content:
        print(client)


# Zadanie 3 – Zapis do pliku
# Utwórz listę:
# customers = ["Marcin", "Tomasz", "Ewa", "Marek"]

# Wykonaj:
# 1. Otwórz plik new_customers.txt w trybie "w".
# 2. Zapisz każdego klienta w osobnej linii.
# 3. Otwórz ponownie plik.
# 4. Odczytaj i wyświetl jego zawartość.

customers = ["Marcin", "Tomasz", "Ewa", "Marek"]

with open("new_customers.txt", "w") as file:
    for customer in customers:
        file.write(customer + "\n")

with open("new_customers.txt", "r") as file:
    content = file.read()
    print(content)

# Zadanie 4 – Dopisywanie
# Wykorzystaj plik new_customers.txt.

# Wykonaj:
# 1. Otwórz plik w trybie "a".
# 2. Dopisz dwóch klientów: "Karol" i "Natalia".
# 3. Ponownie odczytaj plik.
# 4. Wyświetl wszystkich klientów.

with open("new_customers.txt", "a") as file:
    file.write("Karol\nNatalia")

with open("new_customers.txt", "r") as file:
    content = file.read()
    print(content)

# Zadanie 5 – Mini Data Engineering
# Przygotuj listę:
# orders = [
#     "Order 1: 250",
#     "Order 2: 500",
#     "Order 3: 150",
#     "Order 4: 700"
# ]
# Wykonaj:
# 1. Zapisz wszystkie zamówienia do pliku orders.txt.
# 2. Odczytaj dane z pliku.
# 3. Przejdź pętlą for po wszystkich liniach.
# 4. Wyodrębnij kwotę z każdego zamówienia.
# 5. Przekonwertuj kwoty na float.
# 6. Oblicz całkowity przychód.
# 7. Wyświetl liczbę zamówień oraz całkowity przychód.
# Podpowiedź: przyda Ci się metoda .split() oraz sum().

orders = [
    "Order 1: 250",
    "Order 2: 500",
    "Order 3: 150",
    "Order 4: 700"
]

with open("orders.txt", "w") as file:
    for order in orders:
        file.write(order + "\n")

with open("orders.txt", "r") as file:
    content = file.read()
    print(content)

print("-----------------")
amounts = []

with open("orders.txt", "r") as file:
    for order in file:
        amounts.append(float(order.split(":")[1].strip()))

total_amount = sum(amounts)

print(f"Liczba zamówień: {len(amounts)}")
print(f"Całkowity przychód: {total_amount}")