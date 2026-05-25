temperaturas = [12, 15, 17, 20, 18, 16, 14]

summa = 0

for x in range(len(temperaturas)):
    summa = summa + temperaturas[x]

videja = summa / len(temperaturas)

print("Vidējā temperatūra:", round(videja, 2))