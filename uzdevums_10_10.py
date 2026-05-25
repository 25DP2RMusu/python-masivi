jautajumi = [
    "2 + 2",
    "5 * 5",
    "10 - 4"
]

atbildes = [
    4,
    25,
    6
]

pareizi = 0

for x in range(len(jautajumi)):

    print(jautajumi[x])

    lietotajs = int(input("Atbilde: "))

    if lietotajs == atbildes[x]:
        print("Pareizi")
        pareizi = pareizi + 1
    else:
        print("Nepareizi")

print("Pareizo atbilžu skaits:", pareizi)