n = int(input("Podaj ile liczb chcesz sprawdzić: "))
a = 1
suma = 0
while a < n + 1:
    liczba = int(input("Podaj liczbe: "))
    suma = suma + liczba
    srednia = suma / a
    a = a + 1
print(f"Suma: {suma}")
print(f"Średnia {srednia}")