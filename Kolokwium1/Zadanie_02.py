n = int(input("Podaj liczbę n: "))
suma = 0
if n >= 4:
    for i in range(1, n):
        if i % 4 == 0:
            suma += i
else:
    suma = 0       
print(suma)
