# [ ] Zadanie 1 – zmienne

# Utwórz zmienne: customer_name, customer_age, customer_city. Przypisz im odpowiednie wartości i wyświetl je.
customers_name = "Adam"
customers_age = 20
customers_city = "Warsaw"

print(f"Imie: {customers_name}, wiek: {customers_age}, miato: {customers_city}")

# [ ] Zadanie 2 – typy danych

# Utwórz zmienne zawierające int, float, str i bool. Wyświetl typ każdej zmiennej za pomocą type().

num_int = 1
num_float = 1.5
text = "Tekst"
is_employed = True

print(type(num_int))
print(type(num_float))
print(type(text))
print(type(is_employed))

# [ ] Zadanie 3 – konwersja

# Utwórz zmienną price = '125.50'. Przekonwertuj ją na float i dodaj do niej 20.

price = "125.5"
price = float(price)
new_price = price + 20

# [ ] Zadanie 4 – f-string

# Utwórz zmienne product_name, quantity i price. Wyświetl komunikat: Produkt: X, ilość: Y, cena: Z PLN.

product_name = "Product"
quantity = 5
price = 55.55
print(f"Produkt: {product_name}, ilość: {quantity}, cena: {price:.2f}, łączna wartość: {price * quantity}")

# [ ] Zadanie 5 – mini Data Engineering

# Utwórz zmienne: total_orders = 150, total_revenue = 12500.75, source = 'PostgreSQL'. Wyświetl komunikat informujący, że pobrano określoną liczbę zamówień ze źródła i uzyskano określony przychód.

total_orders = 150
total_revenue = 1250.75
source = "PostgreSQL"
print(f"Pobrano {total_orders} zamówień ze żródła: {source} i uzyskano przychód równy: {total_revenue}")