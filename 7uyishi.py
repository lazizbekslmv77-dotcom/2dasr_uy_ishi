s = input("son kriting =")

k = len(s)
yigindi = 0
for belgi in s:
    yigindi += int(belgi) ** k

print(yigindi == int(s))