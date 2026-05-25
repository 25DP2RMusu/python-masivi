f = [0, 1]

for x in range(2, 30):
    f.append(f[x - 1] + f[x - 2])

for x in range(len(f)):
    print(f[x])