temperaturas = [-5, -12, -8, -15, -3, -20, -7]

zem_m10 = 0

for x in range(len(temperaturas)):
    if temperaturas[x] < -10:
        zem_m10 = zem_m10 + 1

print("Dienu skaits zem -10°C:", zem_m10)