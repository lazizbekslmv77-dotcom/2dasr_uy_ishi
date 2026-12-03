soni = 0

for i in range(100):
    if i % 10 == 3 or i // 10 == 3:
        print(i)
        soni += 1
print("Soni:", soni)