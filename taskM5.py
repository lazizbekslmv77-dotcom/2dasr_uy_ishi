N = input("sonlar kiriting = ")

natija = ""

for raqam in N:
    if raqam in "13579":
        natija += raqam

print(" ".join(natija))