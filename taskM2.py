A = int(input("3 xonalo son kiriting = "))

if (100 <= A <= 999 or -999 <= A <= -100) and A % 2 != 0:
    print(True)
else:
    print(False)