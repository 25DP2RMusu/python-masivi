temperaturas = [15, 18, 21, 19, 25, 17, 22]

maks = temperaturas[0]
indekss = 0

for x in range(len(temperaturas)):
    if temperaturas[x] > maks:
        maks = temperaturas[x]
        indekss = x

print("Augstākā temperatūra:", maks)
print("Indekss:", indekss)