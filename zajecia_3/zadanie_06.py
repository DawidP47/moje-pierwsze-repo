n = int(input("Podaj liczbę którą chcesz dodać: "))
a = 0
b = 0
c = 0
while n != 0:
    b = b + n
    n = int(input("Podaj liczbę którą chcesz dodać: "))
    c = c + 1
print(f"Suma: {b}")
print(f"liczba wartości: {c}")
