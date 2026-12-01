def fact(n, d):
    if d * d > n:
        if n > 1:
            print(n, “ “)
        return

    if n % d == 0:
        print(d, “ “)
        fact(n / d, d)
    else:
        fact(n, d + 1)


n = int(Ведите число: “))
fact(n, 2)
