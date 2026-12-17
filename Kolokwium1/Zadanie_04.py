n = int(input("Podaj ile liczb podać: "))
liczby = []
indeks = 0
for i in range(n):
    liczba = int(input("Podaj liczbę: "))
    liczby.append(liczba)
#print(liczby)
najwieksza = liczby[0]
for i in range(len(liczby)):
    if najwieksza <= liczby[i]:
        najwieksza = liczby[i]
        indeks = i
print(f"Najwieksza: {najwieksza}")
print(f"Indeks: {indeks}")