# Zadanie 1 – Indeksowanie i slicing
# Utwórz zmienną:
language = "DataEngineering"
# Wykonaj:
# 1. Wyświetl pierwszy znak.
print(language[0])
# 2. Wyświetl ostatni znak.
print(language[-1])
# 3. Wyświetl pierwsze cztery znaki.
print(language[:4])
# 4. Wyświetl fragment "Engineering" za pomocą slicingu.
print(language[4:])


# Zadanie 2 – Wielkość liter
# Utwórz zmienną:
text = "python is great for data engineering"
# Wykonaj:
# 1. Zamień cały tekst na wielkie litery.
print(text.upper())
# 2. Zamień cały tekst na małe litery.
print(text.lower())
# 3. Zastosuj capitalize().
print(text.capitalize())
# 4. Zastosuj title().
print(text.title())


# Zadanie 3 – Usuwanie spacji i zamiana tekstu
# Utwórz zmienną:
customer_name = "   adam kowalski   "
# Wykonaj:
# 1. Usuń spacje z początku i końca.
customer_name = customer_name.strip()
# 2. Zmień imię i nazwisko na format z wielkimi pierwszymi literami.
customer_name = customer_name.title()
# 3. Zapisz oczyszczony tekst w nowej zmiennej.
new_customer_name = customer_name 


# Zadanie 4 – Split i join
# Utwórz zmienną:
data = "Laptop,Mouse,Keyboard,Monitor"

# Wykonaj:
# 1. Podziel tekst na listę produktów za pomocą split().
split_data = data.split(",")
# 2. Wyświetl drugi produkt.
print(split_data[1])
# 3. Połącz produkty ponownie, ale separatorem |.
join_data = " | ".join(split_data)
# 4. Wyświetl wynik.
print(join_data)


# Zadanie 5 – Sprawdzanie tekstu
# Utwórz zmienne:
email = "adam@example.com"
phone = "123456789"



# Wykonaj:
# 1. Sprawdź, czy email kończy się na .com.
print(email.endswith(".com"))
# 2. Sprawdź, czy email zawiera znak @.
print("@" in email)
# 3. Sprawdź, czy telefon zawiera wyłącznie cyfry.
print(phone.isdigit())
# 4. Sprawdź, czy telefon ma dokładnie 9 znaków.
print(len(phone) == 9)



# Zadanie 6 – Data Engineering: czyszczenie danych
# Masz dane pobrane z zewnętrznego systemu:
customers = [
    "  ADAM KOWALSKI ",
    "anna nowak  ",
    " JAN KOWALSKI",
    "  EWA NOWAK  ",
    "PIOTR   NOWAK"
]



# Wykonaj:
# 1. Utwórz pustą listę cleaned_customers.
cleaned_customers = []
# 2. Przejdź przez wszystkie elementy za pomocą pętli for.
# 3. Usuń zbędne spacje z początku i końca.
# 4. Zastosuj odpowiednią metodę, aby imiona i nazwiska miały wielkie pierwsze litery.
# 5. Dodaj oczyszczone wartości do nowej listy.
# 6. Wyświetl wynik.
# Dodatkowe wyzwanie: zauważ, że "PIOTR   NOWAK" zawiera kilka spacji pomiędzy imieniem a nazwiskiem. Spróbuj sprawić, aby w wyniku znajdowała się tylko jedna spacja pomiędzy wyrazami.

for customer in customers:
    cleaned_customer =  " ".join(customer.split()).title()
    cleaned_customers.append(cleaned_customer)

print(cleaned_customers)
#['Adam Kowalski', 'Anna Nowak', 'Jan Kowalski', 'Ewa Nowak', 'Piotr Nowak']