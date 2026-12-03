N = int(input("n = "))

if N == 0:
    n = "0"
else:
    n = ""
    s = N
    m = False
    if s < 0:
        m = True
        s = -s
    while s > 0:
        n = str(s % 2) + n
        s = s // 2
    if m:
        n = "-" + n
print(n)