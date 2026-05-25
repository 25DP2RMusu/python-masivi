a = []
b = []
c = []
d = []
e = []

for x in range(5):
    a.append((x + 1) ** 2)

for x in range(5):
    b.append((x + 1) ** 3)

sk = 3

for x in range(5):
    c.append(sk)
    sk = sk + 3

sk = 10

for x in range(5):
    d.append(sk)
    sk = sk - 2

sk = 2

for x in range(5):
    e.append(sk)
    sk = sk * 2

print(a)
print(b)
print(c)
print(d)
print(e)