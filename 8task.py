chek = input("summa kiriting = ")

yigindi = 0
for mahsulot in chek.split(","):
    narx = mahsulot.split("-")[1]
    yigindi += int(narx)

print("Umumiy summa:", yigindi, "som")