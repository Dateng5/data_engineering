# Zadanie 1 – podstawowy if/else

# Utwórz zmienną temperature = 15. Jeżeli temperatura jest większa niż 20, wyświetl 'Ciepło'. W przeciwnym razie wyświetl 'Zimno'.
temperature = 15
if temperature > 20:
    print("Ciepło")
else:
    print("Zimno")

# [ ] Zadanie 2 – if/elif/else

# Utwórz zmienną score = 75. Przygotuj klasyfikację: score >= 90 – Excellent; score >= 70 – Good; score >= 50 – Pass; poniżej 50 – Fail.
score = 75
if score >= 90:
    print("Excellent")
elif score >= 70:
    print("Good")
elif score >= 50:
    print("Pass")
else:
    print("Fail")

# [ ] Zadanie 3 – zagnieżdżone if

# Utwórz zmienne: customer_active = True i order_amount = 150. Najpierw sprawdź aktywność klienta. Jeśli jest aktywny, sprawdź, czy kwota zamówienia jest większa od zera.

customer_active = True
order_amount = 150

if customer_active:
    if order_amount > 0:
        print("Aktywny klient i kwota zamówienia jest większa od 0")
    else:
         print("Aktywny klient natomiast kwota zamówienia jest mniejsza bądź równa 0")
else:
    print("Nieaktywny klient")

# [ ] Zadanie 4 – ternary operator

# Utwórz zmienną age = 25. Za pomocą operatora warunkowego przypisz do zmiennej status wartość 'Adult' lub 'Minor'. Wyświetl status.

age = 25
status = "Adult" if age >= 18 else "Minor"
print(status)

# [ ] Zadanie 5 – Data Engineering

# Utwórz zmienne: order_amount = 250, order_status = 'completed', customer_active = True. Zastosuj if/elif/else: jeśli klient jest nieaktywny – 'Rejected: inactive customer'; jeśli kwota <= 0 – 'Rejected: invalid amount'; jeśli status nie jest completed – 'Rejected: invalid status'; w pozostałych przypadkach – 'Order accepted'.

order_amount = 250
order_status = "completed"
customer_active = True

if not customer_active:
    print("Rejected: inactive customer")
elif order_amount <= 0:
    print("Rejected: invalid amount")
elif order_status != "completed":
    print("Rejected: invalid status")
else:
    print("Order accepted")