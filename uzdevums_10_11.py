from random import randint

garums = int(input("Masīva garums: "))

a = []

for x in range(garums):
    a.append(randint(0, 100))

print(a)

summa = 0

for x in range(len(a)):
    summa = summa + a[x]

videja = summa / len(a)

maks = a[0]

for x in range(1, len(a)):
    if a[x] > maks:
        maks = a[x]

mazaki = 0

for x in range(len(a)):
    if a[x] < a[-1]:
        mazaki = mazaki + 1

lielaki_divk = 0

for x in range(len(a)):
    if a[x] > videja * 2:
        lielaki_divk = lielaki_divk + 1

print("Vidējā:", round(videja, 2))
print("Lielākais:", maks)
print("Mazāki par pēdējo:", mazaki)
print("Lielāki par dubulto vidējo:", lielaki_divk)