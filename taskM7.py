for son in range(1, 1000):
    soni = 0

    for b in range(1, son + 1):
        if son % b == 0:
            soni += 1

    if soni == 9:
        print(son)