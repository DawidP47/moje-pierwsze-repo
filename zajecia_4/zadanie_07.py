n = int(input("Podaj ile liczb chcesz sprawdzić: "))
lista = []
a = 0
while a < n:
    liczba = int(input("Podaj liczbe: "))
    lista.append(liczba)
    a = a + 1
print(lista)
szukana = int(input("Podaj liczbę szukaną: "))
for i in range(len(lista)):
    if lista[i] == szukana:
        print(lista[i])