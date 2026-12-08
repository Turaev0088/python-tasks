a = [1, 2, 3, 2, 4, 1]
b = [3, 4, 5, 6, 1, 7]

merged = list(set(a + b))

a.clear()

print(merged)
print(a)
