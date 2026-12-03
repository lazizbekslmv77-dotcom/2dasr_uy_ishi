gap = input("gap kiriting =")

sozlar = gap.split()

teskari = []
for soz in sozlar:
    teskari = [soz] + teskari

print("-".join(teskari))