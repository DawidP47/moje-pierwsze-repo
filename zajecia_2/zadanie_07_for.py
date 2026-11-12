n = int(input("Podaj dowolną liczbę całkowitą nieujemną: "))
a = 0
for i in range(n):
    if i >= 1:
        a = 2 ** i
    else: 
        a = 0
    print("Python", a)
