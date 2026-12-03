s = input("biror nima yozing unli harf topamiz = ")
s = s.lower()

soni = 0
for belgi in s:
    if belgi in "aeiou":
        soni += 1

print(soni)