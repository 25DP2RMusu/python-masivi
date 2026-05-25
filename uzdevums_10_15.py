from random import randint

garums = int(input("Masīva garums: "))

a = []

for x in range(garums):
    a.append(randint(0, 1000))

print(a)

summa = 0

for x in range(len(a)):
    summa = summa + a[x]

videja = summa / len(a)

maks = a[0]

for x in range(1, len(a)):
    if a[x] > maks:
        maks = a[x]

vienads = False

for x in range(len(a)):
    if a[x] == videja:
        vienads = True

print("Vidējā:", round(videja, 2))
print("Lielākais:", maks)

if vienads == True:
    print("Ir elements vienāds ar vidējo")
else:
    print("Nav elementa vienāda ar vidējo")