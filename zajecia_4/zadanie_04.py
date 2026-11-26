n = int(input("Podaj ile liczb chcesz sprawdzić: "))
lista = []
a = 0
while a < n:
    liczba = int(input("Podaj liczbe: "))
    lista.append(liczba)
    a = a + 1
print(lista)
dodatnie = []
for i in range(n):
    if lista[i] > 0:
        dodatnie.append(lista[i])
print(f"Dodatnie: {dodatnie}")
print(f"Liczba dodatnich: {len(dodatnie)}")