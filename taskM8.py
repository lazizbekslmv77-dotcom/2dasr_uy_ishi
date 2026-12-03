for a in range(10, 100):
    b = a % 10 * 10 + a // 10

    if a < b:
        son = 0
        for i in range(1, a + 1):
            if a % i == 0:
                son += 1

        son = 0
        for i in range(1, b + 1):
            if b % i == 0:
                son += 1

        if son == 2 and son == 2:
            print(a, b)