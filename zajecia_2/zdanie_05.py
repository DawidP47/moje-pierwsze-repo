punkty = int(input("Podaj liczbę punktów: "))
brakuje = 10 - punkty
if punkty >= 10:
    print("Zaliczone")
else:
    print("Niezaliczone")
    print("Brakuje punktów: ", brakuje, sep="")