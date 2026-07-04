n = int(input("Enter a number: "))
i = 1
while i <= 10:
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")
    i += 1