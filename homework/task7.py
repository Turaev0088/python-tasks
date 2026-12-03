def acc(m, n):
    if m == 0:
        return n + 1

    if n == 0:
        return acc(m - 1, 1)

    return acc(m - 1, acc(m, n - 1))


a = int(input())
b = int(input())

print(acc(a, b))
