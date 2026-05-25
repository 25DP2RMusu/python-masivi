garums = int(input("Masīva garums: "))

a = []

for x in range(garums):
    ievade = int(input("Skaitlis: "))
    a.append(ievade)

print(a)

maz = a[0]
indekss = 0

for x in range(len(a)):
    if a[x] < maz:
        maz = a[x]
        indekss = x

nepara = 0

for x in range(len(a)):
    if a[x] % 2 != 0:
        nepara = nepara + 1

print("Mazākais:", maz)
print("Indekss:", indekss)
print("Nepāra skaits:", nepara)