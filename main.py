"Game hip hop"

n = int(input("Enter your number(1, n):"))
for i in range(1, n):
    if i % 3 == 0 and i % 5 == 0:
        print("HIP HOP")
    elif i % 5 == 0:
        print("HOP")
    elif i % 3 == 0:
        print("HIP")
    else:
        print(i)
