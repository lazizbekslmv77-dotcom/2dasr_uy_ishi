t = input("telfon raqam kiriting = ")

n = ""
for belgi in t:
    if belgi.isdigit():
        n += belgi

print(n)