l = 50000
y = [0] * (l + 1)
for i in range(1, l // 2 + 1):
    for j in range(2 * i, l + 1, i):
        y[j] += i
for a in range(2, l):
    b = y[a]
    if a < b <= l and y[b] == a:
        print(a, b)