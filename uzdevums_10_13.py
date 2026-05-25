from random import randint

garums = int(input("Masīva garums: "))

a = []

for x in range(garums):
    a.append(randint(0, 1000))

print(a)

divciparu = 0
summa = 0
beidzas55 = 0

for x in range(len(a)):

    if 10 <= a[x] <= 99:
        divciparu = divciparu + 1
        summa = summa + a[x]

    if str(a[x]).endswith("55"):
        beidzas55 = beidzas55 + 1

if divciparu > 0:
    videja = summa / divciparu
else:
    videja = 0

print("Divciparu skaits:", divciparu)
print("Divciparu vidējā:", round(videja, 2))
print("Beidzas ar 55:", beidzas55)