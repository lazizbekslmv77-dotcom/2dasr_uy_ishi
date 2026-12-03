x = input(" xabar kiriting = ")

t = ["ahmoq", "yomon", "spam"]

find = False
for soz in t:
    if soz in x.lower():
        find = True

if find:
    print("Xabarda t so'z bor")
else:
    print("Xabar yuborildi")