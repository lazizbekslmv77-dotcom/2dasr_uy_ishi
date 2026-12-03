royxat = "Aziz, Dilnoza, Sardor, Malika, Javlon"
ism = input("kimni qidirasiz = ")

talabalar = royxat.lower().split(", ")

if ism.strip().lower() in talabalar:
    print("Talaba ro'yxatda bor")
else:
    print("Talaba ro'yxatda yo'q")