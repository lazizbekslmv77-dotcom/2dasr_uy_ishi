n = int(input("son kiriting = "))

yigindi = 0
for i in range(1, n):
    if n % i == 0:
        yigindi += i

if yigindi == n and n > 1:
    print("Perfect")
else:
    print("Not Perfect")