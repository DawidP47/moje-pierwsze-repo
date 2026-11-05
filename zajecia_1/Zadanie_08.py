imie = input("Podaj imię: ")
a = int(input("Podaj liczbę punktów z 1 części: "))
b = int(input("Podaj liczbę punktów z 2 częśći: "))
suma = a + b

print(imie)
print(suma)
if 5 <= a and 5 <= b:
    if 15 <= suma:
        print("Status: Zaliczone")
    else:
        print("Status: Niezaliczone")
else:
    print("Status: Niezaliczono")