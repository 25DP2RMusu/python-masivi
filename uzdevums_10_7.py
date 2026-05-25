skaitli = []

for x in range(10):
    ievade = int(input("Ievadi skaitli: "))
    skaitli.append(ievade)

lielakais = skaitli[0]

for x in range(1, len(skaitli)):
    if skaitli[x] > lielakais:
        lielakais = skaitli[x]

print("Lielākais skaitlis:", lielakais)