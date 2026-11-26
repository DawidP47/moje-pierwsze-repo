n = int(input("Podaj liczbę całkowitą: "))
a = 1
lista = []
if n > 0:
    while a <= n:
        dodana = int(input("podaj liczbe którą chcesz dodać do listy: "))
        lista.append(dodana)
        a = a + 1
    print(lista)
    for i in range(0, n):
        print(lista[i])
                 

