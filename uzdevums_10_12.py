garums = int(input("Ievadi garumu: "))

a = []

for x in range(garums):
    ievade = int(input("Skaitlis: "))
    a.append(ievade)

print(a)

summa = 0

for x in range(len(a)):
    summa = summa + a[x]

videja = summa / len(a)

lielakais = a[0]

for x in range(1, len(a)):
    if a[x] > lielakais and a[x] % 7 == 0:
        lielakais = a[x]

divciparu = 0

for x in range(len(a)):
    if 10 <= abs(a[x]) <= 99:
        divciparu = divciparu + 1

print("Vidējā:", round(videja, 2))
print("Lielākais dalās ar 7:", lielakais)
print("Divciparu skaits:", divciparu)