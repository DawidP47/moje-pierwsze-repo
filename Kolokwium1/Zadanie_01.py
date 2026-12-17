n = int(input("Podaj liczbę osób "))
if n > 20:
    brakuje = n - 20
    print("Za mało miejsc")
    print(f"Brakuje miejsc: {brakuje}")
else:
    print("Wystarczy miejsc")