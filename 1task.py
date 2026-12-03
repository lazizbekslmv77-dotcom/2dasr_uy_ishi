email = input("email yoki mail kiriting = ")
email = email.lower().strip()

if "@" in email and (email.endswith(".com") or email.endswith(".uz")):
    print("Email to'g'ri")
else:
    print("Email noto'g'ri")