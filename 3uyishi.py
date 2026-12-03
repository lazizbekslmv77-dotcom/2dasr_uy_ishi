n = int(input("tup son kiriting ="))

tublar = 0
for son in range(2, n):
    boluvchilar = 0
    for i in range(1, son + 1):
        if son % i == 0:
            boluvchilar += 1

    if boluvchilar == 2:
        tublar += 1

print(tublar)