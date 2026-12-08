data = [1, 2, 3, 4, 5, 6, 7]
k = 3

k = k % len(data)
shifted = data[-k:] + data[:-k]

print(shifted)
