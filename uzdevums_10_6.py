skaitli = []

for x in range(10):
    ievade = int(input("Ievadi skaitli: "))
    skaitli.append(ievade)

mazakais = skaitli[0]

for x in range(1, len(skaitli)):
    if skaitli[x] < mazakais:
        mazakais = skaitli[x]

print("Mazākais skaitlis:", mazakais)