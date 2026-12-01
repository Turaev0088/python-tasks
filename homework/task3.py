def stars(s):
    if s == "":
        return ""

    return s[0] + "*" + stars(s[1:])


s = input("Введите слово: ")
print(stars(s))
