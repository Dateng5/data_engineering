# Zadania do samodzielnego wykonania
# Nie podaję rozwiązań – najpierw spróbuj samodzielnie.
# Zadanie 1 – ZeroDivisionError
# Wykonaj:
# 1. Utwórz zmienne a = 100 oraz b = 0.
# 2. Wykorzystaj try, aby obliczyć a / b.
# 3. Obsłuż ZeroDivisionError.
# 4. Wyświetl komunikat: "Nie można dzielić przez zero".

a = 100
b = 0

try:
    result = a / b
except ZeroDivisionError:
    print("Nie można dzielić przez zero")


# Zadanie 2 – ValueError
# Utwórz zmienną: price = "abc"
# Wykonaj:
# 1. Spróbuj przekonwertować price na float.
# 2. Obsłuż ValueError.
# 3. Wyświetl komunikat: "Nieprawidłowa cena".
# 4. Dodaj else, który wyświetli poprawną cenę, jeśli konwersja się powiedzie.
# Dodatkowo przetestuj kod dla:
# price = "125.50"

price = "125.50"

try:
    price = float(price)
except ValueError:
    print("Nieprawidłowa cena")
else:
    print(f"Prawidłowa cena: {price}")

# Zadanie 3 – wiele wyjątków
# Utwórz:
# numbers = [10, 20, 30]

# Wykonaj:
# 1. Spróbuj pobrać element o indeksie 5.
# 2. Obsłuż IndexError.
# 3. Spróbuj wykonać konwersję int("abc").
# 4. Obsłuż ValueError.
# Każdy wyjątek powinien mieć osobny blok except.

numbers = [10, 20, 30]
try:
    number = numbers[5]
except IndexError:
    print("Nieprawidłowy indeks")
except ValueError:
    print("Nieprawidłowa wartość")


try:
    number = int("abc")
except IndexError:
    print("Nieprawidłowy indeks")
except ValueError:
    print("Nieprawidłowa wartość")

# Zadanie 4 – finally
# Utwórz:
# price = 100quantity = 0

# Wykonaj:
# 1. W bloku try oblicz price / quantity.
# 2. Obsłuż ZeroDivisionError.
# 3. W bloku finally wyświetl komunikat "Operacja zakończona".
# Sprawdź, czy finally wykona się mimo wystąpienia wyjątku.

price = 100
quantity = 0
try:
    result = price / quantity
except ZeroDivisionError:
    print("Nie można dzielić przez zero")
finally:
    print("Operacja zakończona")

# Zadanie 5 – raise
# Utwórz funkcję:
# def validate_order(amount):    pass

# Wykonaj:
# 1. Jeśli amount jest mniejsze lub równe zero, zgłoś ValueError.
# 2. Komunikat błędu powinien brzmieć: "Order amount must be greater than zero".
# 3. Jeśli wartość jest prawidłowa, funkcja powinna zwrócić True.
# 4. Przetestuj wartości 100, 0 i -50.
# 5. Obsłuż wyjątek za pomocą try/except.


def validate_order(amount):
    if amount <= 0 :
        raise ValueError("Cena nie może być mniejsza lub równa 0")
    return True

for amount in [100, 0, -50]:
    try:
        result = validate_order(amount)
        print(result)
    except ValueError as error:
        print(f"Błąd walidacji: {error}")

# Zadanie 6 – mini Data Engineering
# Masz dane zamówień:
# orders = [    {"id": 1, "amount": 250, "status": "completed"},    {"id": 2, "amount": "abc", "status": "completed"},    {"id": 3, "amount": 500, "status": "completed"},    {"id": 4, "amount": -100, "status": "completed"},    {"id": 5, "amount": 300, "status": "pending"}]
# Twoim zadaniem jest przygotowanie prostego procesu walidacji danych.

# Wykonaj:
# 1. Utwórz funkcję validate_order(order).
# 2. Sprawdź, czy amount można przekonwertować na float.
# 3. Jeśli konwersja się nie powiedzie, obsłuż ValueError.
# 4. Sprawdź, czy kwota jest większa od zera. Jeśli nie, zgłoś ValueError za pomocą raise.
# 5. Dla prawidłowego zamówienia zwróć jego kwotę.
# 6. Przejdź pętlą for po wszystkich zamówieniach.
# 7. Wykorzystaj try/except, aby błędne rekordy nie przerywały przetwarzania pozostałych.
# 8. Wyświetl:
#    - poprawne zamówienia,
#    - odrzucone zamówienia,
#    - sumę kwot poprawnych zamówień.
print("--------------")

orders = [
    {"amount": "100"},
    {"amount": "-50"},
    {"amount": "abc"},
    {"amount": "250"}
]

def validate_order(order):
    try:
        amount = float(order["amount"])
    except ValueError:
        raise ValueError("Nie można przekonwertować amount na float")

    if amount <= 0:
        raise ValueError("Kwota musi być większa od zera")

    return amount


correct_orders = []
rejected_orders = []

for order in orders:
    try:
        amount = validate_order(order)
        correct_orders.append(amount)
    except ValueError as e:
        rejected_orders.append(order)
        print(f"Błąd dla {order}: {e}")

print("Poprawne zamówienia:", correct_orders)
print("Odrzucone zamówienia:", rejected_orders)
print("Suma poprawnych zamówień:", sum(correct_orders))