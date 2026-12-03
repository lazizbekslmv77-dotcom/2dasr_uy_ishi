qiymat = input("son kiriting = ")

if qiymat.isdigit():
    son = int(qiymat)
    if son % 2 == 0:
        print("Son juft")
    else:
        print("Son toq")
else:
    print("Bu son emas")