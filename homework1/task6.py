grades = [5, 4, 3, 5, 2, 5, 4, 3, 5]

five = grades.count(5)
print("Пятёрок:", five)

if 4 in grades:
    a = grades.index(4)
    print("Первая четвёрка:", a)
else:
    print("Четвёрок нет")
