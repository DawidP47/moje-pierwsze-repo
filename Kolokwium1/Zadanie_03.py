n = int(input("Podaj cyfrę: "))
suma = 0
liczb = 0
while n != -2:
    suma += n
    liczb += 1
    n = int(input("Podaj cyfrę: "))
print(f"Suma: {suma}")
print(f"Liczba wartości: {liczb}")