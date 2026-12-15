# Zadanie 2 – skrypt Python
# Napisz skrypt pipeline.py, który:
# 1. Importuje pandas.
# 2. Tworzy DataFrame z następującymi danymi:
# name	salary
# Adam	5000
# Jan	6000
# Anna	7000



import pandas as pd
import sys

data = {
    "name": ["Adam", "Jan", "Anna"],
    "salary": [5000, 6000, 7000]
}

df = pd.DataFrame(data)

print(df)

# Zadanie 5 – argumenty i ENTRYPOINT
# Zmodyfikuj pipeline.py, aby:
# 1. Importował sys.
# 2. Wyświetlał argument przekazany z terminala.
print(sys.argv)
# 3. Jeśli argument nie został przekazany, wyświetlał komunikat Brak argumentu.
if len(sys.argv) == 1:
    print("Brak argumentu")



