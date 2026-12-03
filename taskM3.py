N = int(input())

if N > 0:
    belgi = "musbat"
else:
    belgi = "manfiy"
    N = -N
if N < 10:
    xona = 1
elif N < 100:
    xona = 2
elif N < 1000:
    xona = 3
else:
    xona = 4
print(belgi, "va", xona, "xonalik")