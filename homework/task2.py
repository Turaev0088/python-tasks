def fact(n, d):
    if n == 1:
        return

    if n % d == 0:
        print(d)
        fact(n // d, d)
    else:
        fact(n, d + 1)


n = int(input("Введите число: "))
fact(n, 2)
