n = int(input("Podaj liczbę studentów: "))
wyniki = []
zdalo = 0
suma = 0
for i in range(n):
    wynik = int(input(f"Podaj wynik {i + 1} studenta: "))
    while wynik < 0 or wynik > 100:
        print("Niepoprawny wynik")
        wynik = int(input(f"Podaj wynik {i + 1} studenta: "))
    wyniki.append(wynik)
#print(wyniki)
p = int(input("Podaj próg zaliczenia: "))
for i in range(len(wyniki)):
    if wyniki[i] >= p:
        zdalo += 1
        suma += wyniki[i]
print(f"Wyniki: {wyniki}")
print(f"Co najmniej próg: {zdalo}")
print(f"Suma wyników: {suma}")