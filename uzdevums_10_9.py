from random import randint

garums = int(input("Ievadi masīva garumu: "))

a = []

for x in range(garums):
    a.append(randint(10, 999))

print(a)

para = 0
nepara = 0
divciparu = 0
trisciparu = 0
summa = 0

for x in range(len(a)):

    if a[x] % 2 == 0:
        para = para + 1
    else:
        nepara = nepara + 1

    if 10 <= a[x] <= 99:
        divciparu = divciparu + 1

    if 100 <= a[x] <= 999:
        trisciparu = trisciparu + 1

    summa = summa + a[x]

videja = summa / len(a)

virs = 0
zem = 0

for x in range(len(a)):
    if a[x] > videja:
        virs = virs + 1
    elif a[x] < videja:
        zem = zem + 1

print("Pāra:", para)
print("Nepāra:", nepara)
print("Divciparu:", divciparu)
print("Trīsciparu:", trisciparu)
print("Vidējā:", round(videja, 2))
print("Virs vidējās:", virs)
print("Zem vidējās:", zem)