licznik = float(input("Podaj licznik: "))
mianownik = float(input("Podaj mianownik: "))
if licznik * mianownik == 0:
    print("Nie można dzielić przez zero")
else:
    wynik = licznik / mianownik
    print(wynik)