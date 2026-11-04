n = int(input("number : "))

for i in range(1 , n+1):
    for j in range(i, i + 1):
        print(j*f"{j}", end="")
    print()