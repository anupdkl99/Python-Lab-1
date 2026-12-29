numbers = [2, 3, 4, 5, 6, 7, 8, 9, 10]

for num in numbers:
    if num > 1:
        prime = True

        for i in range(2, num):
            if num % i == 0:
                prime = False
                break

        if prime:
            print(num, "Prime")
        else:
            print(num, "Not Prime")
    else:
        print(num, "Not Prime")