parol = input()

rb = False
for b in parol:
    if b.isdigit():
        rb = True

if len(parol) >= 8 and rb:
    print("Parol kuchli")
else:
    print("Parol kuchsiz")