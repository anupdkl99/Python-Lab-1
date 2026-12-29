#Stop taking input when the user enters 0

while True:
    num = int(input("Enter a number: "))

    if num == 0:
        break

    print("You entered:", num)