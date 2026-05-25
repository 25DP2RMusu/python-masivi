garums = int(input("Masīva garums: "))

a = []

for x in range(garums):
    ievade = int(input("Skaitlis: "))
    a.append(ievade)

print(a)

pozitivi = 0
negativi = 0
para = 0
nepara = 0

for x in range(len(a)):

    if a[x] >= 0:
        pozitivi = pozitivi + 1
    else:
        negativi = negativi + 1

    if a[x] % 2 == 0:
        para = para + 1
    else:
        nepara = nepara + 1

print("Pozitīvi:", pozitivi)
print("Negatīvi:", negativi)

if para > nepara:
    print("Vairāk pāra skaitļu")
elif nepara > para:
    print("Vairāk nepāra skaitļu")
else:
    print("Vienāds skaits")

if a[0] > a[-1]:
    print("Pirmais lielāks par pēdējo")
elif a[0] < a[-1]:
    print("Pēdējais lielāks par pirmo")
else:
    print("Vienādi")