# [ ] Zadanie 1 – arytmetyka

# Utwórz zmienne a = 25 i b = 4. Wyświetl wynik dodawania, odejmowania, mnożenia, dzielenia, dzielenia całkowitego i reszty z dzielenia.

a = 25
b = 4

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print (a % b)

# [ ] Zadanie 2 – porównania

# Utwórz zmienną age = 33. Sprawdź, czy wiek jest większy lub równy 18, równy 33 i mniejszy niż 30.

age = 33

print(age >= 18)
print(age == 33)
print(age < 30)

# [ ] Zadanie 3 – AND i OR

# Utwórz zmienne: age = 25, is_employed = True, has_experience = False. Sprawdź, czy osoba jest pełnoletnia i zatrudniona. Następnie sprawdź, czy jest zatrudniona lub ma doświadczenie.
age = 25
is_employed = True
has_experience = False

if(age >= 18 and is_employed):
    print("Osoba jest pełnoletnia i zatrudniona")

if(is_employed or has_experience):
    print("Osoba jest zatrudniona lub ma doświadczenie")

# [ ] Zadanie 4 – operatory przypisania

# Utwórz total_revenue = 1000. Dodaj 500 za pomocą +=, odejmij 200 za pomocą -= i pomnóż wynik przez 2 za pomocą *=.

total_revenue = 1000
total_revenue += 500
total_revenue -= 200
total_revenue *= 2

# [ ] Zadanie 5 – przynależność

# Utwórz source = 'PostgreSQL'. Sprawdź, czy tekst 'SQL' występuje w source oraz czy 'MongoDB' nie występuje.
source = "PostgreSQL"

print("SQL" in source)
print("MongoDB" not in source)

# [ ] Zadanie 6 – Data Engineering

# Utwórz zmienne: order_amount = 250, order_status = 'completed', customer_active = True. Utwórz zmienną is_valid. Zamówienie jest poprawne tylko wtedy, gdy kwota jest większa od zera, status to completed i klient jest aktywny. Wyświetl wynik.

order_amount = 250
order_status = "completed"
customer_active = True
is_valid = order_amount > 0 and order_status == "completed" and customer_active
