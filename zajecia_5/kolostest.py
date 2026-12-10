#Zadanie 1
#n = int(input("Podaj liczbę punktów: "))
#if n >= 10:
#    print("Zaliczone")
#else:
#    brakuje = 10 - n
#    print("Niezaliczone")
#    print(f"Brakuje {brakuje} punktów")

#Zadanie 2

#n = int(input("Podaj ile liczb chcesz sprawdzic: "))
#suma = 0
#for i in range(n+1):
#    if i % 3 == 0:
#        suma += i
#print(f"Suma wynosi: {suma}")

#Zadanie 4

#n = int(input("Podaj ile liczb umieścić na liście: "))
#lista = []
#for i in range(n):
#    liczba = int(input(f" Podaj {i + 1} liczbę: "))
#    lista.append(liczba)
#najwieksza = lista[0]
#for liczba in lista:
#    if najwieksza < liczba:
#        najwieksza = liczba
#print(f"Największa: {najwieksza}")
#a = 0
#for z in range(n):
#    if a == 0:
#        if najwieksza == lista[z]:
#            print(f"Indeks: {z}")
#            a = 1
        
#Zadanie 3

#n = int(input("Podaj liczbę całkowitą: "))
#while n != 0:
#    n = int(input("Podaj liczbę całkowitą: "))
#print("Wpisano 0")

#Zadanie 5

n = int(input("Podaj liczbę studentów: "))
studenci = 0
lista = []
powyzej = 0
suma = 0
for i in range(n):
    wynik = int(input(f"Podaj wynik {i+1} studenta: "))
    if wynik > 100 or wynik < 0:
        print("Niepoprawny wynik")
        wynik = int(input(f"Podaj wynik {i+1} studenta: "))
    lista.append(wynik)
prog = int(input("Podaj próg zaliczenia: "))
for o in range(n):
    if lista[o] > prog:
        powyzej += 1
        suma += lista[o]
print(f"Wyniki: {lista}")
print(f"Powyżej: {powyzej}")
print(f"Suma: {suma}")