tup = (1, 2, 3, 4, 5)
number = int(input("Enter a number to search in the tuple: "))
if number in tup:
    print(f"{number} is found in the tuple.")
else:
    print(f"{number} is not found in the tuple.")
    