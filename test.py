num = input("Enter a number: ")
if num.isdigit():
    num = int(num)
    if num % 2 == 0:
        print(f"{num} is an even number.")
    else:
        print(f"{num} is an odd number.")
else:
    print("Invalid input. Please enter a valid number.")