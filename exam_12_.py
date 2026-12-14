y = int(input(«Введіть число Y: «))

total = 0
for d in range(2, y):
    if y % d == 0:
        total += d

print(«Сума дільників:», total)
