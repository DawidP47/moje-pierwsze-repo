n = int(input("Podaj liczbę studentów: "))
lista = []
a = 0
suma = 0

while a < n:
    wynik = int(input("Podaj wynik: "))
    if wynik > 100 or wynik < 0:
        print("Niepoprawny wynik")
    else:
        lista.append(wynik)
        a = a + 1
        suma = suma + wynik

print(f"Wyniki {lista}")
print(f"Średnia: {suma / n}")

zaliczenie = 0

for i in range(n):
    if lista[i] >= 50:
        zaliczenie = zaliczenie +1
print(f"Liczba zaliczeń: {zaliczenie}")
