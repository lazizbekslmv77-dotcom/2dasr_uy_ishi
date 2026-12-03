matn = input("necha pulligini kiriting =")
narx_matn = matn.split(" - ")[1].replace(" som", "")
narx = int(narx_matn)
if narx > 5000000:
    print("Qimmat mahsulot")
else:
    print("Arzon mahsulot")